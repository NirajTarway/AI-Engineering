# E09-04 solutions: SLOs, alerts and error budgets

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`slo.py`** (also in [solution/slo.py](solution/slo.py))

```python
"""SLO arithmetic and alert rules for an AI product."""


def is_good(request, max_ms=3000):
    return (request["status"] == "ok" and request["ms"] <= max_ms
            and bool(request["abstained"] or request["citations_ok"]))


def sli(requests, max_ms=3000):
    if not requests:
        return None
    return sum(is_good(r, max_ms) for r in requests) / len(requests)


def _allowed(slo):
    if not 0 < slo < 1:
        raise ValueError("an SLO lies between 0 and 1; 1 would leave no budget at all")
    return 1 - slo


def budget_left(slo, bad, total):
    allowed = _allowed(slo) * total
    return round(1 - bad / allowed, 6) if total else 1.0


def burn_rate(slo, bad, total):
    allowed = _allowed(slo)
    return round(bad / total / allowed, 6) if total else 0.0


def alert(burn):
    b = lambda window: burn.get(window, 0)
    if (b("1h") >= 14.4 and b("5m") >= 14.4) or (b("6h") >= 6 and b("30m") >= 6):
        return "page"
    if b("3d") >= 1 and b("6h") >= 1:
        return "ticket"
    return None


def days_left(left, burn, period=30):
    if left <= 0:
        return 0.0
    return round(left * period / burn, 6) if burn > 0 else None


def release_policy(left):
    if left <= 0:
        return "freeze"
    return "careful" if left < 0.25 else "normal"


def abstention_alarm(requests, usual, factor=3.0, min_n=50):
    n = len(requests)
    return n >= min_n and sum(bool(r["abstained"]) for r in requests) >= factor * usual * n
```

## Exercise notes

- **Exercise 1.** For example: "answered within 3 seconds with at least one valid citation, or an honest refusal". A fluent answer with an invented citation is quick, has status 200 and is not good.
- **Exercise 2.** 5,000, 500 and 50 bad requests. With 50 a month, a single bad release of a few minutes can use everything up, so 0.999 needs automatic rollback and a fallback model.
- **Exercise 3.** One hour is 1/720 of 30 days, so 5% in an hour is `0.05 x 720 = 36` times the normal speed. That is a very insensitive alarm: at a burn rate of 20 (20% bad with an SLO of 0.99) it stays silent.
- **Exercise 4.** Daily numbers can show the budget and the slow windows only. For the page rule you need numbers per 5 minutes. Seeing that is the point of the exercise.
- **Exercise 5.** A useful runbook starts with the most common cause (the last release) and the safest action (roll back, E09-02). If your test person had to ask you something, write the answer into the runbook.

**Challenge.** A good policy hurts a little: if nothing is really postponed when the budget is empty, it is decoration.

## Quiz answers

1. The amount of failure that the SLO allows in the period.
2. You spend it twice as fast as allowed: a full budget lasts 15 days.
3. The long one shows that it matters, the short one that it is still going on.
4. A page needs a person now; a ticket can wait for working hours.
5. Each refusal is acceptable alone; many together mean that something is broken.
