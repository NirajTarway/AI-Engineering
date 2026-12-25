# E02-03: AI as a judge

> **Learning objectives.** After this lesson you can:
> - Use a model to score open-ended answers against a rubric.
> - Detect and reduce position bias with a swap test.
> - Measure how well a judge agrees with human scores before trusting it.
>
> **Prerequisites:** [E02-02](../02-exact-and-functional-checks/README.md). · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Summaries, explanations and advice have no single correct string. Humans can judge them but not at scale, so teams use a model as the judge. A judge is cheap and fast, and it has biases of its own. If you never measure the judge, you are measuring the judge's habits, not your product.

## Intuition

A judge is an assistant marker you hired without references. Before letting it mark the exam, you give it a rubric, test it on papers you have marked yourself, and check that it does not simply prefer whatever is shown first or whatever is longest.

## Concepts

- **Rubric:** the written criteria and the score scale (for example 1 to 5 with descriptions).
- **Pointwise judging:** score one answer against the rubric.
- **Pairwise judging:** pick the better of two answers. Easier for a model, but exposed to position bias.
- **Position bias:** preferring answer A (or B) because of where it appears.
- **Swap test:** ask twice with the answers swapped; accept a winner only if both orders agree, otherwise call it a tie.
- **Agreement with humans:** the share of items where the judge's score is within a tolerance of the human score. Measure it on a labelled sample before relying on the judge.
- **Other biases:** verbosity (longer wins), self-preference (a model likes its own style).

## Walkthrough

Two answers: A is short and right, B is long and padded. A biased judge always says `A`.

1. Ask with (A, B): the judge says `A`.
2. Swap and ask with (B, A): the judge says `A` again, which is now the padded answer.
3. The two verdicts name different underlying answers, so they **disagree**: result `tie`. A judge that is fair would say `A` then `B`, and both agree on the short right answer.
4. Over 20 pairs, count how often the judge picks the first slot both times: that is its **position bias**.
5. On 10 answers you scored yourself, compare the judge's scores: 8 of 10 within 1 point is an agreement of 0.8.

## Common mistakes

- Trusting a judge never checked against humans.
- Judging a model's output with the same model and calling it independent.
- Asking only one order in pairwise comparison.
- A vague rubric ('is it good?').
- Using one judge score as precise; scores near each other are noise.

<details>
<summary>Optional deep dive</summary>

Judges can be improved with a clear rubric, reasoning before the score, several judges (a panel), and calibration against human labels. Each adds cost, so apply them where the decision matters.

</details>

## Summary and key takeaways

- Use judges for open-ended output, with a written rubric.
- Always swap positions in pairwise tests.
- Measure agreement with humans first.
- Know the biases: position, verbosity, self-preference.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications)

---
Previous: [E02-02 Exact and functional checks](../../e02-evaluation/02-exact-and-functional-checks/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-04 Golden sets and comparing models](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md)
