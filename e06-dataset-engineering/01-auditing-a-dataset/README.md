# E06-01: Auditing a dataset

> **Learning objectives.** After this lesson you can:
> - Run a first audit that finds empty rows, duplicates, label imbalance and length outliers.
> - Turn findings into a short list of issues to fix before using the data.
> - Explain why audits come before any training or evaluation.
>
> **Prerequisites:** [E05-03](../../e05-finetuning-decisions/03-preparing-finetuning-data/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Will your sample contain the rare case?](images/picture.png)

A case that makes up 1% of the traffic. In 200 random rows you probably have only one or two of them, which is not enough to test anything.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/01-auditing-a-dataset/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Every later number (a pass rate, a finetune gain) is computed from a dataset. If 15% of it is duplicated and one label makes up 95% of it, the numbers look good and mean little. An audit takes minutes and prevents weeks of chasing phantom results.

## Intuition

Before cooking, you look in the fridge: is anything empty, spoiled or bought five times? A dataset audit is that look. It does not fix anything, it produces a short, honest list of what is wrong and how much.

## Concepts

- **Row:** `{"text": ..., "label": ...}` in this lesson.
- **Empty row:** the text is empty or only whitespace.
- **Duplicate:** a row whose text, normalised (lower-case, single spaces), already appeared. Count the **extra** copies.
- **Label balance:** the share of each label. A label below 10% is rare enough to need attention.
- **Length outlier:** a row whose character length is more than `z` standard deviations from the mean (population standard deviation). Outliers are often truncated, pasted or corrupted rows.
- **Audit report:** counts and an ordered list of issues.

## Walkthrough

Ten rows: two are blank, one text appears three times, labels are `ok` x 9 and `bad` x 1.

1. Empty rows: indices 3 and 7.
2. Duplicates: the repeated text appears three times: 2 extra copies.
3. Balance: `ok` 0.9, `bad` 0.1. The smallest share is exactly 0.1, which is not below 0.1, so it is not flagged. (A single extra `ok` row would make `bad` rare.)
4. Length: one row has 2,000 characters among rows of about 40: outlier.
5. Issues list: `empty rows`, `duplicates`, `length outliers`. **You** fix these before anything else.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Rows | Expected rare rows (1%) | Chance of at least 1 | Chance of at least 5 |
| --- | --- | --- | --- |
| 100 | 1 | 63% | 0% |
| 200 | 2 | 87% | 5% |
| 500 | 5 | 99% | 56% |
| 1,000 | 10 | 100% | 97% |
| 2,000 | 20 | 100% | 100% |

- "We have 500 examples" says nothing about the rare case.
- To test rare cases, look for them on purpose instead of waiting for luck, and write down that you did.
- A classifier that never says "rare" is right 99% of the time: accuracy hides it.

**Where this picture is wrong:** Random, independent rows. Rare cases often come in bursts, which makes a single day's sample even more misleading.
<!-- end results -->

## In practice: the label that meant two things

```mermaid
flowchart LR
  D["Dataset"] --> A["Automatic audit: empty, duplicate, balance, length"]
  D --> H["Human audit: read 50 random rows"]
  A & H --> I["Issue list with counts"]
  I --> F["Fix, record what changed"]
  F --> D
```

**A failure worth knowing (illustrative).** An audit is clean: no blanks, no duplicates, balanced labels. The model still confuses `billing` and `refund`. Reading 50 rows takes twenty minutes and shows why: until March, one team filed refunds under `billing`. No statistic in this lab can see that. **Counting finds broken rows; reading finds broken meaning.** Do both.

**A blind spot in the outlier rule.** With `n` rows, no value can lie more than `sqrt(n - 1)` population standard deviations from the mean. For 5 rows that is exactly 2, so a limit of `z = 2` can *never* flag anything, however absurd the row. For 10 rows it is 3. One enormous row also inflates the standard deviation and can hide a second one. On small or skewed data, sort by length and look at both ends.

**Ask who is missing.** Balance over labels says nothing about balance over people. Count rows by language, region, device and date. A dataset collected in one week in December is a dataset about December.

**Write down what you learn.** A short data card (where the rows came from, when, who labelled them, known gaps, what they may be used for) saves the next person from rediscovering it, and the next person is often you.

**Before you ship, ask:** Who read a random sample, and what surprised them? Did a label change meaning over time? Which users are not in here?

## Common mistakes

- Starting to train or evaluate before looking at the data.
- Counting only exact string matches as duplicates.
- Ignoring a label that is only 2% of the data.
- Treating outliers as errors automatically: some are the interesting cases.
- Auditing once and never again as the data grows.

<details>
<summary>Optional deep dive</summary>

Audits also check coverage: do the rows span the kinds of input users really send? That needs a human reading a sample, which no function replaces.

</details>

## Summary and key takeaways

- Audit first: empty, duplicate, imbalance, outliers.
- Report counts, then fix.
- Rare labels and outliers need a human decision.
- Repeat the audit when data changes.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/01-auditing-a-dataset/lab.ipynb)

**Say it aloud:** [interview questions for E06](../../study/interview/e06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Data-Centric AI resource hub](https://datacentricai.org/)

See also: [AI Odyssey: data science](https://github.com/NirajTarway/ai-odyssey/tree/main/02-data-science)

---
Previous: [E05-04 Evaluating a finetuned model](../../e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) · Module: [E06 Dataset engineering](../README.md) · Next: [E06-02 Curating and deduplicating](../02-curating-and-deduplicating/README.md)
