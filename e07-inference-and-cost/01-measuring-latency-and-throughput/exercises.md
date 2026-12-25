# E07-01 exercises: Measuring latency and throughput

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute p50, p95 and p99 for 20 made-up latencies. Evidence: the summary.

### Exercise 2

**Easy.** Show two lists with the same mean and very different p95. Evidence: both summaries.

### Exercise 3

**Medium.** Split latencies into cached and uncached and report each. Evidence: two summaries.

### Exercise 4

**Medium.** Use `FakeModel` (latency_ms and per_token_ms) to produce 50 simulated latencies and check an SLO. Evidence: code and result.

### Exercise 5

**Hard.** Explain why p99 needs far more samples than p50 to be stable. Evidence: a short argument with numbers.

## Challenge

Write the SLO for one feature of a product of yours: the percentile, the limit, how it is measured and what happens when it is missed.

## Self-check quiz

1. Why not report the mean?
2. What is TTFT?
3. How is decode speed computed?
4. What is an SLO?
5. Why separate cached traffic?

Answers are in [solutions.md](solutions.md). Try first.
