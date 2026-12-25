# E03-02 solutions: Prompt patterns that matter

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`patterns.py`** (also in [solution/patterns.py](solution/patterns.py))

```python
"""Prompt patterns as small functions."""
from collections import Counter


def few_shot_prompt(instruction, examples, query):
    blocks = [f"Input: {x}\nOutput: {y}" for x, y in examples]
    blocks.append(f"Input: {query}\nOutput:")
    return instruction + "\n\n" + "\n\n".join(blocks)


def system_user(system, user):
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def run_chain(model, steps, text):
    replies = []
    for step in steps:
        text = model.complete(step.replace("{input}", text)).text
        replies.append(text)
    return replies


def self_consistency(model, prompt, n, temperature=0.7):
    answers = [model.complete(prompt, temperature=temperature).text.strip().lower() for _ in range(n)]
    counts = Counter(answers)
    best = max(counts.values())
    return next(a for a in answers if counts[a] == best)
```

## Exercise notes

- **Exercise 1.** Keep each example short and different from the others.
- **Exercise 2.** An edge-case example usually fixes the failures that look like it, and can hurt the others: measure.
- **Exercise 3.** It depends on how often one sample is right. If wrong answers all agree with each other (the hardest case), the majority of 1, 5 and 15 samples is right about 60%, 68% and 79% of the time when one sample is right 60% of the time, and 80%, 94% and 99.6% when it is right 80% of the time. The gain **per extra call** shrinks. Voting helps only when the right answer is the most common one; below that it makes the model wrong more consistently. Twenty repeats are few, so your numbers will wander.
- **Exercise 4.** A chain is useful when each step has its own correct answer you can check.
- **Exercise 5.** Cost multiplier = 1 + 5 + 1 = 7 calls versus 3 for the plain chain, about 2.3 times; worth it only if that step is the weak link.

**Challenge.** A good report shows both pass rates on identical cases, the extra calls per request and a verdict that accounts for them.

## Quiz answers

1. To cover the hard cases and show the format.
2. More calls for easier testing and debugging.
3. n times the calls.
4. 'Lisbon' and 'lisbon ' are the same answer.
5. Open-ended answers with no single short result.
