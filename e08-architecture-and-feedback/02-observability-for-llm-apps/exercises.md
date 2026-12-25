# E08-02 exercises: Observability for LLM apps

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Build a trace of four spans for a request of yours. Evidence: `total_ms` and `slowest`.

### Exercise 2

**Easy.** Redact a log line you wrote earlier in this course. Evidence: before and after.

### Exercise 3

**Medium.** Add the prompt version and model name to every span and show how you would find all traces for prompt v3. Evidence: code.

### Exercise 4

**Medium.** Add `p50_ms` to the summary. Evidence: code and a test.

### Exercise 5

**Hard.** Add sampling: keep every error trace and 10% of the others (deterministically, by hash of a trace id). Evidence: code and counts.

## Challenge

Write the logging policy for a product of yours: what is recorded per request, what is never recorded, how long it is kept, and who may read it.

## Self-check quiz

1. What is a span?
2. Why redact before logging?
3. Why record the prompt version?
4. Why is total time not the sum of spans?
5. Why p95, not the mean?

Answers are in [solutions.md](solutions.md). Try first.
