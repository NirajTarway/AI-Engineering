# Lab: Why evaluation is the hard part

**Goal:** Run a case set several times and report pass rate, consistent pass and flaky cases.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/7).
2. **You** open `evalrun.py`. A *case* is a dict `{"prompt": ..., "expect": ...}`; a run passes if `expect` appears (case-insensitive) in the answer text.
3. **You** implement `run_cases(model, cases, temperature=0.0, n=1)`: for each case call `model.complete(prompt, temperature=temperature)` `n` times and return a list of `{"prompt", "answers", "passes"}` dicts (`passes` is a list of booleans).
4. **You** implement `pass_rate(results)`: passing runs divided by all runs (`0.0` if there are none).
5. **You** implement `consistent_pass(results)`: the fraction of cases whose `passes` are all `True`.
6. **You** implement `flaky_cases(results)`: the sorted prompts whose passes are mixed (some True, some False).
7. **Run** `python check.py` until 7/7.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/7**. You are done when it prints **Score: 7/7** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
