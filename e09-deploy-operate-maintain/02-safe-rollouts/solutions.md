# E09-02 solutions: Safe rollouts: shadow, canary, rollback

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`rollout.py`** (also in [solution/rollout.py](solution/rollout.py))

```python
"""Staged rollout: assignment, shadow, verdict, rollback."""
import hashlib


def bucket(user_id, salt):
    return int(hashlib.sha256(f"{salt}:{user_id}".encode()).hexdigest(), 16) % 100


def assign(user_id, percent, salt):
    return "new" if bucket(user_id, salt) < percent else "old"


def shadow(old, new, prompt, log):
    answer = old(prompt)
    try:
        other = new(prompt)
        same = other == answer
    except Exception as e:  # whatever breaks in the shadow stays in the shadow
        other, same = f"error: {type(e).__name__}", False
    log.append({"prompt": prompt, "old": answer, "new": other, "same": same})
    return answer


def canary_verdict(old, new, min_n=200, max_extra=0.02):
    if old["n"] == 0:
        return "wait"
    limit = old["bad"] / old["n"] + max_extra
    # with few requests, compare with what a FULL sample may have: beyond that, waiting cannot help
    if new["bad"] > round(limit * max(new["n"], min_n), 6):
        return "rollback"
    return "wait" if new["n"] < min_n else "go"


def next_stage(stages, current, verdict):
    if verdict == "rollback":
        return 0
    if verdict == "wait":
        return current
    return min((s for s in stages if s > current), default=current)


def rollback_target(history, current):
    ids = [r["id"] for r in history]
    earlier = history[:ids.index(current)] if current in ids else history
    return next((r["id"] for r in reversed(earlier) if r["good"]), None)
```

## Exercise notes

- **Exercise 1.** At 100% everyone is `new`. Everyone who is `new` at 5% is still `new` at 25%, because the bucket does not change and the limit only rises.
- **Exercise 2.** With salts `r1` and `r2`, the groups have 131 and 106 users, and only 8 are in both. That is the point: a different few go first each time.
- **Exercise 3.** Judge each canary at 200 requests: at 8% you should see `rollback` in about 82% of runs, at 4% in about 6%. If you also ask the rule after every request, the numbers stay the same, because the early stop fires only when the final verdict is already decided.
- **Exercise 4.** Return `rollback` if either rule says so, and log **which** one did. Require `min_n` for the latency rule too, since a p95 from 20 requests is nearly the maximum (E07-01).
- **Exercise 5.** 1: deploy code that reads both formats but still uses the old index. 2: build the new index next to the old one. 3: canary with the new index; going back means pointing at the old one. 4: everyone on the new index, old one kept. 5: after an agreed quiet time, remove the old index and later the old reading code. Only after step 5 is the way back gone.

**Challenge.** A good plan admits that slow or rare harms (a wrong answer nobody reports, one customer group in fifty) pass the canary, and names what will catch them: slices, sampled reviews (E08-03) or a later audit.

## Quiz answers

1. Only the old version's answer.
2. So that one user has one consistent experience and the groups can be compared.
3. With fewer, luck decides the verdict.
4. The whole release: code, prompt, model, index and configuration.
5. A sent email, a paid refund, data already written in a new format.
