# E02-03 exercises: AI as a judge

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Write a 1-to-5 rubric for 'helpful answer' with one sentence per level. Evidence: the rubric.

### Exercise 2

**Easy.** Run `position_bias` on a judge that always says B. Evidence: the number.

### Exercise 3

**Medium.** Build a judge that prefers longer answers and show `pairwise_debiased` does not fix verbosity bias. Evidence: code and reasoning.

### Exercise 4

**Medium.** Hand-score six answers, score them with a fake judge, and compute agreement at tol 0 and 1. Evidence: the table.

### Exercise 5

**Hard.** Add a panel: three judges vote, majority wins. Evidence: code and a case where the panel differs from one judge.

## Challenge

Design the check you would run to decide whether a judge is good enough to replace human marking for one of your tasks: sample size, tolerance, the biases you will test and the agreement you will demand.

## Self-check quiz

1. What is position bias?
2. How does the swap test work?
3. What must you do before trusting a judge?
4. Does swapping fix verbosity bias?
5. Why write a rubric?

Answers are in [solutions.md](solutions.md). Try first.
