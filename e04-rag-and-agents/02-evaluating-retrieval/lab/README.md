# Lab: Evaluating retrieval

**Goal:** Compute retrieval metrics and list a retriever's failures.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `retrieval_eval.py`. A retriever is a function `retrieve(query, k)` returning a ranked list of ids.
3. **You** implement `recall_at_k(ranked, relevant, k)` (`0.0` if `relevant` is empty).
4. **You** implement `precision_at_k(ranked, relevant, k)` (`0.0` if `k` is 0 or the ranking is empty; divide by the number of items actually in the top k).
5. **You** implement `reciprocal_rank(ranked, relevant)`.
6. **You** implement `evaluate_retriever(retrieve, cases, k)`: `cases` are `{"query", "relevant"}`; return a dict with the means `recall`, `precision` and `mrr`.
7. **You** implement `failures(retrieve, cases, k)`: the sorted queries whose recall@k is 0.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
