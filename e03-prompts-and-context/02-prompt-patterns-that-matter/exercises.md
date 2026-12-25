# E03-02 exercises: Prompt patterns that matter

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Build a few-shot prompt with four examples for a task of yours. Evidence: the prompt text.

### Exercise 2

**Easy.** Show how the prompt changes if you add a hard edge-case example. Evidence: before and after.

### Exercise 3

**Medium.** Run `self_consistency` with `n=1, 5, 15` on a scripted flaky model. Evidence: how often each gives the right answer over 20 repeats.

### Exercise 4

**Medium.** Split a long prompt of yours into a three-step chain and say what you can now test separately. Evidence: the three prompts.

### Exercise 5

**Hard.** Compute the cost multiplier of a 3-step chain with self-consistency of 5 on the second step. Evidence: the arithmetic and a sentence on when it is worth it.

## Challenge

Pick a task where one prompt gives mixed results. Redesign it with exactly one pattern from this lesson, run both on a small golden set with module E02's tools, and report whether it helped.

## Self-check quiz

1. Why choose varied few-shot examples?
2. What does a chain trade?
3. What does self-consistency cost?
4. Why normalise before voting?
5. When is self-consistency a poor fit?

Answers are in [solutions.md](solutions.md). Try first.
