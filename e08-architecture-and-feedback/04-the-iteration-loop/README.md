# E08-04: The iteration loop

> **Learning objectives.** After this lesson you can:
> - Group failures into themes and rank what to fix first.
> - Apply a release gate with explicit, recorded waivers.
> - Detect quality drift from a history of scores.
>
> **Prerequisites:** [E08-03](../03-user-feedback-as-data/README.md), [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Alarm early or alarm rarely?](images/picture.png)

The quality falls by 0.05 on day 60. A short window reacts fast and cries wolf; a long window is calm and late.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/04-the-iteration-loop/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Shipping once is easy. The work is the loop: see failures, pick the most valuable fix, change one thing, check the gate, release, and watch for drift. Teams without the loop either fix whatever was reported last or never ship.

## Intuition

Think of a weekly rhythm. Monday: read the failures and group them by theme. Tuesday: choose the theme with the most total impact. Midweek: fix and re-run the evaluation. Thursday: the gate decides, with any waiver written down. Always: a drift alarm on the quality history catches slow decay between releases.

## Concepts

- **Failure record:** `{"id", "tag", "impact"}` where impact is 1 (minor) to 5 (severe).
- **Triage:** group by tag: count and total impact.
- **Priority:** total impact (count times average impact) descending, ties by tag name.
- **Release gate:** all metrics meet thresholds (`(direction, limit)` as in E01-03); a metric may be **waived** by name, which is recorded as a reason so it is visible.
- **Changelog entry:** version, changes and the metrics at release.
- **Drift alert:** with a history of scores, compare the mean of the last `window` scores with the mean of the `window` before; alert when it fell by more than `drop`. Needs `2 * window` points.

## Walkthrough

Failures: `format` x3 (impact 2 each), `refund` x2 (impact 5 each), `tone` x1 (impact 1).

1. Total impact: format 6, refund 10, tone 1.
2. Priority: refund, format, tone. **You** fix `refund` first although `format` has more reports.
3. Gate: correct 0.86 against min 0.85 passes; p95 3,400 ms against max 3,000 fails. A **waiver** for `p95_ms` lets the release go, recorded as `waived: p95_ms`.
4. Weekly scores 0.90, 0.90, 0.89, 0.82, 0.83, 0.82: last three mean 0.823, earlier three 0.897: dropped 0.073 > 0.05: **drift alert**.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Window | False alarms per year | Days until the drop is noticed |
| --- | --- | --- |
| 1 day | 48.9 | 1.4 |
| 3 days | 10.0 | 2.5 |
| 7 days | 0.8 | 4.6 |
| 14 days | 0.0 | 8.8 |
| 28 days | 0.0 | 17.2 |

- There is no window without a price: choose by what a false alarm costs you and what a late one costs.
- An alarm that rings every week without reason is switched off by people, and then it protects nobody.
- Less noise (more cases per day) improves both sides at once.

**Where this picture is wrong:** One sudden drop. Slow decay is harder: compare with a fixed reference, not with last month.
<!-- end results -->

## In practice: the drift that was not the model

```mermaid
flowchart LR
  O["Observe: traces, feedback"] --> E["Error analysis"]
  E --> P["Pick the costliest theme"]
  P --> C["Change ONE thing"]
  C --> G{"Gate"}
  G -->|fail| P
  G -->|pass| R["Release to a small share"]
  R --> W["Watch, then widen or roll back"]
  W --> O
```

**A failure worth knowing (illustrative).** The weekly score falls from 0.90 to 0.82 and the drift alarm fires. The team blames the provider and spends a week testing other models. The real cause is a marketing campaign that brought a new kind of customer with new questions. To tell the cases apart, run **two** scores. A *fixed* golden set that drops means the system changed (model, index, code). A *live sample* that drops while the fixed set holds means the world changed (users, documents).

**Noise looks like drift.** A weekly score from 50 cases moves by several points on its own (E02-01). Before you set `drop=0.05`, look at how much the score wandered during quiet weeks.

**Release in stages.** *Shadow*: the new version answers in the background and nobody sees it. *Canary*: 5% of users get it. Then everyone. Each stage catches what the one before cannot, and each needs a written rule for going back.

**Impact needs a price.** The lab adds up scores from 1 to 5. In real triage, also ask how hard the fix is. A medium problem you can fix today often beats a large one that needs a month, as long as you decide it openly.

**Close the loop.** Every fixed failure becomes a permanent test case. That is how a product improves for good: the golden set grows exactly where the product once broke.

**Before you ship, ask:** If the score drops, how do we tell whether *we* changed or the *users* did? What is the rollback rule for the canary? Did last month's fixes become test cases?

## Common mistakes

- Fixing the most recent complaint, not the most costly theme.
- A waiver nobody records.
- Changing prompt, model and retrieval in one release.
- No drift check between releases.
- A gate that is relaxed whenever it blocks.

<details>
<summary>Optional deep dive</summary>

Providers can change a hosted model behind the same name, and your users' questions change over time. Drift checks on a fixed golden set and on live samples catch both.

</details>

## Summary and key takeaways

- Group failures; rank by total impact.
- Change one thing; run the gate.
- Waivers are explicit and recorded.
- Watch for drift between releases.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/04-the-iteration-loop/lab.ipynb)

**Say it aloud:** [interview questions for E08](../../study/interview/e08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) ([being written; read this until then](../../WHILE_YOU_WAIT.md#monitoring-and-drift)) · [Agentic Engineering: M06-05 CI gates](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/05-ci-gates)

---
Previous: [E08-03 User feedback as data](../03-user-feedback-as-data/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E09-01 From code to a running service](../../e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md)
