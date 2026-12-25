# E07-04 exercises: A cost model for your product

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute the request cost for your own typical prompt and answer sizes with made-up prices. Evidence: the arithmetic.

### Exercise 2

**Easy.** Show how a doubling of prompt length changes monthly cost. Evidence: two numbers.

### Exercise 3

**Medium.** Add retries: if 5% of requests are retried once, what is the extra cost? Evidence: code and a number.

### Exercise 4

**Medium.** Build a table of cost per success for success rates 0.6 to 1.0. Evidence: the table.

### Exercise 5

**Hard.** Combine a cache and a router in one monthly estimate and show which saves more at your assumptions. Evidence: code and the two savings.

## Challenge

Build the one-page cost model of a feature of yours: per-request cost by component, monthly cost at three traffic levels, cost per success, and the one optimisation you would try first, with its break-even.

## Self-check quiz

1. Why does this course give no prices?
2. What is cost per success?
3. What does routing do to average cost?
4. When does a cache pay for itself?
5. Why add retries to the model?

Answers are in [solutions.md](solutions.md). Try first.
