# Lab: AIOps: AI that helps run systems

**Goal:** Build the small AIOps pipeline: detect, group, guess the cause, check the summary, and decide what may run.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model used across the course; **do not edit it**.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `aiops.py`. Alerts are `{"id", "service", "at"}` with `at` in seconds. `deps` maps a service to the services it needs.
3. **You** implement `anomalies(values, window=12, k=5.0, floor=1.0)`: for each index from `window` on, take the `window` values before it, their median, and the median of the absolute distances from it (MAD). The value is an anomaly if its distance from the median is more than `k * max(1.4826 * MAD, floor)`. Return the indexes. (1.4826 makes the MAD comparable to a standard deviation; `floor` avoids alarms on a perfectly flat line.)
4. **You** implement `connected(a, b, deps)`: `True` if the services are equal or one needs the other **directly**.
5. **You** implement `group_alerts(alerts, deps, gap=300)`: go through the alerts by time. An alert joins a group if some alert in it is at most `gap` seconds older and connected. If it fits several groups, merge them. Return lists of ids; groups ordered by their first alert, ids by time.
6. **You** implement `likely_causes(services, deps)`: the sorted services of the group that need no other service of the group, directly or through others.
7. **You** implement `grounded(summary, ids)`: `True` if the summary cites at least one `[id]` and every cited id is in `ids`.
8. **You** implement `decide(proposal, runbook)`: `proposal` is `{"action", "count", "approved_by"}` (the last one optional), `runbook` maps an action to `{"mode": "auto" or "approve", "max": n}`. Return `"deny"` for an unknown action or a count that is not a whole number of at least 1; `"run"` if a person approved it; `"run"` for `auto` with a count up to `max`; else `"ask"`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Honest limits

The numbers and records here are small and made up, so that you can check every step by hand. The rules are the same ones you would run on real traffic; the thresholds are examples, not recommendations for your product.
