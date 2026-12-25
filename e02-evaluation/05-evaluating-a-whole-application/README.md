# E02-05: Evaluating a whole application

> **Learning objectives.** After this lesson you can:
> - Score results by slice, not only overall.
> - Write a regression gate that blocks a release when quality drops.
> - Flag slices with too few cases to trust.
>
> **Prerequisites:** [E02-04](../04-golden-sets-and-comparing-models/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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
2. The gate fails with the reason `slice refunds dropped 0.15 (limit 0.05)`.
3. The slice `legal` has only 3 cases: it is flagged as thin, so you do not conclude much from it either way.
4. **You** read the reasons, decide whether to fix or to waive in writing.

The overall score alone would have let this release through.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) · [Agentic Engineering: M06-05 CI gates](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/05-ci-gates)

---
Previous: [E02-04 Golden sets and comparing models](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E03-01 Prompts as versioned artifacts](../../e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md)
