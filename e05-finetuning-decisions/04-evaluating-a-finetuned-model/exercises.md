# E05-04 exercises: Evaluating a finetuned model

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Run `verdict` on three made-up before/after results. Evidence: the three verdicts.

### Exercise 2

**Easy.** Compute the break-even for two cost and saving pairs. Evidence: the numbers.

### Exercise 3

**Medium.** Add the sign test from E02-04 so a gain counts only when it is significant. Evidence: code and one case where the gain is too small to trust.

### Exercise 4

**Medium.** Add a `max_gap` limit to `verdict` so a model with a large overfit gap is flagged. Evidence: code and a test.

### Exercise 5

**Hard.** Design the 'general ability' set for a product of yours: 20 cases from the features other than the tuned one. Evidence: the list of case types.

## Challenge

Write a one-page decision memo for a finetune you might do: baseline, target, expected saving, training cost, how you will measure forgetting, and the verdict rule you will apply before seeing results.

## Self-check quiz

1. What is forgetting?
2. Why not report the training score?
3. Which baseline should you compare with?
4. What does `investigate` mean?
5. What is break-even?

Answers are in [solutions.md](solutions.md). Try first.
