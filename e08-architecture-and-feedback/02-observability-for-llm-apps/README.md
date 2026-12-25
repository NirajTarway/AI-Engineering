# E08-02: Observability for LLM apps

> **Learning objectives.** After this lesson you can:
> - Record each request as a trace of timed spans with attributes.
> - Redact secrets and personal data before anything is logged.
> - Summarise many traces into error rate, tail latency and token use.
>
> **Prerequisites:** [E08-01](../01-the-gateway/README.md), [E07-01](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

When a user says 'it gave a strange answer yesterday', you need to find that request, see what was retrieved and prompted, and know how long each step took. Without traces you debug by guessing. With careless traces you leak secrets into your logs.

## Intuition

A trace is a receipt for one request: each step (retrieve, build prompt, model call, guard) is a line with start time, end time and a few facts. Receipts are useful only if you can find them, add them up and trust that they contain nothing you must not store.

## Concepts

- **Span:** one step with a name, start and end (ms) and attributes (model, tokens, error flag).
- **Trace:** all spans of one request. Total time is the latest end minus the earliest start.
- **Attributes:** small facts, never whole documents. Include the prompt **version** (E03-01).
- **Redaction:** before logging, replace values under sensitive keys (`key`, `secret`, `token`, `password`) and mask key-like strings and email addresses in text.
- **Aggregation:** error rate (traces where any span has `error: True`), p95 total time (nearest-rank), mean tokens per trace.
- **One log line:** a trace serialised as JSON with sorted keys, so lines are diffable and searchable.

## Walkthrough

A request produces three spans: `retrieve` (0 to 40 ms), `model` (40 to 940 ms, tokens 300), `guard` (940 to 945 ms).

1. Total = 945 ms; slowest span = `model`.
2. An attribute `api_key: sk-FAKE-abc12345` is replaced by `[REDACTED]`; the user text `mail me at a@b.example` becomes `mail me at [email]`.
3. The trace is written as one JSON line.
4. Over 20 traces: 1 had an error (error rate 0.05); p95 total time is 2,100 ms; mean tokens 280. **You** compare them with the SLO and the cost model.

## Common mistakes

- Logging whole prompts with user data.
- Redacting by key name only: secrets also hide in text.
- No prompt or model version on the trace.
- Averages only.
- Logs nobody can search by request id.

<details>
<summary>Optional deep dive</summary>

Production tracing tools use standard formats and sampling, so you keep every error and a fraction of the successes. The attributes you choose matter more than the tool.

</details>

## Summary and key takeaways

- A trace is timed spans with small attributes.
- Redact before you log.
- Aggregate: error rate, p95, tokens.
- Always record versions.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [OpenTelemetry documentation (concepts: traces and spans)](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining)

---
Previous: [E08-01 The gateway: guards, routing and fallback](../../e08-architecture-and-feedback/01-the-gateway/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-03 User feedback as data](../../e08-architecture-and-feedback/03-user-feedback-as-data/README.md)
