# E09-04 exercises: SLOs, alerts and error budgets

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Define "good" for a product of yours in one sentence with numbers. Evidence: the sentence and one request that is quick, has status 200 and is **not** good.

### Exercise 2

**Easy.** For SLOs of 0.9, 0.99 and 0.999 and 50,000 requests a month, compute the budget. Evidence: three numbers, and which SLO you could afford.

### Exercise 3

**Medium.** Derive the page threshold for "wake me if 5% of the 30-day budget is gone within one hour". Evidence: the calculation.

### Exercise 4

**Medium.** Give yourself 30 days of made-up daily numbers with one bad evening, and print budget, burn rate and alert for each day. Evidence: the table.

### Exercise 5

**Hard.** Write the runbook for the page "users get bad answers": what the user feels, the first three things to look at, what may be done without asking, and whom to wake next. Evidence: one page, then test it on a person who does not know the system.

## Challenge

Write an error-budget policy for a product of yours: the SLO, what happens at 25% left and at zero, who may make an exception, and where that is recorded.

## Self-check quiz

1. What is an error budget?
2. What does a burn rate of 2 mean for a 30-day budget?
3. Why two windows?
4. What is the difference between a page and a ticket?
5. Why watch the abstention rate separately?

Answers are in [solutions.md](solutions.md). Try first.
