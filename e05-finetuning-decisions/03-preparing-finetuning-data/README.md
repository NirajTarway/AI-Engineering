# E05-03: Preparing finetuning data

> **Learning objectives.** After this lesson you can:
> - Convert raw examples into the chat-style records most finetuning services expect.
> - Validate records and report each problem.
> - Split into training and validation sets without leakage.
>
> **Prerequisites:** [E05-02](../02-what-finetuning-costs/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Finetuning learns exactly what you show it, including your mistakes and your duplicates. Most failed finetunes trace back to data: wrong format, repeated examples, labels that disagree, and a validation set that contains the training questions so the score looks better than the truth.

## Intuition

Your dataset is the curriculum. Before sending it anywhere, you proofread it: is every example complete, is the answer the one you want the model to give, does any question appear twice, and is the exam (validation set) free of questions the student already saw?

## Concepts

- **Chat record:** `{"messages": [{role: system?}, {role: user}, {role: assistant}]}`. Providers differ in details, so check your provider's format; this lab uses the common shape.
- **Validation of records:** roles in a valid order, every content non-empty.
- **Deduplication:** one example per distinct user message (after normalising).
- **Train/validation split:** hold out a share of examples to measure generalisation. Split **after** deduplication, deterministically (hash-based), so reruns give the same split.
- **Leakage:** the same input in both sets. It inflates the validation score.
- **JSONL:** one JSON object per line, the usual upload format.

## Walkthrough

Raw examples: 6 pairs, two of them the same question with different capitalisation.

1. Convert each to a chat record.
2. Validate: one record has an empty assistant answer: reported, removed.
3. Dedupe: the repeated question keeps its first answer. 4 records remain.
4. Split at 25% validation using a hash of the question: 3 train, 1 validation, the same on every run.
5. Leakage check: no user message in both sets. Write `train.jsonl` and `val.jsonl` with sorted keys so file diffs are stable.

## Common mistakes

- Splitting before deduplicating, so duplicates land on both sides.
- A random split with no seed: results change between runs.
- Training on answers that were never reviewed.
- Mixed formats in one file.
- Putting secrets or personal data in training files that you upload.

<details>
<summary>Optional deep dive</summary>

Quality beats quantity: a few hundred excellent, consistent examples often beat thousands of noisy ones. Review a sample by hand, and check that your examples cover the hard cases, not just the common ones.

</details>

## Summary and key takeaways

- Convert, validate, dedupe, then split.
- Split deterministically, after dedupe.
- Check for leakage.
- Review by hand and never include secrets.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)

See also: [AI Odyssey: fine-tune a small model](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/03-fine-tune-small-model)

---
Previous: [E05-02 What parameter-efficient finetuning costs and saves](../../e05-finetuning-decisions/02-what-finetuning-costs/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-04 Evaluating a finetuned model](../../e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md)
