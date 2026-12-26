# E01-03: Planning an AI product

> **Learning objectives.** After this lesson you can:
> - Write a one-page product brief with a use case, a success metric and a failure budget.
> - Turn measured results into a go/no-go decision that you can defend.
> - Choose between building, buying and not using a model, with reasons.
>
> **Prerequisites:** [E01-01](../01-from-ml-engineering-to-ai-engineering/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How often does a pilot give the right go or no-go?](images/picture.png)

A threshold of 0.85 and three pilot sizes. A pilot of 20 answers often says "go" to a product that is really at 0.80.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/03-planning-an-ai-product/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Products built on models fail less from the model than from vague goals: 'make support smarter' has no test. A brief with a number you can check turns the project into engineering. It also gives you a way to say no.

## Intuition

A brief is the contract between you and your future self. Before any code it answers: who is helped, what counts as success, what failure is tolerable, and what happens when the model is wrong. If you cannot state the success metric as a number measured on examples, you are not ready to build.

## Concepts

- **Use case:** one sentence naming the user, the task and the outcome.
- **Success metric:** a measured number with a threshold (for example 'at least 85% of answers correct on 100 test questions').
- **Failure budget:** how often a failure is acceptable, and how bad the worst failure may be. A wrong answer about opening hours and a wrong answer about medicine are not the same.
- **Human fallback:** what happens when the system is unsure or wrong.
- **Build, buy or skip:** build around a hosted model, adopt a ready product, or do not use a model.
- **Go/no-go:** every metric must meet its threshold; one miss is a no-go.

## Walkthrough

A team proposes a 'refund-policy assistant'.

1. **You** write the use case: 'A support agent asks a question and gets the policy paragraph with the source, in under 3 seconds.'
2. **You** choose metrics: answer correct (>= 0.85), cites a source (>= 0.95), p95 latency (<= 3,000 ms).
3. **You** set the failure budget: wrong answers are shown to staff, not customers, so up to about one wrong in seven (the 0.85 threshold) is tolerable at launch.
4. A pilot gives correct 0.88, cites 0.90, latency 2,400. **You** compare each with its threshold: citation fails, so it is **no-go** until fixed.

The lab has you write `BRIEF.md` and the decision function.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| True quality | Pilot of 20 | Pilot of 100 | Pilot of 400 |
| --- | --- | --- | --- |
| 0.75 | 23% | 1% | 0% |
| 0.80 | 41% | 13% | 1% |
| 0.85 | 65% | 57% | 53% |
| 0.90 | 87% | 96% | 100% |
| 0.95 | 98% | 100% | 100% |

- A small pilot makes both mistakes: it lets weak products through and stops good ones.
- A product exactly at the threshold gets a coin toss, whatever the size of the pilot.
- Decide the size of the pilot from the mistake you fear, before you see the result.

**Where this picture is wrong:** It assumes that pilot questions are like real ones. If they are easier, no pilot size helps.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is the true quality, the other is the size of the pilot, upwards the chance of "go". Turn the view until you look along the pilot sizes: where is the slope gentle, and where is it a cliff?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/03-planning-an-ai-product/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

With 20 answers the chance of "go" climbs slowly, so wrong decisions happen on both sides. With 400 answers it is a cliff that stands exactly at the threshold.

**What this view hides:** The chance steps up and down a little between pilot sizes, because 85% of 30 answers is not a whole number. The view shows only sizes where it is.

</details>
<!-- end 3d -->

## In practice: the assistant nobody asked for

```mermaid
flowchart TD
  A["Problem in one sentence"] --> B{"Would a rule, a search box or a form solve it?"}
  B -->|yes| C["Skip the model"]
  B -->|no| D{"Can you state success as a number?"}
  D -->|no| E["Not ready: collect examples first"]
  D -->|yes| F{"Is a wrong answer recoverable?"}
  F -->|no| G["Human decides, model drafts"]
  F -->|yes| H["Pilot, measure, go or no-go"]
```

**A failure worth knowing (illustrative).** A company builds a chat assistant for its help pages. The pilot answers 88% of test questions correctly, so it launches, and support volume does not move. Customers mostly wanted to change a delivery date, which the assistant could only *describe*. The model metric was met; the product metric (fewer tickets) had never been written down.

**Write two kinds of metric.** A **model metric** says whether the answer is right. A **product metric** says whether anyone is better off: tickets avoided, minutes saved, tasks finished. You need both, plus one **guardrail metric** that must not get worse, such as complaints.

**Decide how much the human does.** Three common levels: the model *suggests* and a person acts; the model *acts* and a person approves; the model acts alone. Start at the first and move up only when your measurements justify it. The same accuracy can be fine at level one and reckless at level three.

**Plan past the demo.** A convincing demo often arrives in days, while the last few points of quality take most of the project. Put milestones on quality ("0.85 on the golden set"), not on features.

**Before you ship, ask:** Which product metric should move, and by when? What does the user see when the answer is wrong? What result would make us stop?

## Common mistakes

- A goal with no number.
- Success measured on the team's favourite examples.
- No plan for when the model is wrong.
- Averaging metrics so that a failing one is hidden by a good one.
- Choosing 'build' because it is fun.

<details>
<summary>Optional deep dive</summary>

Latency and cost metrics are 'lower is better'; accuracy is 'higher is better'. Encode the direction explicitly, or a function that only knows 'higher' will approve a slow product.

</details>

## Summary and key takeaways

- Write the brief before code: use case, metrics with thresholds, failure budget, fallback.
- Every metric must pass; report which ones fail.
- Pick build, buy or skip with reasons.
- A metric you cannot measure on examples is not yet a metric.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/03-planning-an-ai-product/lab.ipynb)

**Say it aloud:** [interview questions for E01](../../study/interview/e01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [People + AI Guidebook (Google PAIR)](https://pair.withgoogle.com/guidebook/)

See also: [Agentic Engineering: M05-01 writing specs](https://github.com/NirajTarway/agentic-engineering/tree/main/m05-spec-context/01-writing-specs-and-acceptance-criteria)

---
Previous: [E01-02 Foundation models for builders](../02-foundation-models-for-builders/README.md) · Module: [E01 Foundations of AI products](../README.md) · Next: [E01-04 Calling models well](../04-calling-models-well/README.md)
