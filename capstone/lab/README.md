# Lab: Capstone: a document Q&A product, from brief to release gate

**Goal:** Build Docsy and its five documents to a passing scorecard, then review your own work.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. You write one Python module and four Markdown files.

## Steps

1. **Run** `python check.py` (Score: 0/16).
2. **You** copy `BRIEF.template.md` to `BRIEF.md` and fill it **first**: the use case, success metrics with numbers (for example `pass_rate` at least 0.85 and `abstain_rate` at least 0.9), the failure budget, the fallback and build/buy.
3. **You** open `docsy.py` and implement `score(question, note)`: the share of the question's distinct content words (after `tokens`, without `STOP` words) that appear among the note's words.
4. **You** implement `retrieve(question, notes, k=2)`: the top `k` `(id, score)` pairs by score descending, ties by id.
5. **You** implement `answer(question, notes, model, k=2, min_score=0.5)`: if the best score is below `min_score` return `{"answer": "I don't know based on the notes.", "ids": [], "abstained": True}` **without calling the model**; otherwise build a prompt with one `[id] text` line per retrieved note whose score is at least `min_score`, then the question; call the model; return `{"answer": text, "ids": those ids, "abstained": False}`.
6. **You** implement `run_eval(model, notes, cases)`: for each case, answerable cases pass if not abstained and `expect` (case-insensitive) is in the answer, unanswerable cases pass if abstained; return a dict with `pass_rate` (all cases), `answerable_rate`, `abstain_rate` (each over its own subset, `0.0` if empty) and `failures` (the sorted failing questions).
7. **You** implement `release_decision(metrics, thresholds)` returning `("go" or "no-go", reasons)` with `(direction, limit)` thresholds as in E01-03, and `monthly_cost(requests, in_tok, out_tok, price_in, price_out)` (prices per million tokens, supplied by you).
8. **You** copy and fill `ARCH.template.md`, `COST.template.md` and `EVAL.template.md` as `ARCH.md`, `COST.md` and `EVAL.md`, using numbers from your own runs (`python -c "import docsy; print(docsy.run_eval(docsy.demo_model(), docsy.NOTES, docsy.CASES))"`).
9. **You** copy and fill `OPS.template.md` as `OPS.md`: the release parts and health checks (E09-01), the rollout stages and the way back (E09-02), the alerts and who is woken (E09-04), and the maintenance calendar (E09-06).
10. **Run** `python check.py` until 16/16.
11. **You** review your own work with the rubric in `solutions.md`: would a reviewer sign off on your brief, thresholds and cost assumptions? Fix what they would not.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/16**. You are done when it prints **Score: 16/16** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
