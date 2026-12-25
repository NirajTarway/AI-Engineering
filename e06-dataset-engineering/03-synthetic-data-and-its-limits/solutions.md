# E06-03 solutions: Synthetic data and its limits

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`synth.py`** (also in [solution/synth.py](solution/synth.py))

```python
"""Template-based synthetic data, with diversity and contamination checks."""
import itertools
import re


def _norm(text):
    return " ".join(re.sub(r"[^\w\s]", "", text.lower()).split())


def fill_template(template, values):
    return re.sub(r"\{(\w+)\}", lambda m: str(values[m.group(1)]), template)


def generate(templates, slots, limit=None):
    out = set()
    for t in templates:
        names = list(dict.fromkeys(re.findall(r"\{(\w+)\}", t)))
        for combo in itertools.product(*(slots[n] for n in names)):
            out.add(fill_template(t, dict(zip(names, combo))))
    result = sorted(out)
    return result[:limit] if limit is not None else result


def distinct_ratio(texts):
    if not texts:
        return 0.0
    return len({_norm(t) for t in texts}) / len(texts)


def contaminated(synthetic, real_eval):
    real = {_norm(t) for t in real_eval}
    return sorted(t for t in synthetic if _norm(t) in real)


def check_synthetic(synthetic, real_eval, min_distinct=0.9):
    reasons = []
    if distinct_ratio(synthetic) < min_distinct:
        reasons.append("low diversity")
    if contaminated(synthetic, real_eval):
        reasons.append("contaminated")
    return {"ok": not reasons, "reasons": reasons}
```

## Exercise notes

- **Exercise 1.** Keep templates realistic: copy phrases from real logs.
- **Exercise 2.** With the walkthrough's two templates and three items, adding `where is my {item}` next to `Where is my {item}?` gives 9 texts of which 6 are distinct: the ratio falls from 1.0 to 0.67. An *exact* copy of a template changes nothing, because `generate` removes exact repeats.
- **Exercise 3.** Repeat common values proportionally, then dedupe rows only if you want one of each.
- **Exercise 4.** Call `drop_near_duplicates` and compare the counts.
- **Exercise 5.** Sample by slot value and template, read 50 to 100 rows, estimate the error rate and decide whether to regenerate.

**Challenge.** A good plan keeps the evaluation set real and untouched by the generator, and names how errors in the generator would be caught.

## Quiz answers

1. Synthetic data equal to evaluation data, which ruins the test.
2. Many rows are copies.
3. Synthetic data reflects the generator's assumptions.
4. Flatten it.
5. A person, on a sample at least.
