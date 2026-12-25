# E01-04 exercises: Calling models well

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Call `classify` with `fail_first=3` and `retries=3`. Evidence: whether it succeeds, and the wait list.

### Exercise 2

**Easy.** Pass a custom `sleep` that records the delays. Evidence: the list.

### Exercise 3

**Medium.** Add a `timeout_ms` check using `Response.latency_ms`: raise if the reply took too long. Evidence: test.

### Exercise 4

**Medium.** Write a pytest-style test with `FakeModel` for the repair path. Evidence: the test and its output.

### Exercise 5

**Hard.** Add a circuit breaker: after 5 consecutive failures, stop calling for the next 10 calls. Evidence: a short simulation.

## Challenge

Wrap the two functions in a small class `Client` with settings (retries, allowed labels) and a call log, so a product can inject a different model. Evidence: a short usage example.

## Self-check quiz

1. Which errors do you retry?
2. Why double the wait?
3. Why validate JSON that parsed?
4. How many repair attempts?
5. Why test with a fake model?

Answers are in [solutions.md](solutions.md). Try first.
