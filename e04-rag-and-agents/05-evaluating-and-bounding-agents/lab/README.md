# Lab: Evaluating and bounding agents

**Goal:** Score agent trajectories and summarise runs.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `agent_eval.py`. A trajectory is `{"status", "answer", "trace"}` as returned by the agent loop; each trace step is `{"tool", "arg", "observation"}`.
3. **You** implement `success(traj, expected)`: status is `done` and `expected` is in the answer (case-insensitive).
4. **You** implement `tool_error_rate(traj)`: the share of trace steps whose observation starts with `error` (`0.0` for an empty trace).
5. **You** implement `has_loop(traj, repeat=3)`: `True` if the same `(tool, arg)` occurs `repeat` or more times **in a row**.
6. **You** implement `over_budget(traj, max_steps)`: `True` if the trace has more than `max_steps` steps.
7. **You** implement `summarize(trajs, expected)`: a dict with `success_rate`, `mean_steps`, `loop_rate` and `mean_tool_error_rate` over all trajectories (all `0.0` when empty).
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
