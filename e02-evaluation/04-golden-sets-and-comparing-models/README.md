# E02-04: Golden sets and comparing models

> **Learning objectives.** After this lesson you can:
> - Build a clean, balanced golden set from raw cases.
> - Compare two models on the same cases and test whether the difference is real.
> - Avoid declaring a winner on a handful of cases.
>
> **Prerequisites:** [E02-03](../03-ai-as-a-judge/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How lopsided must a comparison be before you may believe it?](images/picture.png)

The same win share means different things. 60% wins prove nothing with 10 decisive cases, and a lot with 100 or more.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/04-golden-sets-and-comparing-models/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Choosing between two prompts or models is the decision you make most often. A small, careful set of cases that you reuse every time is worth more than many casual spot checks. And with small sets, differences you see may be noise.

## Intuition

A golden set is your reusable exam: real inputs, each with an agreed good answer or a check, balanced across the kinds of input you care about. Comparing two models is a paired contest on the same exam. Only the questions where they **disagree** tell you anything, and with few disagreements even a '3 to 1' result can be luck (p = 0.63).

## Concepts

- **Golden set:** curated cases with trusted expectations. Small but clean.
- **Duplicates:** the same question twice inflates the score for whatever the model memorised. Remove them after normalising.
- **Stratified sample:** take up to N cases from each tag (topic, difficulty, language) so one big group does not dominate.
- **Paired comparison:** run both models on the same cases and look at each case's outcome for both.
- **Sign test:** among cases where exactly one model passes, if the models were equal each would win half. The two-sided p-value for `k` wins out of `n` decisive cases is `2 * P(X <= min(k, n-k))` for `X ~ Binomial(n, 0.5)`, capped at 1.
- **p-value:** how surprising the result would be if the models were equal. Small (for example below 0.05) means luck alone would rarely produce such a gap. It is **not** the chance that the difference is real, and it says nothing about how big or useful the difference is.

## Walkthrough

Model A passes 9 cases that model B fails; B passes 1 that A fails; both agree on the other 40.

1. Decisive cases: 9 + 1 = 10.
2. If equal, each would win about 5. The chance of a split at least as lopsided as 9-1 (either way) is `2 * (C(10,0)+C(10,1)) / 2^10 = 2 * 11 / 1024 = 0.0215`.
3. p = 0.02 is below 0.05: A is **probably** better.
4. Now suppose A wins 6 and B wins 4: p = 0.75. No claim possible; collect more cases.

The lab builds each step.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Decisive cases | Wins needed for p < 0.05 | That is |
| --- | --- | --- |
| 10 | 9 | 90% |
| 20 | 15 | 75% |
| 50 | 33 | 66% |
| 100 | 61 | 61% |
| 200 | 115 | 57% |

- Only decisive cases count: 200 cases on which both agree add nothing.
- With 10 decisive cases you need 9 wins.
- "No difference proven" is not "proven equal": you may just have too few cases.

**Where this picture is wrong:** One comparison. If you compare twenty prompts, one of them will look better by luck.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is the share of decisive cases that the winner won, the other is the number of decisive cases, upwards the p-value. The orange sheet is the limit. How small may the lead be with 200 cases, and how large must it be with 20?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/04-golden-sets-and-comparing-models/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

Everything below the sheet is hard to explain by luck. With 20 cases the winner needs 75%, with 200 cases 60% is already well below the sheet.

**What this view hides:** The surface is drawn between the possible results. With 20 cases there is nothing between 75% and 80%.

</details>
<!-- end 3d -->

## In practice: the winner of a very small contest

```mermaid
flowchart LR
  G["Golden set: same cases for both"] --> A["Model A"]
  G --> B["Model B"]
  A & B --> D{"Do they disagree on the case?"}
  D -->|no| I["Says nothing about which is better"]
  D -->|yes| S["Count wins, then the sign test"]
  S --> V["Better, worse or not enough evidence"]
```

**A failure worth knowing (illustrative).** A team tries 20 prompt variants on one golden set, picks the best and quotes its p-value of 0.04. With 20 tries at a 0.05 threshold you *expect* about one "significant" result even if every variant is identical: the chance of at least one is `1 - 0.95 ** 20 = 64%`. Choose on one set, then confirm the single winner on cases you have not used.

**How many disagreements do you need?** With 5 decisive cases, even a 5-0 sweep gives p = 0.0625, which is not below 0.05. With 6, a 6-0 sweep gives 0.031. So if two models disagree on fewer than six cases, this test **cannot** declare a winner. Collect more cases instead of arguing.

**No difference is a result.** If quality is a tie, choose the cheaper, faster or simpler model. But "we found no difference" on 30 cases does not prove there is none; it may mean that the set is too small to see it.

**Keep the set alive.** Give it a version, record where each case came from, retire cases that every candidate passes, and add real failures each week. Keep a private portion that nobody tunes against.

**Before you ship, ask:** How many variants did we try before this one won? How many cases were decisive? Does the set still look like last month's traffic?

## Common mistakes

- Declaring a winner from 3 cases.
- Comparing models on different cases.
- Counting agreement cases as evidence.
- A golden set made only of easy cases.
- Never refreshing the golden set when real inputs change.

<details>
<summary>Optional deep dive</summary>

The sign test is simple and assumption-light but ignores how large each difference is. With real scores you can use a paired bootstrap or a paired t-test; the habit is the same: compare on the same cases and state how sure you are.

</details>

## Summary and key takeaways

- Keep a small, clean, balanced golden set; dedupe it.
- Compare models on identical cases.
- Only disagreements count; test them with a sign test.
- Small differences on small sets are noise.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/04-golden-sets-and-comparing-models/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Sign test (Wikipedia)](https://en.wikipedia.org/wiki/Sign_test)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E02-03 AI as a judge](../03-ai-as-a-judge/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-05 Evaluating a whole application](../05-evaluating-a-whole-application/README.md)
