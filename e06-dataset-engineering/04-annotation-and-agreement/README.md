# E06-04: Annotation and agreement

> **Learning objectives.** After this lesson you can:
> - Measure how much two annotators agree, beyond chance.
> - Resolve several annotators' labels and send ties to review.
> - Read a kappa value and say what to do about it.
>
> **Prerequisites:** [E06-01](../01-auditing-a-dataset/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Why is 90% agreement sometimes worthless?](images/picture.png)

Two people agree on 90% of the items. If nearly everything has the same label, much of that is luck, and kappa falls.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/04-annotation-and-agreement/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Labels written by people disagree. If two careful annotators agree only 60% of the time, no model can score 95% against those labels, and a finetune on them learns the noise. Measuring agreement tells you whether the task is clear before you spend on more labels.

## Intuition

If you and a colleague label the same 100 messages and match on 80, is that good? If 70 messages are the same class, you would match 58% by chance alone. Cohen's kappa subtracts the agreement you would get by luck: it says how far above chance you are.

## Concepts

- **Agreement rate:** the share of items where two annotators gave the same label.
- **Chance agreement:** the agreement expected if each annotator labelled at random with their own label frequencies: `pe = sum over labels of (share_a * share_b)`.
- **Cohen's kappa:** `(po - pe) / (1 - pe)` where `po` is the observed agreement. 1 is perfect, 0 is chance level, below 0 is worse than chance. If `pe` is 1, define kappa as 1.0 when `po` is 1 and 0.0 otherwise.
- **Bands (Landis and Koch, a common convention):** below 0 poor, 0 to 0.2 slight, 0.2 to 0.4 fair, 0.4 to 0.6 moderate, 0.6 to 0.8 substantial, above 0.8 almost perfect.
- **Resolving:** the majority label among annotators; a tie goes to a person.
- **Cause of low kappa:** usually unclear guidelines, not careless people.

## Walkthrough

Two annotators label four items: A = [1, 1, 0, 0], B = [1, 0, 0, 0].

1. Observed agreement `po` = 3 of 4 = 0.75.
2. A: half 1, half 0. B: a quarter 1, three quarters 0.
3. Chance `pe = 0.5*0.25 + 0.5*0.75 = 0.5`.
4. Kappa = `(0.75 - 0.5) / (1 - 0.5) = 0.5`: **moderate**.
5. **You** read the one disagreement (item 2) and find the guideline did not cover that case. Fix the guideline, relabel, re-measure.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Main label | Agreement by luck | Kappa at 90% agreement | Kappa at 95% agreement |
| --- | --- | --- | --- |
| 50% | 0.50 | 0.80 | 0.90 |
| 70% | 0.58 | 0.76 | 0.88 |
| 80% | 0.68 | 0.69 | 0.84 |
| 90% | 0.82 | 0.44 | 0.72 |
| 95% | 0.91 | -0.05 | 0.47 |

- Agreement alone rewards a boring dataset; kappa asks how much better than luck the pair is.
- At 95% "ok", 90% agreement is worse than two people who guess with the same habits.
- Always report both numbers and the share of the main label.

**Where this picture is wrong:** Both people use the labels equally often. And a low kappa can be the fault of the guideline, not of the people.
<!-- end results -->

<!-- real data: made by tools/build_playgrounds.py -->
## With real data

65 people voted on the same pairs of answers ([MT-Bench human judgments](https://huggingface.co/datasets/lmsys/mt_bench_human_judgments), CC BY 4.0). Two of them agree in 66% of the cases, which is a kappa of 0.47. Without ties it is 83% and 0.65. Nobody made a mistake: this is how much careful people differ on a question of taste.

**Do it yourself:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/04-annotation-and-agreement/real_data.ipynb) or open [real_data.ipynb](real_data.ipynb).
<!-- end real data -->

## In practice: the guideline that lived in one person's head

```mermaid
flowchart LR
  G["Guideline v1"] --> P["Pilot: 2 people, the same 50 items"]
  P --> K{"Kappa high enough?"}
  K -->|no| D["Discuss each disagreement"]
  D --> U["Add a rule and an example"]
  U --> P
  K -->|yes| S["Label the rest"]
  S --> C["Double-label 10% to catch drift"]
```

**A failure worth knowing (illustrative).** Two annotators reach a kappa of 0.41 on "is this reply polite?". Both are careful. One marks short replies as rude; the other does not. Twenty minutes over the disagreements produces a rule, "brief is not rude; rude needs an insult or a refusal to help", and the next round reaches 0.78. The money went into the guideline, not into more labels.

**Kappa can mislead on rare labels.** Suppose two people label 100 messages and agree on 95: 94 `safe` and 1 `unsafe`. The other 5 are split 3 and 2. Raw agreement is 0.95, but chance agreement is already about 0.93, so kappa is only about 0.26. Neither number alone tells the story. For rare labels, look directly at the items that *either* person marked `unsafe`, and see how often the other agreed.

**A good guideline has four parts.** A one-sentence definition of each label, two clear examples, two *borderline* examples with the decision, and what to do when unsure. "Unsure" should be a real option, because forced guesses look like knowledge.

**Disagreement can be the finding.** On questions of taste or harm, thoughtful people differ. A single majority label deletes that. Keep the individual votes; items with split votes make poor test cases and excellent discussion.

**Before you ship, ask:** What did annotators disagree about, and is it written down now? Is there an "unsure" option? What score would a second *person* get on this test?

## Common mistakes

- Reporting raw agreement on an unbalanced label set.
- Blaming annotators when the guideline is vague.
- Using the majority of two annotators (a tie is possible).
- Skipping a pilot round before labelling thousands.
- Never measuring agreement again after the guideline changes.

<details>
<summary>Optional deep dive</summary>

Kappa is for two annotators; other measures handle many. Also, a model used as an annotator can be compared with humans using the same measures (see E02-03).

</details>

## Summary and key takeaways

- Measure agreement beyond chance with kappa.
- Low kappa usually means the guideline needs work.
- Resolve by majority; send ties to review.
- Run a small pilot before the full labelling job.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/04-annotation-and-agreement/lab.ipynb)

**Say it aloud:** [interview questions for E06](../../study/interview/e06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Cohen's kappa (Wikipedia)](https://en.wikipedia.org/wiki/Cohen%27s_kappa)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: data science](https://github.com/NirajTarway/ai-odyssey/tree/main/02-data-science)

---
Previous: [E06-03 Synthetic data and its limits](../03-synthetic-data-and-its-limits/README.md) · Module: [E06 Dataset engineering](../README.md) · Next: [E07-01 Measuring latency and throughput](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md)
