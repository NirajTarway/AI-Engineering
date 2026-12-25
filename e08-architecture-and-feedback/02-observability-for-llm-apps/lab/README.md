# Lab: Observability for LLM apps

**Goal:** Build spans, traces, redaction and trace summaries.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `trace.py`.
3. **You** implement `make_span(name, start, end, **attrs)`: a dict with `name`, `start`, `end` and `attrs`.
4. **You** implement `redact(attrs)`: a new dict where values under keys containing `key`, `secret`, `token` or `password` (any case) become `[REDACTED]`, except the counts `tokens`, `input_tokens` and `output_tokens`, and in string values any `sk-[A-Za-z0-9-]{8,}` becomes `[REDACTED]` and any email-like `\S+@\S+` becomes `[email]`.
5. **You** implement the `Trace` class: `add(span)`, `total_ms()` (max end minus min start, `0` if empty), `slowest()` (name of the span with the longest duration, `None` if empty) and `to_json_line()` (JSON with sorted keys of `{"spans": [...]}` where each span's attrs are redacted).
6. **You** implement `summarize_traces(traces)`: a dict with `count`, `error_rate` (share of traces where any span has `attrs["error"]` true), `p95_ms` (nearest-rank 95th percentile of `total_ms()`) and `mean_tokens` (sum of `attrs["tokens"]` over all spans divided by the number of traces); zeros for no traces.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
