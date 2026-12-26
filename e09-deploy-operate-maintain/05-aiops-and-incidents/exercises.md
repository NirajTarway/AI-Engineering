# E09-05 exercises: AIOps: AI that helps run systems

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Sort ten tasks from your work (or from this module) into MLOps, LLMOps and AIOps. Evidence: the table and one task that was hard to place.

### Exercise 2

**Easy.** Compare the lab's detector with a mean and standard-deviation rule on `QUIET + [900, 90]`. Evidence: what each one finds, and why.

### Exercise 3

**Medium.** Ask `FakeModel` for an incident summary with a function that sometimes invents an id, and fall back to a plain list of alerts when `grounded` says no. Evidence: code and both outputs.

### Exercise 4

**Medium.** Add a brake to `decide`: at most two automatic runs of the same action per hour. Evidence: code and a test with an injected clock.

### Exercise 5

**Hard.** Write five past or invented incidents with alerts, dependencies and the true cause. Measure how often `likely_causes` contains it. Evidence: the score, and one incident where the method must fail.

## Challenge

Design an assistant for the person on call at a place you know: what it may read, which one action it may take alone, how it shows its evidence, how you would measure it on old incidents, and how to switch it off.

## Self-check quiz

1. What is the difference between AIOps and LLMOps?
2. Why use the median and MAD instead of the mean and standard deviation?
3. When do two alerts belong to the same incident?
4. Why are logs untrusted input?
5. Who decides whether a proposed action runs?

Answers are in [solutions.md](solutions.md). Try first.
