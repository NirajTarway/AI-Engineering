# E05-01 solutions: Prompt, RAG or finetune?

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`decide.py`** (also in [solution/decide.py](solution/decide.py))

```python
"""Prompt, RAG or finetune: ordered rules (a teaching heuristic)."""
MIN_EXAMPLES = 500
NEXT = {
    "prompt": "Improve instructions and examples; re-run the golden set.",
    "rag": "Build retrieval, then evaluate it (E04-02).",
    "finetune": "Prepare and validate training data (E05-03), then compare with the baseline (E05-04).",
}


def recommend(s):
    if s["baseline"] is not None and s["baseline"] >= s["target"]:
        return "prompt", "baseline already meets the target"
    if s["knowledge_changes"]:
        return "rag", "knowledge changes or is private: retrieve it, do not train it in"
    if s["examples"] < MIN_EXAMPLES:
        return "prompt", f"only {s['examples']} examples: too few to finetune"
    if s["needs_format_or_style"] or s["cost_pressure"]:
        return "finetune", "behaviour, format or cost need changing and data is enough"
    return "prompt", "no reason prompting cannot meet the need"


def finetune_prerequisites(s):
    missing = []
    if s["baseline"] is None:
        missing.append("baseline measured")
    if s["examples"] < MIN_EXAMPLES:
        missing.append("enough examples")
    if not (s["needs_format_or_style"] or s["cost_pressure"]):
        missing.append("a reason prompting cannot meet")
    return missing


def next_step(choice):
    return NEXT[choice]
```

## Exercise notes

- **Exercise 1.** Include one RAG, one prompt and one finetune case.
- **Exercise 2.** Lowering `MIN_EXAMPLES` to 100 flips a case with 200 examples from prompt to finetune.
- **Exercise 3.** Append a warning string when the field is true.
- **Exercise 4.** For example a finetuned model that always returns the strict format plus retrieval for current facts.
- **Exercise 5.** Track the pass rate on the golden set, cost per request, and drift in input data; retrain when the metric slips or the base model changes.

**Challenge.** Good answers name which rule they distrust (often the example threshold) and what data would settle it.

## Quiz answers

1. The knowledge available at call time.
2. The model's behaviour.
3. When the baseline already meets the target.
4. Facts go stale and retraining is slow and costly.
5. A measured baseline and enough clean examples.
