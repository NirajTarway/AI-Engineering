# E10-08: Fine-tune with LoRA and serve it

> **Learning objectives.** After this lesson you can:
> - Fine-tune a small open model with LoRA on your own examples, for real.
> - Prove with a held-out set that it beats the prompt-only baseline.
> - Serve the model behind an OpenAI-compatible address.
>
> **Prerequisites:** [E05-01](../../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) to [E05-04](../../e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md), [E07-01](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md), [E07-02](../../e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) · **Time:** about 90 minutes · **Tools:** Python 3.11+, PyTorch 2.16.0, Transformers 5.27.1 and PEFT 0.22.0 for the lab (any CPU, a few hundred MB to install). The real run also uses TRL 1.20.0 and a graphics card, your own or a free one in Colab.

**Do the real run:** [finetune.ipynb](finetune.ipynb) is `train.py` as a notebook. In Colab choose *Runtime → Change runtime type → GPU* first. [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/08-finetune-with-lora/finetune.ipynb) *(Run by us in Jupyter on the laptop, not in Colab.)*

## Why it matters

Module E05 taught when to fine-tune, and its labs only calculated. Here you do it. A small open model sorts bank customers' questions into 20 topics. With a prompt alone it is right in 22% of cases. After less than four minutes of training on a laptop's graphics card it is right in 92%. The lab then makes you build the parts where such runs go wrong without an error message.

## Intuition

A pianist learns a new style. They do not learn to walk and speak again: almost everything stays as it is, and a small, precise adjustment is added on top. LoRA does this with a network. The big matrices are frozen. Beside each one sits a thin pair of small matrices, and only these learn.

## Concepts

- **LoRA:** instead of changing a matrix W, learn a correction `scale * B @ A` with two thin matrices. `A` has shape rank x inputs, `B` outputs x rank.
- **Rank:** how thin they are. 8 or 16 is a common start.
- **QLoRA:** the same, with the frozen weights stored in 4 bits, so that larger models fit into the memory.
- **Merging:** adding the correction to the matrix once. The model then has its old size and speed.
- **Label mask:** the loss looks only at tokens whose label is not `-100`. The prompt gets `-100`.
- **Chat template:** the exact text around each message, with special tokens. It must be the same in training and in use.
- **PEFT** adds LoRA to a model, **TRL** runs the training, **vLLM** or **Ollama** serve the result.

## Walkthrough

**By hand, for one layer.** A matrix of 256 x 256 has 65,536 numbers. LoRA with rank 8 adds 8 x 256 + 256 x 8 = 4,096: 6.25% of the matrix. In a large layer of 4,096 x 4,096 the same rank is 65,536 of 16.8 million: 0.4%.

`B` starts with zeros, so `B @ A` is zero, and before training the model answers exactly as before. If `A` were zero too, nothing would ever learn: each one's gradient is multiplied by the other.

**The real run** (`train.py`, RTX 4060 laptop card, 2026-12-26). Model: Qwen3-0.6B. Data: BANKING77, real questions of bank customers, 20 topics, 40 training and at most 20 test questions per topic:

| | Prompt only | After LoRA |
|---|---|---|
| Right topic, 398 held-out questions | 21.9% | **92.2%** |
| Ten questions about other things | 6 of 10 | 8 of 10 |

- 800 examples, seen twice; 223 seconds; at most 2.7 GB of the card's memory.
- 2,293,760 of 598 million numbers were trained: 0.38%.
- The mistakes that remain are reasonable: `card_arrival` against `card_delivery_estimate` confuses people, too.
- "Other things" did not suffer. Ten questions are too few to say more: 6 and 8 of 10 may be chance.

**An honest comparison** would also try a larger model with only a prompt, and examples in the prompt (E05-01). 22% is what *this small* model does with *this* prompt.

## What it hides

TRL builds the label mask, the chat template and the batches from your examples. If one of them is wrong, the loss still goes down. Look at one example as the model sees it before you train. And read what a library downloads: with the optional package `kernels` installed, Transformers 5 fetches faster replacement code from the internet *while loading a model*. Our first run failed because of it. `train.py` passes `use_kernels=False`; the environment variable `USE_HUB_KERNELS=0` does the same for a server.

## In practice: the model that had already seen the exam

```mermaid
flowchart LR
  D["Labelled examples"] --> S{"Split by a hash<br/>of the text"}
  S --> TR["Training set"]
  S --> TE["Held-out set"]
  B["Base model"] --> E1["Score with a prompt"]
  TE --> E1
  B --> L["Train LoRA"]
  TR --> L
  L --> M["Merge"]
  M --> E2["Score again,<br/>and other tasks"]
  TE --> E2
  E1 & E2 --> G{"Better, and<br/>nothing damaged?"}
  G -- yes --> V["Serve"]
  G -- no --> P["Keep the prompt"]
```

**A failure worth knowing (illustrative).** A team reports 98% after fine-tuning. In production it is 81%. Their tickets contained many texts twice, once from the web form and once from the e-mail copy, with other spaces and capitals. A random split put one copy into training and the other into the test. In exercise 5 you can measure how fast this happens: with every text present twice and 20% held out at random, 74% of the test texts have their twin in the training set. Split by the *cleaned* text, as the lab does.

**Serving it.** All of these offer an OpenAI-compatible address, so `live.py` and every other lab of this module work with them:

| Tool | Good for |
|---|---|
| **Ollama** | trying models on your own computer; uses compressed (GGUF) files |
| **vLLM** | many users at once on a Linux server with a graphics card: `vllm serve ./tuned` |
| **`transformers serve`** | a quick test of exactly the model you trained |

We ran the third. We did not run vLLM or Ollama for this lesson.

**Why servers collect requests.** `batch_speed.py` writes 100 tokens per request with the tuned model on the same laptop:

| Requests at once | Tokens per second | Seconds until all are done |
|---|---|---|
| 1 | 12 | 8.2 |
| 4 | 50 | 8.0 |
| 8 | 84 | 9.5 |
| 16 | 205 | 7.8 |

Sixteen people are served in the time of one: the card was mostly waiting. The computer was busy with other work, so your numbers will differ; the shape will not. Good servers go further with *continuous batching*: a new request joins a running batch.

**Before you ship, ask:** Which held-out set proves that this is better than a good prompt? May we use this data, and does the model's licence allow our use? Who trains it again when the topics change?

## Common mistakes

- Fine-tuning to teach facts that change: use retrieval.
- A random split of data with near-copies.
- Forgetting the end token: the model never stops.
- Another chat template in the server than in training.
- Reporting only the trained task and not what got worse.
- Comparing with a lazy prompt.

<details>
<summary>Optional deep dive</summary>

Why does a small rank suffice? The paper's idea is that the *change* needed for a new task is simple, even if the model is not. If a rank of 8 is not enough, try 16 or 32, or add more layers, before you reach for full training. Other methods follow the same frame: DPO learns from pairs of a better and a worse answer, and TRL has a trainer for it. It needs what is hardest to get: honest comparisons by people (E06-04).

</details>

## Summary and key takeaways

- LoRA trains well under 1% of a model and can be merged without a trace.
- Measure prompt-only first, on examples the training never saw.
- Mask the prompt, learn the end token, keep the template.
- Check what got worse, then decide.
- Batching is why serving many users costs little more than serving one.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for E10](../../study/interview/e10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page). Frameworks change quickly: the pages may describe a newer version than this lab's `requirements.txt`.

- [Hu et al.: the LoRA paper](https://arxiv.org/abs/2106.09685)
- [TRL: SFT trainer](https://huggingface.co/docs/trl/sft_trainer)
- [vLLM documentation](https://docs.vllm.ai/en/latest/)

See also: [AI Odyssey: LoRA and QLoRA](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/02-lora-and-qlora) ([being written; read this until then](../../WHILE_YOU_WAIT.md#fine-tuning))

---
Previous: [E10-07 Tracing and evaluating with standard tools](../07-tracing-and-evaluating/README.md) · Module: [E10 Frameworks and tools](../README.md) · Next: [E10-09 Framework or plain code?](../09-framework-or-plain-code/README.md)
