# E08-02: Observability for LLM apps

> **Learning objectives.** After this lesson you can:
> - Record each request as a trace of timed spans with attributes.
> - Redact secrets and personal data before anything is logged.
> - Summarise many traces into error rate, tail latency and token use.
>
> **Prerequisites:** [E08-01](../01-the-gateway/README.md), [E07-01](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How many traces must you keep?](images/picture.png)

You keep 1% of all traces. An error that happens 20 times a day is then probably not in your sample, unless you always keep the errors.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/02-observability-for-llm-apps/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Traces kept | Chance of an example, random | Traces stored per day | Keep all errors as well: stored |
| --- | --- | --- | --- |
| 0.1% | 2% | 10 | 30 |
| 1.0% | 18% | 100 | 120 |
| 5.0% | 63% | 500 | 519 |
| 20.0% | 98% | 2,000 | 2,016 |

- Uniform sampling is fine for averages and bad for rare events.
- "Keep every error, every slow request and 1% of the rest" costs hardly more storage.
- Decide after the request has finished: at the start you do not know yet that it will fail.

**Where this picture is wrong:** It only helps with errors the system notices. A wrong answer with status 200 is not marked as an error.
<!-- end results -->

## In practice: the log that hid its own numbers

```mermaid
flowchart LR
  U["User question"] --> T["Trace id"]
  T --> A["Span: retrieve"]
  T --> B["Span: model, with prompt version and tokens"]
  T --> C["Span: guard"]
  A & B & C --> R["Redact"]
  R --> L["One log line"]
  L --> D["Dashboard: errors, p95, tokens"]
  L --> S["Weekly sample read by a person"]
```

**A failure worth knowing (this one was in this lesson).** The first version of this lab's `redact` hid every attribute whose name *contains* `token`, so that API tokens never reach the log. It also hid `tokens: 300`, the count that the cost dashboard needs, and every logged line said `[REDACTED]`. The lab now allows a short, explicit list of safe names. The general rule: **hide by default, then allow named exceptions**, and test both that secrets disappear *and* that the numbers you need survive.

**Redaction by pattern always leaks something.** The lab finds email addresses and one style of key. It misses phone numbers, addresses, names, and keys in other formats. The safest personal data is the data you never logged: store lengths, ids and versions by default, and keep full text only for a sample, for a short time, with restricted access.

**Healthy systems can give bad answers.** Every request returned in 900 ms with no errors, and the answers were wrong. Ordinary monitoring cannot see that. Add quality signals: abstention rate, share of answers without citations, average answer length, and a judge's score on a daily sample. A sudden change in *answer length* is a cheap and surprisingly good alarm.

**Keep all the failures.** When you store only a sample, keep every error, every thumbs-down and every slow request, plus a random slice of normal traffic so that you know what normal looks like.

**Before you ship, ask:** Can we find one user's bad answer from yesterday in five minutes? What sensitive data could still slip through? Which chart would move if answers got worse but not slower?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/02-observability-for-llm-apps/lab.ipynb)

**Say it aloud:** [interview questions for E08](../../study/interview/e08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [OpenTelemetry documentation (concepts: traces and spans)](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) ([being written; read this until then](../../WHILE_YOU_WAIT.md#monitoring-and-drift))

**With real tools:** [E10-07 tracing with OpenTelemetry](../../e10-frameworks-and-tools/07-tracing-and-evaluating/README.md)

---
Previous: [E08-01 The gateway: guards, routing and fallback](../01-the-gateway/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-03 User feedback as data](../03-user-feedback-as-data/README.md)
