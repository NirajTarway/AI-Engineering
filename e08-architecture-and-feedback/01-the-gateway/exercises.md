# E08-01 exercises: The gateway: guards, routing and fallback

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Add a new hard term and show a request changing route. Evidence: two records.

### Exercise 2

**Easy.** Show the record for each outcome: normal, blocked, fell back, error. Evidence: four dicts.

### Exercise 3

**Medium.** Add a per-user request limit to the input guard. Evidence: code and a test with an injected clock.

### Exercise 4

**Medium.** Log each record as a JSON line (see the next lesson). Evidence: three lines.

### Exercise 5

**Hard.** Evaluate your router: on a golden set, compare the small model's pass rate on requests it receives with the large model's. Evidence: both rates and a verdict.

## Challenge

Draw the gateway for a product of yours as a list of steps in order (guards, cache, router, call, fallback, output guard, log). Say which step each earlier lesson built and what you would test in each.

## Self-check quiz

1. Why one gateway?
2. Why guard before calling?
3. What does a fallback risk?
4. Why guard the output?
5. What should the gateway return?

Answers are in [solutions.md](solutions.md). Try first.
