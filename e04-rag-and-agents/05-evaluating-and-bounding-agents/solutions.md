# E04-05 solutions: Evaluating and bounding agents

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`agent_eval.py`** (also in [solution/agent_eval.py](solution/agent_eval.py))

```python
"""Evaluate agent runs."""


def success(traj, expected):
    return traj["status"] == "done" and traj["answer"] is not None and expected.lower() in traj["answer"].lower()


def tool_error_rate(traj):
    steps = traj["trace"]
    if not steps:
        return 0.0
    return sum(s["observation"].startswith("error") for s in steps) / len(steps)


def has_loop(traj, repeat=3):
    run, prev = 0, None
    for s in traj["trace"]:
        key = (s["tool"], s["arg"])
        run = run + 1 if key == prev else 1
        prev = key
        if run >= repeat:
            return True
    return False


def over_budget(traj, max_steps):
    return len(traj["trace"]) > max_steps


def summarize(trajs, expected):
    n = len(trajs)
    if n == 0:
        return {"success_rate": 0.0, "mean_steps": 0.0, "loop_rate": 0.0, "mean_tool_error_rate": 0.0}
    return {
        "success_rate": sum(success(t, expected) for t in trajs) / n,
        "mean_steps": sum(len(t["trace"]) for t in trajs) / n,
        "loop_rate": sum(has_loop(t) for t in trajs) / n,
        "mean_tool_error_rate": sum(tool_error_rate(t) for t in trajs) / n,
    }
```

## Exercise notes

- **Exercise 1.** Mean steps is the average trace length.
- **Exercise 2.** A run can succeed with 6 steps against a budget of 5.
- **Exercise 3.** Compare the set of tools in the trace with the allowed set.
- **Exercise 4.** For example `success_rate >= 0.9 and loop_rate == 0`.
- **Exercise 5.** Check windows of the trace for repeating pairs, comparing only what the agent *did*: with `steps = [(s["tool"], s["arg"]) for s in trace]`, test `steps[i:i+2] == steps[i+2:i+4]`. Comparing whole trace entries would miss a cycle whose observations differ. If you also require `steps[i] != steps[i+1]`, plain repeats are not reported twice.

**Challenge.** Good plans check outcomes in the world (a file exists, a record changed) rather than the agent's own claim.

## Quiz answers

1. One run's record of status, answer and steps.
2. The same tool and argument several times in a row.
3. Cost and time grow with steps.
4. It may be wrong or overconfident.
5. Run-level summaries over many runs.
