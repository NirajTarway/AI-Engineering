# E09-02 exercises: Safe rollouts: shadow, canary, rollback

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Assign 20 made-up users at 5%, 25% and 100%. Evidence: the table, and a sentence that shows nobody moved back.

### Exercise 2

**Easy.** Change the salt and compare who is in the first 5% of 2,000 users. Evidence: the size of both groups and of their overlap.

### Exercise 3

**Medium.** Simulate the rule: 2,000 canaries of 200 requests with a true bad rate of 8%, old rate 4%. Evidence: how often each verdict appears. Repeat for 4%.

### Exercise 4

**Medium.** Add a second signal, p95 latency, that can also cause a rollback. Evidence: code and a test in which quality is fine and latency is not.

### Exercise 5

**Hard.** Your next release changes the index format, and the old code cannot read it. Write the sequence of deployments that keeps a rollback possible at every step. Evidence: the numbered steps and what you can go back to after each.

## Challenge

Write the rollout plan for a product of yours: stages, the bad-outcome signal, `min_n`, `max_extra`, how long a stage lasts, and who decides. Say which harm this plan would miss.

## Self-check quiz

1. What does the user see during a shadow run?
2. Why assign by hash and not at random per request?
3. Why wait for `min_n` requests?
4. What exactly do you roll back?
5. Name something a rollback cannot undo.

Answers are in [solutions.md](solutions.md). Try first.
