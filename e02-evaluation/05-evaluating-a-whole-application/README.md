# E02-05: Evaluating a whole application

> **Learning objectives.** After this lesson you can:
> - Score results by slice, not only overall.
> - Write a regression gate that blocks a release when quality drops.
> - Flag slices with too few cases to trust.
>
> **Prerequisites:** [E02-04](../04-golden-sets-and-comparing-models/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Can a good average hide a broken group?](images/picture.png)

One group of users drops by 0.15. If the group is 10% of the test set, the overall score moves by only 0.015 and the release looks fine.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/05-evaluating-a-whole-application/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

An application is more than one model call: retrieval, prompts, rules and the model change together. An overall score can hold steady while one important group of users gets worse. A gate that compares the new version with the old one, by slice, is what lets a team change things with confidence.

## Intuition

A regression gate is a smoke alarm for quality. Every release candidate is run on the golden set and compared with the version in production. If the total falls, or any slice falls more than you allow, the release stops until a person decides.

## Concepts

- **Slice:** a named group of cases (a topic, a language, a user type). Slice scores reveal harm that the overall average hides.
- **Overall drop:** `baseline_rate - candidate_rate`.
- **Regression gate:** a rule that returns pass or fail plus the reasons, comparing candidate with baseline: overall drop at most `max_drop`; every slice drop at most `max_slice_drop`; no slice missing.
- **Thin slice:** a slice with fewer than a minimum number of cases. Its score is too noisy to gate on, so flag it rather than trust it.
- **Waiver:** a deliberate, written decision by a person to release despite a failed gate. The gate returns reasons so the waiver can be informed.

## Walkthrough

Baseline overall is 0.90; the candidate is 0.89. Overall drop 0.01 is under the 0.02 limit.

1. But slice `refunds` went from 0.95 to 0.80: a drop of 0.15 against a limit of 0.05.
2. The gate fails with the reason `slice refunds dropped 0.15`.
3. The slice `legal` has only 3 cases: it is flagged as thin, so you do not conclude much from it either way.
4. **You** read the reasons, decide whether to fix or to waive in writing.

The overall score alone would have let this release through.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Slice share | Overall drop | Overall gate (limit 0.02) | With +0.01 elsewhere |
| --- | --- | --- | --- |
| 5% | 0.007 | lets it pass | -0.002 |
| 10% | 0.015 | lets it pass | +0.006 |
| 20% | 0.030 | stops it | +0.022 |
| 30% | 0.045 | stops it | +0.038 |

- The overall score notices only when the group is large: small groups can collapse in silence.
- Gains elsewhere hide the damage completely.
- The remedy is not a stricter overall limit but a limit per slice.

**Where this picture is wrong:** The other groups stay exactly equal here. A real change moves every slice a little, partly by luck, so thin slices need more cases.
<!-- end results -->

## In practice: the average that hid a language

```mermaid
flowchart LR
  PR["Change to a prompt, model or index"] --> CI["Run the golden set"]
  CI --> O{"Overall drop within limit?"}
  O -->|no| STOP["Block, list the reasons"]
  O -->|yes| S{"Every slice within limit?"}
  S -->|no| STOP
  S -->|yes| M["Merge"]
  STOP --> H["A person fixes it or signs a waiver"]
```

**A failure worth knowing (illustrative).** Overall quality rises from 0.88 to 0.90 and the release goes out. Portuguese, 4% of traffic, fell from 0.86 to 0.55: `0.04 * 0.31 = 0.012`, about one point of the average, easily hidden by gains elsewhere. Users in one country saw the product break while the dashboard went up.

**Thresholds must respect noise.** A slice of 20 cases moves 5 points when a *single* answer changes. A 0.05 slice limit on such a slice is one answer away from an alarm all the time, and people learn to ignore an alarm that always rings. Either make the slice bigger, or set its limit in *cases* ("no more than two new failures").

**Evaluate the parts as well as the whole.** An end-to-end score tells you *that* something broke. Scores for retrieval, for the prompt given perfect context, and for the output format tell you *where*. A quick test: hand the model the correct passage directly. If the answer is still wrong, retrieval is not your problem.

**Before you ship, ask:** Which slices would embarrass us, and are they in the report? How many cases does each have? When did the gate last block something, and was it right?

## Common mistakes

- Gating only on the overall average.
- Setting limits after seeing the failure.
- Trusting scores on slices with 3 cases.
- A gate with no reasons, so nobody knows what to fix.
- Waiving silently.

<details>
<summary>Optional deep dive</summary>

Gates are most useful in the continuous-integration pipeline, run on every change to prompts, retrieval settings or models. Keep the run cheap (cached model answers for unchanged cases) so people do not skip it.

</details>

## Summary and key takeaways

- Score by slice as well as overall.
- A gate compares candidate with baseline and returns reasons.
- Flag thin slices.
- Releasing despite a failure is a recorded human decision.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/05-evaluating-a-whole-application/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications)) · [Agentic Engineering: M06-05 CI gates](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/05-ci-gates)

---
Previous: [E02-04 Golden sets and comparing models](../04-golden-sets-and-comparing-models/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-06 Error analysis and validating a judge](../06-error-analysis/README.md)
