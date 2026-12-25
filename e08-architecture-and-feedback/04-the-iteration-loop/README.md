# E08-04: The iteration loop

> **Learning objectives.** After this lesson you can:
> - Group failures into themes and rank what to fix first.
> - Apply a release gate with explicit, recorded waivers.
> - Detect quality drift from a history of scores.
>
> **Prerequisites:** [E08-03](../03-user-feedback-as-data/README.md), [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) · [Agentic Engineering: M06-05 CI gates](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/05-ci-gates)

---
Previous: [E08-03 User feedback as data](../03-user-feedback-as-data/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [Capstone Capstone: a document Q&A product, from brief to release gate](../../capstone/README.md)
