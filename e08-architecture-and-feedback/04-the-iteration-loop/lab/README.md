# Lab: The iteration loop

**Goal:** Build triage, a gate with waivers, a changelog entry and a drift alarm.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `loop.py`.
3. **You** implement `triage(failures)`: a dict of tag to `{"count", "impact"}` where `impact` is the total impact.
4. **You** implement `prioritise(failures)`: the tags sorted by total impact (highest first), ties by tag name.
5. **You** implement `release_gate(metrics, thresholds, waivers=())`: returns `(ok, reasons)`; for each threshold metric (sorted by name) that fails or is missing add `name: failed` (or `name: not measured`) unless it is waived, in which case add `waived: name`; `ok` is `True` only if there is no un-waived failure. Direction `min` fails below the limit, `max` above it.
6. **You** implement `changelog_entry(version, changes, metrics)`: lines `## <version>`, then `- <change>` for each change, then `metrics: ` followed by `name=value` pairs sorted by name, separated by `, `.
7. **You** implement `drift_alert(history, window=3, drop=0.05)`: `True` if the mean of the last `window` values is lower than the mean of the `window` values before them by **more than** `drop`; `False` with fewer than `2 * window` points.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
