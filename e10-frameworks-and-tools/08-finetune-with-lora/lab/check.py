"""Scorecard for this lab. Run: python check.py   (first: pip install -r requirements.txt)"""
import importlib, os, sys, tempfile, warnings
sys.path.insert(0, ".")
sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
os.environ["LANGSMITH_TRACING"] = "false"  # nothing leaves this computer
os.environ["ANONYMIZED_TELEMETRY"] = "False"
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    try:
        ok = bool(fn())
        why = ""
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok = False
        why = f" [{type(e).__name__}: {str(e)[:80]}]"
    RESULTS.append(ok)
    print(("  \u2714 " if ok else "  \u2718 ") + name + ("" if ok else f"\n      hint: {hint}{why}"))


def raises(kind, fn):
    try:
        fn()
    except kind as e:
        return str(e) or True
    return False


def load(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        sys.exit(f"Missing package: {e.name}. Run: pip install -r requirements.txt")


L = load("lora")
import torch
from torch import nn
from transformers import LlamaConfig, LlamaForCausalLM, logging as hf_logging

hf_logging.set_verbosity_error()
torch.manual_seed(0)
X = torch.randn(4, 256)


def layer(bias=False):
    base = nn.Linear(256, 256, bias=bias)
    return base, L.LoRALinear(base, rank=8, alpha=16)


def tiny():
    torch.manual_seed(0)
    return LlamaForCausalLM(LlamaConfig(vocab_size=64, hidden_size=32, intermediate_size=64, num_hidden_layers=2, num_attention_heads=2))


def learns():
    base, lora = layer()
    old, target = base.weight.clone(), X.flip(1)
    step = torch.optim.Adam([p for p in lora.parameters() if p.requires_grad], lr=0.01)
    losses = []
    for _ in range(60):
        loss = ((lora(X) - target) ** 2).mean()
        step.zero_grad(); loss.backward(); step.step()
        losses.append(loss.item())
    return losses[-1] < 0.1 * losses[0] and torch.equal(base.weight, old)


def merged():
    base, lora = layer(bias=True)
    with torch.no_grad():
        lora.B.normal_(0, 0.1)
    new, old = lora.merged(), base.weight.clone()
    return type(new) is nn.Linear and torch.allclose(new(X), lora(X), atol=1e-4) and not torch.allclose(new(X), base(X), atol=0.1) and torch.equal(base.weight, old)


def with_peft():
    model, ids = tiny(), torch.arange(10)[None]
    before = model(ids).logits.detach()
    tuned = L.add_lora(model)
    same = torch.allclose(tuned(ids).logits, before, atol=1e-5)
    config = tuned.peft_config["default"]
    return same and L.count_parameters(tuned)[0] == 2048 and (config.r, config.lora_alpha) == (8, 16)


def no_leaks():
    data = [{"text": f"Question {i}", "label": "a"} for i in range(500)]
    train, test = L.split(data)
    twins = [{"text": f"  question   {i} ", "label": "a"} for i in range(500)]
    clean = lambda rows: {" ".join(r["text"].lower().split()) for r in rows}
    train2, test2 = L.split(data + twins)
    return 60 < len(test) < 140 and len(train) + len(test) == 500 and not clean(train2) & clean(test2) and clean(test) == clean(test2) and L.split(data[:50])[1] == [r for r in test if r in data[:50]]


check("a new LoRA layer answers exactly like the original", lambda: (lambda b, l: torch.equal(l(X), b(X)) and l.A.abs().sum() > 0)(*layer()), "B starts with zeros, A does not")
check("only A and B can learn: 4,096 of 69,632 numbers", lambda: L.count_parameters(layer()[1]) == (4096, 69632), "freeze base: requires_grad = False")
check("the layer learns while the original stays frozen", learns, "base(x) + scale * (x @ A.T @ B.T)")
check("the merged layer gives the same answers with one matrix", merged, "weight + scale * B @ A, in a NEW layer; copy the bias")
check("PEFT does the same for a whole model", with_peft, "get_peft_model with LoraConfig: r, lora_alpha = 2 * rank")
check("the loss sees only the answer, and the end", lambda: L.build_example([5, 6, 7], [8, 9], 0) == {"input_ids": [5, 6, 7, 8, 9, 0], "labels": [-100, -100, -100, 8, 9, 0]}, "-100 for every token of the prompt")
check("the same text never lands on both sides", no_leaks, "hash the cleaned text; first 8 hex digits modulo 100")
check("decide looks at what got worse, too", lambda: L.decide({"task": 0.6, "other": 0.9}, {"task": 0.9, "other": 0.9}) == "use the new model" and L.decide({"task": 0.6, "other": 0.9}, {"task": 0.95, "other": 0.8}) == "damaged" and L.decide({"task": 0.6, "other": 0.9}, {"task": 0.64, "other": 0.9}) == "keep the old model" and L.decide({"task": 0.6, "other": 0.9}, {"task": 0.65, "other": 0.88}) == "use the new model", "round the differences; check the damage first")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
