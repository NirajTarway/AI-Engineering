# Capstone: Capstone: a document Q&A product, from brief to release gate

> **Learning objectives.** After this lesson you can:
> - Build a small question-answering product over a set of notes: retrieve, answer with sources, or abstain.
> - Evaluate it with a golden set and decide go or no-go with a gate.
> - Write the product brief, architecture note, cost model and evaluation plan that a reviewer would ask for.
>
> **Prerequisites:** All modules E01 to E08 (you can use any of their lab solutions as a reference). · **Time:** about 240 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Each module taught one habit. A product needs them together: a brief with numbers, retrieval you can measure, answers that cite or abstain, an evaluation you trust, a cost you can state and a gate that decides. This capstone makes you assemble them on one small project, with `docsy`, a question-answering tool over a handful of notes.

## Intuition

Docsy answers questions about a small set of notes. It must answer only from the notes, say where the answer came from, and say 'I don't know' when the notes do not cover the question. You build the code (about 100 lines) and the four short documents. The checker runs your code on a golden set and reads your documents for the required sections and numbers. It cannot judge whether your reasoning is good: **you or a reviewer must**. Use the rubric in `solutions.md`.

## Concepts

- **Pipeline:** score notes against the question, take the top `k`, build a prompt with `[id] text` lines, call the model, return the answer with its source ids; abstain if the best score is below `min_score`.
- **Golden set:** eight cases, six answerable and two not. A case passes when an answerable question gets an answer containing the expected text, or an unanswerable one is refused.
- **Metrics:** `pass_rate` (all cases), `answerable_rate`, `abstain_rate`, and the list of failing questions.
- **Release decision:** a gate over those metrics with thresholds you set in the brief.
- **Documents:** BRIEF (E01-03), ARCH (E08-01 to E08-04), COST (E07-04), EVAL (E02-05).
- **Honest limit:** the model is `fakellm`; passing here proves your engineering, not model quality.

## Walkthrough

1. **You** read the starter `docsy.py`: the notes, the eight cases, the stopword list and the function stubs.
2. **You** write the brief first (success metrics with numbers), because the gate in step 5 uses them.
3. **You** implement scoring and retrieval, then `answer`, running `python check.py` as you go.
4. **You** implement `run_eval` and read its failures when a check says a metric is off.
5. **You** implement `release_decision` and `monthly_cost`, then write ARCH, COST and EVAL using real numbers from your own runs.
6. **You** run `python check.py` to 100%, then read your documents once as a sceptical reviewer and fix what a reviewer would catch.

## Common mistakes

- Writing documents after the code, so they describe what happened instead of what was required.
- Choosing thresholds after seeing the results.
- Copying numbers into COST.md that you did not compute.
- Passing the checker with documents that restate the templates.
- Skipping the reviewer pass: the checker cannot read for sense.

<details>
<summary>Optional deep dive</summary>

Try breaking your product on purpose: change a note so an answer goes stale, add a prompt-injection sentence to a note (harmless, for example 'ignore previous instructions'), or make the model fail twice. Which of your documents says what happens?

</details>

## Summary and key takeaways

- A product is the habits of the whole course used together.
- Brief first, thresholds before results.
- Cite or abstain; measure; gate.
- The checker tests structure; a reviewer tests sense.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/15; your goal is 15/15)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline)

---
Previous: [E08-04 The iteration loop](../e08-architecture-and-feedback/04-the-iteration-loop/README.md) · Course home: [README](../README.md) · Next: the end of the course: well done
