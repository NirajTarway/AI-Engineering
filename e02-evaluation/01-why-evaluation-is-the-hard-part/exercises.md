# E02-01 exercises: Why evaluation is the hard part

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Run a case set with `n=1` and `n=10` on a scripted flaky model. Evidence: both pass rates.

### Exercise 2

**Easy.** Write five cases for something you know and run them against a `FakeModel`. Evidence: the results list.

### Exercise 3

**Medium.** Add `worst_case(results)` returning the prompt with the lowest pass fraction. Evidence: code and output.

### Exercise 4

**Medium.** Explain why `consistent_pass` is lower than or equal to `pass_rate` in the lab. Evidence: a short proof or example.

### Exercise 5

**Hard.** Add a `min_runs_for_confidence` helper: with a true pass probability p, how many runs are needed so that a flaky case shows at least one failure with 95% probability? Evidence: the formula and a worked number.

## Challenge

Take an evaluation you or your team does today by eye. List how it varies between runs and between people, and write down the smallest set of repeated cases that would settle an argument about whether a change helped.

## Self-check quiz

1. Why is one run not enough?
2. What is a flaky case?
3. Which is stricter: pass rate or consistent pass?
4. Why separate evaluation cases from tuning cases?
5. Why is exact equality a poor test for open-ended answers?

Answers are in [solutions.md](solutions.md). Try first.
