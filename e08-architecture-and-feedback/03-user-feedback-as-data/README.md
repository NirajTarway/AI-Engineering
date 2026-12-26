# E08-03: User feedback as data

> **Learning objectives.** After this lesson you can:
> - Turn explicit and implicit feedback into a score per answer.
> - Convert negative feedback into candidate evaluation cases.
> - Keep private data out of those cases.
>
> **Prerequisites:** [E08-02](../02-observability-for-llm-apps/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Who clicks on thumbs down?](images/picture.png)

Unhappy users vote five times as often as happy ones. A product that satisfies 80% of its users then shows 44% thumbs up.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/03-user-feedback-as-data/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Really satisfied | Unhappy users vote 5 times as often | Twice as often | Equally often |
| --- | --- | --- | --- |
| 50% | 17% | 33% | 50% |
| 70% | 32% | 54% | 70% |
| 80% | 44% | 67% | 80% |
| 90% | 64% | 82% | 90% |
| 95% | 79% | 90% | 95% |

- The level of the vote share means little; you can only compare it with itself, under the same voting habits.
- A new, more visible button changes the habits and so the number, without any change of the product.
- Use votes to find cases to read, and a sampled review to measure quality.

**Where this picture is wrong:** Two groups with fixed habits. Real habits differ by country, by device and by mood.
<!-- end results -->

## In practice: the copy button that lied

```mermaid
flowchart LR
  U["User reactions"] --> E["Explicit: thumbs"]
  U --> I["Implicit: copy, edit, retry, leave"]
  E & I --> S["Score per answer"]
  S --> R["Review the worst AND a random sample"]
  R --> P["Remove personal data"]
  P --> G["Golden set, tuning half"]
  P --> H["Golden set, held-out half"]
```

**A failure worth knowing (illustrative).** "Copy" counts as praise, and the copy rate doubles after a release. The new answers contained broken code, and users were copying it into a search engine to find out what was wrong. **An implicit signal is a guess about intent.** Test the guess: take 30 copied answers and 30 that were not copied, read them, and see whether copied ones really are better.

**Edits are the best gift.** When a user corrects a draft before sending it, you receive the wrong answer and the right one together. The *size* of the edit is a useful score. With permission, such pairs become test cases and later training examples.

**Silence is not approval.** If 1% of users vote, 99% said nothing, and people who are annoyed or delighted vote more. That is why the random sample in the diagram matters: it is the only part that can estimate overall quality.

**Do not train on applause.** Users like answers that are confident, long and agreeable. A product tuned only for thumbs-up can learn to flatter. Keep correctness checks that no user can vote on.

**Ask better questions.** A thumbs-down with three quick reasons (wrong, incomplete, not what I asked) is worth far more than one without. Ask right after the answer, make it one tap, and show users that something changed because of it.

**Before you ship, ask:** Have we checked what each signal really means? Do we read random answers as well as complaints? Did users agree to this use of their text?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/03-user-feedback-as-data/lab.ipynb)

**Say it aloud:** [interview questions for E08](../../study/interview/e08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [People + AI Guidebook: feedback and control](https://pair.withgoogle.com/guidebook/)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) ([being written; read this until then](../../WHILE_YOU_WAIT.md#monitoring-and-drift))

---
Previous: [E08-02 Observability for LLM apps](../02-observability-for-llm-apps/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-04 The iteration loop](../04-the-iteration-loop/README.md)
