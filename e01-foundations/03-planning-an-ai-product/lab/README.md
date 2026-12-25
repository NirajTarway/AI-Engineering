# Lab: Planning an AI product

**Goal:** Write a measurable brief and the function that turns results into a go/no-go decision.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. You also write one Markdown file.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** copy `BRIEF.template.md` to `BRIEF.md` and fill every section for a product of your choice. Keep each section to a few lines; the success metrics must contain numbers.
3. **You** open `plan.py` and implement `failing_metrics(results, thresholds)`. Each threshold is `(direction, limit)` with direction `'min'` (result must be at least the limit) or `'max'` (at most). Return the sorted names of metrics that fail; a metric missing from `results` fails.
4. **You** implement `go_no_go(results, thresholds)` returning `'go'` or `'no-go'`.
5. **You** implement `explain(results, thresholds)` returning one line per failing metric, like `cites: 0.9 < 0.95 (min)`; return `['all thresholds met']` if none fail.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
