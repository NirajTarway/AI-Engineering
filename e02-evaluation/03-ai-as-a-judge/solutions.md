# E02-03 solutions: AI as a judge

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`judge.py`** (also in [solution/judge.py](solution/judge.py))

```python
"""Use a model as a judge, and check the judge."""
import re


def parse_score(text):
    m = re.search(r"\b([1-5])\b", text)
    if not m:
        raise ValueError(f"no score from 1 to 5 in {text!r}")
    return int(m.group(1))


def judge_score(model, question, answer, rubric):
    prompt = f"Rubric: {rubric}\nQuestion: {question}\nAnswer: {answer}\nGive a score from 1 to 5."
    return parse_score(model.complete(prompt).text)


def pairwise(model, question, a, b):
    prompt = f"Question: {question}\nAnswer A: {a}\nAnswer B: {b}\nWhich answer is better? Reply A or B."
    reply = model.complete(prompt).text
    m = re.fullmatch(r"\W*(?:answer\s+)?([AB])\W*", reply, re.I)  # "B", "B." or "Answer B", nothing longer
    if not m:
        raise ValueError(f"unclear verdict {reply!r}")
    return m.group(1).upper()


def pairwise_debiased(model, question, a, b):
    first = pairwise(model, question, a, b)
    second = pairwise(model, question, b, a)
    if first == "A" and second == "B":
        return "a"
    if first == "B" and second == "A":
        return "b"
    return "tie"


def position_bias(model, question, pairs):
    if not pairs:
        return 0.0
    same = sum(pairwise(model, question, a, b) == pairwise(model, question, b, a) for a, b in pairs)
    return same / len(pairs)


def agreement(judge_scores, human_scores, tol=0):
    if not human_scores:
        return 0.0
    return sum(abs(j - h) <= tol for j, h in zip(judge_scores, human_scores)) / len(human_scores)
```

## Exercise notes

- **Exercise 1.** Describe observable properties at each level, not adjectives alone.
- **Exercise 2.** An always-B judge picks slot B both times, so bias is 1.0 too.
- **Exercise 3.** Swapping fixes position, not length: the longer answer wins in both orders and the debiased verdict still names it.
- **Exercise 4.** Show the table with human, judge, difference.
- **Exercise 5.** A panel is a vote over `pairwise_debiased` results; ties can be broken by a human.

**Challenge.** A good design asks for a labelled sample (50 or more items from real traffic), a stated tolerance, and explicit checks for position and length bias.

## Quiz answers

1. Preferring an answer because of its slot, not its quality.
2. Ask in both orders and accept only a consistent winner.
3. Measure its agreement with human scores.
4. No.
5. So the scale means the same thing every time.
