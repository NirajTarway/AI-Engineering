# E05-01: Prompt, RAG or finetune?

> **Learning objectives.** After this lesson you can:
> - State what each approach changes: instructions, knowledge or behaviour.
> - Apply an ordered set of rules to choose between them for a situation.
> - Name the evidence you need before you finetune.
>
> **Prerequisites:** [E04-03](../../e04-rag-and-agents/03-rag-in-production/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)

See also: [AI Odyssey: prompt vs RAG vs fine-tune](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/01-prompt-vs-rag-vs-fine-tune)

---
Previous: [E04-05 Evaluating and bounding agents](../../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-02 What parameter-efficient finetuning costs and saves](../../e05-finetuning-decisions/02-what-finetuning-costs/README.md)
