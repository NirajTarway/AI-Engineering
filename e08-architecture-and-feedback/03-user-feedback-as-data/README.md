# E08-03: User feedback as data

> **Learning objectives.** After this lesson you can:
> - Turn explicit and implicit feedback into a score per answer.
> - Convert negative feedback into candidate evaluation cases.
> - Keep private data out of those cases.
>
> **Prerequisites:** [E08-02](../02-observability-for-llm-apps/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Real users find failures your test set never imagined. Feedback is the cheapest source of new evaluation cases, if you capture it, read it with care and keep personal data out. It is also the cheapest source of wrong conclusions: few people vote, and not at random.

## Intuition

Every thumbs-down is a free test case waiting to be reviewed. A regenerate click is a quieter thumbs-down; a copy is a quiet thumbs-up. Combine them into a small score per answer, send the clearly bad ones to a person, clean them, and add the good test cases to the golden set.

## Concepts

- **Explicit feedback:** thumbs up or down.
- **Implicit feedback:** copy (positive), regenerate or edit (negative). Weaker, but far more plentiful.
- **Signal scores in this lab:** thumbs_up +1, copy +0.5, thumbs_down -1, regenerate -0.5, edit -0.5.
- **Net score:** the sum over all events for one answer.
- **Candidate case:** a prompt and its bad answer for review, tagged `feedback`, one per distinct prompt.
- **Satisfaction rate:** `up / (up + down)` over explicit votes; undefined (None) with no votes.
- **Bias warning:** voters are few and unrepresentative; treat rates as hints, not truth.
- **Privacy:** check candidates for emails and key-like strings before anyone stores them as test cases.

## Walkthrough

Events for answer a1: down, regenerate. For a2: up, copy. For a3: edit.

1. a1: -1 + -0.5 = -1.5; a2: +1.5; a3: -0.5.
2. With threshold -1.0 only a1 becomes a candidate case.
3. Its prompt contains `mail me at jo@x.example`: flagged for privacy review; **you** redact it before it joins the golden set.
4. Satisfaction over explicit votes: 1 up, 1 down: 0.5. With only 2 votes that number means very little.

## Common mistakes

- Treating the vote rate as the quality rate.
- Adding raw user text to test sets without redaction.
- Ignoring implicit signals.
- Never reading the negatives.
- Using feedback to tune and to evaluate on the same cases.

<details>
<summary>Optional deep dive</summary>

Feedback often arrives late and unevenly. Sample some un-voted answers for human review too, so you see failures that nobody clicked on.

</details>

## Summary and key takeaways

- Capture explicit and implicit signals.
- Score per answer; review the clearly negative ones.
- Redact before they enter the golden set.
- Voting rates are hints, not truth.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [People + AI Guidebook: feedback and control](https://pair.withgoogle.com/guidebook/)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining)

---
Previous: [E08-02 Observability for LLM apps](../../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-04 The iteration loop](../../e08-architecture-and-feedback/04-the-iteration-loop/README.md)
