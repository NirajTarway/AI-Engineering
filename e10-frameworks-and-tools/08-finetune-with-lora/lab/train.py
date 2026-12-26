"""A REAL fine-tuning run with PEFT and TRL. Do not edit; read it.

    pip install -r requirements-train.txt
    python train.py                     (a graphics card with 6 GB or more, or a free Colab GPU)

It teaches Qwen3-0.6B (Apache 2.0) to sort customers' questions of a bank into 20 topics, with real
questions from BANKING77 (Casanueva et al., 2020; CC BY 4.0), and compares it with the same model
that only gets a prompt. It downloads about 1.5 GB and writes the merged model to the folder tuned/.
"""
import argparse
import collections
import json
import random
import time

import torch
from datasets import Dataset, load_dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

BASE = "Qwen/Qwen3-0.6B"
TOPICS = 20
# Three things that have nothing to do with banks: did the training damage the rest?
OTHER = [("What is the capital of France? One word.", "paris"), ("What is 7 plus 5? Only the number.", "12"),
         ("Name the largest ocean. One word.", "pacific"), ("What color do you get from blue and yellow? One word.", "green"),
         ("What is the opposite of hot? One word.", "cold"), ("How many days has a week? Only the number.", "7"),
         ("Translate 'thank you' to Spanish. Only the translation.", "gracias"), ("Which planet do we live on? One word.", "earth"),
         ("What is 9 times 3? Only the number.", "27"), ("Which animal barks? One word.", "dog")]


def load(per_topic, tests):
    """Balanced training and test questions of the first TOPICS topics (by name)."""
    data = load_dataset("mteb/banking77")
    names = sorted(set(data["train"]["label_text"]))[:TOPICS]
    parts = {}
    for part, n in (("train", per_topic), ("test", tests)):
        rows = [r for r in data[part] if r["label_text"] in names]
        random.Random(0).shuffle(rows)
        seen = collections.Counter()
        parts[part] = []
        for r in rows:
            seen[r["label_text"]] += 1
            if seen[r["label_text"]] <= n:
                parts[part].append((r["text"], r["label_text"]))
    known = {" ".join(t.lower().split()) for t, _ in parts["train"]}
    parts["test"] = [r for r in parts["test"] if " ".join(r[0].lower().split()) not in known]
    return names, parts["train"], parts["test"]


def question(names, text):
    return [{"role": "user", "content": f"Topics: {', '.join(names)}\nQuestion: {text}\nWhich topic fits best? Answer with one topic name only."}]


def answers(model, tok, chats, size=16):
    """Greedy answers, several at a time."""
    model.eval()
    tok.padding_side = "left"
    out = []
    for i in range(0, len(chats), size):
        texts = [tok.apply_chat_template(c, tokenize=False, add_generation_prompt=True, enable_thinking=False) for c in chats[i:i + size]]
        batch = tok(texts, return_tensors="pt", padding=True, add_special_tokens=False).to(model.device)
        with torch.no_grad():
            new = model.generate(**batch, max_new_tokens=24, do_sample=False, temperature=None, top_p=None, top_k=None, pad_token_id=tok.pad_token_id)
        out += [t.strip() for t in tok.batch_decode(new[:, batch["input_ids"].shape[1]:], skip_special_tokens=True)]
    return out


def measure(model, tok, names, test):
    got = answers(model, tok, [question(names, t) for t, _ in test])
    other = answers(model, tok, [[{"role": "user", "content": q}] for q, _ in OTHER])
    return {"task": round(sum(g.strip(" .`'\"") == want for g, (_, want) in zip(got, test)) / len(test), 3),
            "other": sum(want in g.lower() for g, (_, want) in zip(other, OTHER)) / len(OTHER)}, got


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--per-topic", type=int, default=40)
    p.add_argument("--tests", type=int, default=20)
    p.add_argument("--epochs", type=float, default=2)
    p.add_argument("--rank", type=int, default=8)
    a = p.parse_args()
    names, train, test = load(a.per_topic, a.tests)
    tok = AutoTokenizer.from_pretrained(BASE)
    kind = torch.bfloat16 if torch.cuda.is_available() else torch.float32
    model = AutoModelForCausalLM.from_pretrained(BASE, dtype=kind, device_map="auto",
                                                 use_kernels=False)  # do not fetch extra code from the internet
    print(f"{len(train)} training and {len(test)} test questions, {len(names)} topics, on {model.device}")
    before, _ = measure(model, tok, names, test)
    print("prompt only:", before)

    # "prompt" and "completion": TRL then trains on the completion only (the -100 rule of the lab)
    rows = [{"prompt": question(names, t), "completion": [{"role": "assistant", "content": label}],
             "chat_template_kwargs": {"enable_thinking": False}} for t, label in train]
    config = SFTConfig(output_dir="runs", num_train_epochs=a.epochs, per_device_train_batch_size=8, learning_rate=2e-4,
                       logging_steps=20, save_strategy="no", report_to="none", seed=0, bf16=torch.cuda.is_available(), max_length=512)
    lora = LoraConfig(r=a.rank, lora_alpha=2 * a.rank, target_modules=["q_proj", "k_proj", "v_proj", "o_proj"], task_type="CAUSAL_LM")
    trainer = SFTTrainer(model=model, args=config, train_dataset=Dataset.from_list(rows), peft_config=lora, processing_class=tok)
    trainer.model.print_trainable_parameters()
    start = time.time()
    trainer.train()
    seconds = round(time.time() - start)
    tuned = trainer.model.merge_and_unload()
    after, got = measure(tuned, tok, names, test)
    print("fine-tuned: ", after)
    wrong = collections.Counter((want, g) for g, (_, want) in zip(got, test) if g != want)
    for (want, g), n in wrong.most_common(5):
        print(f"  {n}x {want} -> {g}")
    memory = round(torch.cuda.max_memory_allocated() / 2**30, 1) if torch.cuda.is_available() else None
    print(json.dumps({"before": before, "after": after, "seconds": seconds, "gpu_memory_gb": memory}))
    tuned.save_pretrained("tuned")
    tok.save_pretrained("tuned")


if __name__ == "__main__":
    main()
