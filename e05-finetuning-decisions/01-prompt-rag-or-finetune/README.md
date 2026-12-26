# E05-01: Prompt, RAG or finetune?

> **Learning objectives.** After this lesson you can:
> - State what each approach changes: instructions, knowledge or behaviour.
> - Apply an ordered set of rules to choose between them for a situation.
> - Name the evidence you need before you finetune.
>
> **Prerequisites:** [E04-03](../../e04-rag-and-agents/03-rag-in-production/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Prompt, RAG or finetune?](images/picture.png)

The lesson's rule as a map. Changing knowledge never leads to finetuning, however many examples you have.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/01-prompt-rag-or-finetune/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Finetuning feels like the serious option, so teams reach for it early. It costs data, compute, evaluation and maintenance, and it is the wrong tool for most knowledge problems. A clear order of questions saves months.

## Intuition

Think of three ways to help a new hire. **Prompting** is giving clear instructions and examples. **Retrieval** is giving them the manual to look things up. **Finetuning** is sending them on a training course so the behaviour becomes habit. Try the cheapest first; train only when the habit itself is the problem.

## Concepts

- **Prompting:** changes instructions and examples. Cheapest, instant, fully reversible.
- **RAG:** adds knowledge at call time. Right when facts change, are private or must be cited.
- **Finetuning:** changes the model's behaviour (style, format, a skill, shorter prompts). Poor at injecting facts that change.
- **Baseline vs target:** if a good prompt already reaches the target on your golden set, stop.
- **Prerequisites for finetuning:** a measured baseline, a golden set, enough clean examples, and a reason (format, style, cost or latency) that prompting cannot meet.
- The lab's rules are a **teaching heuristic**, not a law: real choices also depend on provider options and budget.

## Walkthrough

Situation 1: support bot must quote the current refund policy; the policy changes monthly. Baseline 0.6, target 0.9.

1. Baseline below target, so we continue.
2. Knowledge changes: **RAG**.

Situation 2: a classifier must return a strict JSON format; prompting reaches 0.82, target 0.95; 5,000 labelled examples; per-call cost matters.

1. Baseline below target; knowledge is stable.
2. Plenty of examples; the need is format and cost: **finetune**, after checking the golden set is ready.

Situation 3: a prompt already scores 0.93 against a 0.9 target: **keep the prompt**.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Situation | Baseline | Examples | Knowledge | Decision |
| --- | --- | --- | --- | --- |
| Refund policy, changes monthly | 0.6 | 200 | changes | RAG |
| Strict JSON classifier | 0.82 | 5000 | stable | finetune |
| Prompt already good | 0.93 | 5000 | stable | keep the prompt |
| Rare language, few examples | 0.7 | 150 | stable | better prompt, collect data |
| Changing prices, many examples | 0.7 | 20000 | changes | RAG |

- The first question is not "how do we train?" but "is the baseline good enough already?"
- With changing knowledge the whole area below the target says RAG.
- Below the minimum number of examples, the answer is to improve the prompt and collect data.

**Where this picture is wrong:** A rule of thumb with sharp borders. Real decisions are softer near the lines, and RAG plus finetuning can be right together.
<!-- end results -->

## In practice: the finetune that memorised last year's prices

```mermaid
flowchart TD
  A["Quality below target"] --> B{"Read 30 failures: what is wrong?"}
  B -->|"unclear instructions"| P["Improve the prompt"]
  B -->|"missing or old facts"| R["Add retrieval"]
  B -->|"right facts, wrong form or tone"| E["Add examples"]
  E --> F{"Still short, with enough clean data?"}
  F -->|yes| T["Finetune, then compare with the best prompt"]
  F -->|no| P
```

**A failure worth knowing (illustrative).** A shop finetunes a model on its catalogue so that it "knows the products". Two weeks later prices change. The model keeps quoting the old ones, fluently and without a source, and the only repair is another training run. With retrieval, the fix would have been one database row.

**Diagnose before you choose.** The decision rarely comes from a debate about techniques. It comes from reading failures. If the answer is *wrong because it lacked a fact*, that is an information problem, so think retrieval. If the fact was present and the answer has the wrong *shape, tone or length*, that is a behaviour problem, so think examples first and finetuning later.

**Count the whole bill.** A finetuned model is something you own. You maintain its dataset, re-run its evaluation, and repeat the work when the base model is retired or a better one appears. Sometimes a newer general model with a good prompt beats last year's finetune on the day it is released, so keep your best prompt as a living competitor.

**Where finetuning does pay.** A narrow, stable, high-volume task; a strict output format; or **distillation**, where a small model learns from a larger model's checked answers so that each call becomes cheaper and faster. Check that the larger model's terms allow it.

**Before you ship, ask:** What did the failures have in common? Who retrains this in six months? Did we compare with our best prompt, or with a lazy one?

## Common mistakes

- Finetuning to add facts that change.
- Finetuning without a baseline.
- Starting with 30 examples.
- Treating finetuning as a one-off: models and data change, so you retrain.
- Skipping the prompt-engineering step.

<details>
<summary>Optional deep dive</summary>

Techniques combine: a finetuned model with retrieval and a good prompt is common. The question is which problem each part solves, and whether you can measure it.

</details>

## Summary and key takeaways

- Prompt first, retrieval for changing knowledge, finetune for behaviour.
- Stop when the baseline meets the target.
- Finetune only with a baseline, a golden set and enough clean data.
- Facts belong in retrieval.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/01-prompt-rag-or-finetune/lab.ipynb)

**Say it aloud:** [interview questions for E05](../../study/interview/e05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)

See also: [AI Odyssey: prompt vs RAG vs fine-tune](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/01-prompt-vs-rag-vs-fine-tune) ([being written; read this until then](../../WHILE_YOU_WAIT.md#fine-tuning))

**With real tools:** [E10-08 fine-tune with LoRA and serve it](../../e10-frameworks-and-tools/08-finetune-with-lora/README.md)

---
Previous: [E04-07 Tools that are hard to misuse](../../e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-02 What parameter-efficient finetuning costs and saves](../02-what-finetuning-costs/README.md)
