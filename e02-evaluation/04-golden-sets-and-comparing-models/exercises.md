# E02-04 exercises: Golden sets and comparing models

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute `sign_test_p` for 6-4, 8-2 and 10-0. Evidence: three numbers.

### Exercise 2

**Easy.** Add three near-duplicate cases to a set and show `dedupe_cases` removes them. Evidence: before and after counts.

### Exercise 3

**Medium.** How many decisive cases at 80% wins for A give p < 0.05? Evidence: a small search.

### Exercise 4

**Medium.** Show that adding 100 cases where both models agree does not change `p`. Evidence: two runs.

### Exercise 5

**Hard.** Write a paired bootstrap that resamples the cases to give a 95% interval for the pass-rate difference. Evidence: code and result on a scripted pair.

## Challenge

Draw up the golden-set plan for a product of yours: which tags, how many per tag, where cases come from (real logs, not invented), and when you will refresh the set.

## Self-check quiz

1. Why remove duplicates?
2. Why compare on the same cases?
3. Which cases enter the sign test?
4. What does a large p-value mean?
5. Why stratify?

Answers are in [solutions.md](solutions.md). Try first.
