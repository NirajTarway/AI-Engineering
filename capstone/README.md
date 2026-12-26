# Capstone: a document Q&A product, from brief to release gate

> **Learning objectives.** After this lesson you can:
> - Build a small question-answering product over a set of notes: retrieve, answer with sources, or abstain.
> - Evaluate it with a golden set and decide go or no-go with a gate.
> - Write the product brief, architecture note, cost model, evaluation plan and operations plan that a reviewer would ask for.
>
> **Prerequisites:** All modules E01 to E09 (you can use any of their lab solutions as a reference) · **Time:** about 240 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Each module taught one habit. A product needs them together: a brief with numbers, retrieval you can measure, answers that cite or abstain, an evaluation you trust, a cost you can state and a gate that decides. This capstone makes you assemble them on one small project, with `docsy`, a question-answering tool over a handful of notes.

## Intuition

Docsy answers questions about a small set of notes. It must answer only from the notes, say where the answer came from, and say 'I don't know' when the notes do not cover the question. You build the code (about 100 lines) and the five short documents. The checker runs your code on a golden set and reads your documents for the required sections and numbers. It cannot judge whether your reasoning is good: **you or a reviewer must**. Use the rubric in `solutions.md`.

## Concepts

- **Pipeline:** score notes against the question, take the top `k`, build a prompt with `[id] text` lines, call the model, return the answer with its source ids; abstain if the best score is below `min_score`.
- **Golden set:** eight cases, six answerable and two not. A case passes when an answerable question gets an answer containing the expected text, or an unanswerable one is refused.
- **Metrics:** `pass_rate` (all cases), `answerable_rate`, `abstain_rate`, and the list of failing questions.
- **Release decision:** a gate over those metrics with thresholds you set in the brief.
- **Documents:** BRIEF (E01-03), ARCH (E08-01 to E08-04), COST (E07-04), EVAL (E02-05), OPS (E09).
- **Honest limit:** the model is `fakellm`; passing here proves your engineering, not model quality.

## Walkthrough

1. **You** read the starter `docsy.py`: the notes, the eight cases, the stopword list and the function stubs.
2. **You** write the brief first (success metrics with numbers), because the gate in step 5 uses them.
3. **You** implement scoring and retrieval, then `answer`, running `python check.py` as you go.
4. **You** implement `run_eval` and read its failures when a check says a metric is off.
5. **You** implement `release_decision` and `monthly_cost`, then write ARCH, COST, EVAL and OPS using real numbers from your own runs.
6. **You** run `python check.py` to 100%, then read your documents once as a sceptical reviewer and fix what a reviewer would catch.

## In practice: the capstone that passed and did not work

```mermaid
flowchart LR
  B["BRIEF.md: thresholds first"] --> C["docsy.py"]
  C --> E["run_eval on the golden set"]
  E --> G{"release_decision"}
  G -->|no-go| C
  G -->|go| D["ARCH, COST, EVAL, OPS with real numbers"]
  D --> R["Reviewer with the rubric"]
  R -->|questions| B
  R -->|sign-off| S["Release"]
```

**A failure worth knowing (try it yourself).** The reference Docsy passes all eight golden cases. Ask it "Can I send this back for my money?" and it answers "I don't know based on the notes", because retrieval matches words and that question shares none with the refund policy. The golden set was written by someone who had read the notes. Add five questions in the words of a customer who has not, and watch `answerable_rate` fall. That gap, not the 16/16, is the honest state of the product.

**What a strong submission shows.** Thresholds dated before the results. At least one *no-go*, with what you changed because of it. Costs from your own token counts, including the abstentions that cost nothing. One known weakness, stated plainly, with how you would find out when it starts to matter.

**Take it further with a real model.** The [live labs](../live/README.md) run your Docsy against a model on your own computer or an API. Expect new failures: answers without ids, extra advice that is not in the notes, and polite answers to questions that should be refused.

**Before you ship, ask:** Which user question would embarrass this product today? Would a stranger reach the same go or no-go from these documents? What will you look at in the first week?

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

- Lab: [lab/README.md](lab/README.md) (starter scores 0/16; your goal is 16/16)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) ([being written; read this until then](../WHILE_YOU_WAIT.md#rag))

---
Previous: [E09-07 Safety, privacy and records in operation](../e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) · Course home: [README](../README.md) · Next: the end of the course: well done
