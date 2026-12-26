# E09-03 exercises: Capacity, rate limits and overload

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute requests in progress and copies for a product of yours at its busiest hour. Evidence: the numbers and where each came from.

### Exercise 2

**Easy.** Compute `calls_per_request` for `fail` 0.1, 0.5, 0.9 and 1.0 with 3 retries. Evidence: the table and the point where retries stop helping.

### Exercise 3

**Medium.** Fire 1,000 clients that all failed at time 0 and retry once: first without jitter (`chance = 1`), then with. Evidence: how many arrive in the busiest 0.1 seconds in each case.

### Exercise 4

**Medium.** Write a circuit breaker: after 5 failures in a row, refuse for 30 seconds, then let one trial call through. Evidence: code and tests with an injected clock.

### Exercise 5

**Hard.** Simulate a queue: 5 requests per second arrive, 4 are finished, users leave after 10 seconds. Compare "accept everything" with `admit` over 10 minutes. Evidence: how many users got an answer in time in each case.

## Challenge

Write the overload plan for a product of yours: the limits per customer, what is refused first, which cheaper mode exists, what the refused user reads, and how you tested it.

## Self-check quiz

1. What does Little's law say?
2. Why does a slow provider increase your load?
3. Why count tokens in the limit and not only requests?
4. Why add randomness to a retry delay?
5. Where should retries live?

Answers are in [solutions.md](solutions.md). Try first.
