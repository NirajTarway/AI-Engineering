# E05-03: Preparing finetuning data

> **Learning objectives.** After this lesson you can:
> - Convert raw examples into the chat-style records most finetuning services expect.
> - Validate records and report each problem.
> - Split into training and validation sets without leakage.
>
> **Prerequisites:** [E05-02](../02-what-finetuning-costs/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does a leak do to your validation score?](images/picture.png)

Copies of training rows in the validation set are free points. With 20% copies, a model that is really at 0.70 seems to reach 0.76.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/03-preparing-finetuning-data/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Copies in the validation set | True 0.50 | True 0.70 | True 0.90 |
| --- | --- | --- | --- |
| 0% | 0.50 | 0.70 | 0.90 |
| 5% | 0.53 | 0.71 | 0.91 |
| 10% | 0.55 | 0.73 | 0.91 |
| 20% | 0.60 | 0.76 | 0.92 |
| 40% | 0.70 | 0.82 | 0.94 |

- The weaker the model, the larger the lie: leaks make bad models look good.
- The leak also hides the comparison: all candidates move closer together.
- The cure costs one line: split by group (same question, same customer) and check for overlap.

**Where this picture is wrong:** The model knows every training row by heart here. Real models memorise part of them.
<!-- end results -->

## In practice: the validation set that already knew the answers

```mermaid
flowchart LR
  R["Raw examples"] --> C["Convert"] --> V["Validate"] --> D["Remove duplicates and near-duplicates"]
  D --> G["Group related rows"]
  G --> S["Split by group"]
  S --> T["Train"]
  S --> H["Validation"]
  T & H --> L["Leakage check"]
```

**A failure worth knowing (illustrative).** The validation score is 0.96 and production is 0.71. The data came from support conversations, and each conversation produced about ten examples. The split was by *example*, so nine turns of a conversation were in training and the tenth in validation. No text was repeated, so the leakage check stayed silent. **Split by group**: keep everything from one conversation, customer or document on the same side.

**Exact matching is a weak leak detector.** The lab compares normalised text. `Reset my password` and `how do I reset my password` pass as different. Run the near-duplicate check from [E06-02](../../e06-dataset-engineering/02-curating-and-deduplicating/README.md) **across** the two sets as well.

**Conflicts teach confusion.** The lab keeps the first answer when a question repeats. If the copies had *different* answers, that is worth more attention than the duplicate itself: people disagree about the right behaviour, and the model will learn both. List conflicts and settle them before training.

**Time is a group too.** If the product will face next month's questions, train on older data and validate on the newest. A random split asks an easier question than reality does.

**Hash splits are approximate.** With few rows, a 20% hash split may give 10% or 30%. That is the price of a split that stays stable as data grows; check the actual sizes.

**Before you ship, ask:** What links rows together, and did we split on it? How many questions have conflicting answers? Is there anything here we may not upload?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/03-preparing-finetuning-data/lab.ipynb)

**Say it aloud:** [interview questions for E05](../../study/interview/e05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)

See also: [AI Odyssey: fine-tune a small model](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/03-fine-tune-small-model) ([being written; read this until then](../../WHILE_YOU_WAIT.md#fine-tuning))

**With real tools:** [E10-08 fine-tune with LoRA and serve it](../../e10-frameworks-and-tools/08-finetune-with-lora/README.md)

---
Previous: [E05-02 What parameter-efficient finetuning costs and saves](../02-what-finetuning-costs/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E05-04 Evaluating a finetuned model](../04-evaluating-a-finetuned-model/README.md)
