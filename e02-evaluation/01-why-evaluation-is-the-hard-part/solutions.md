# E02-01 solutions: Why evaluation is the hard part

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 7/7). Compare with your own: yours may differ and still pass.

**`evalrun.py`** (also in [solution/evalrun.py](solution/evalrun.py))

```python
"""Run cases several times; report pass rate, consistent pass and flaky cases."""


def run_cases(model, cases, temperature=0.0, n=1):
    results = []
    for case in cases:
        answers = [model.complete(case["prompt"], temperature=temperature).text for _ in range(n)]
        passes = [case["expect"].lower() in a.lower() for a in answers]
        results.append({"prompt": case["prompt"], "answers": answers, "passes": passes})
    return results


def pass_rate(results):
    runs = [p for r in results for p in r["passes"]]
    return sum(runs) / len(runs) if runs else 0.0


def consistent_pass(results):
    if not results:
        return 0.0
    return sum(all(r["passes"]) for r in results) / len(results)


def flaky_cases(results):
    return sorted(r["prompt"] for r in results if any(r["passes"]) and not all(r["passes"]))
```

## Exercise notes

- **Exercise 1.** With a script that flips between pass and fail, n=1 shows 0 or 1 while n=10 settles near the true rate.
- **Exercise 2.** Include cases that have an unambiguous expected word.
- **Exercise 3.** Compute passes/len(passes) per case and take the minimum.
- **Exercise 4.** A case counted by consistent_pass passes every run, so its runs also count in pass_rate; the converse is not true.
- **Exercise 5.** If a failure has probability q per run, P(at least one failure in n runs) = 1 - (1-q)^n. For q = 0.2 you need n >= 14 for 95%.

**Challenge.** A good answer asks for repeated runs per case, a fixed marking rule, and cases chosen from real user inputs.

## Quiz answers

1. Output can vary between runs.
2. One that passes on some runs and fails on others.
3. Consistent pass.
4. Otherwise you are scoring on what you optimised for.
5. Many different answers can be correct.
