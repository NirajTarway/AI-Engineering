# Lab: AI as a judge

**Goal:** Build judge helpers and catch a position-biased judge.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `judge.py`.
3. **You** implement `parse_score(text)`: return the first integer from 1 to 5 found in `text` (so `Score: 4/5` gives 4); raise `ValueError` if there is none.
4. **You** implement `judge_score(model, question, answer, rubric)`: build a prompt containing the rubric, the question and the answer; call `model.complete`; return `parse_score` of the reply.
5. **You** implement `pairwise(model, question, a, b)`: the prompt must contain the exact lines `Answer A: <a>` and `Answer B: <b>`; accept a reply that is only the letter, with or without the word "Answer" and punctuation (`B`, `b.`, `Answer B`), and return `"A"` or `"B"`; raise `ValueError` for anything else, such as `Answer B is better`.
6. **You** implement `pairwise_debiased(model, question, a, b)`: ask in both orders; return `"a"` if the first answer won both times, `"b"` if the second won both times, otherwise `"tie"`.
7. **You** implement `position_bias(model, question, pairs)`: over `pairs` of `(a, b)`, the fraction where the model chose the **same slot** (A both times, or B both times) in both orders; return `0.0` for no pairs.
8. **You** implement `agreement(judge_scores, human_scores, tol=0)`: the fraction of positions where the scores differ by at most `tol`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
