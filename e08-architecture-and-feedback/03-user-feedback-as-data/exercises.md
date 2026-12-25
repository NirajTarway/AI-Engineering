# E08-03 exercises: User feedback as data

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Score ten events of your own. Evidence: the net scores.

### Exercise 2

**Easy.** Change the signal weights and show a case appearing or disappearing. Evidence: two outputs.

### Exercise 3

**Medium.** Add a `redact_case(case)` that masks emails and keys. Evidence: code and a test.

### Exercise 4

**Medium.** Sample 5 answers with no feedback for human review. Evidence: the sampling code.

### Exercise 5

**Hard.** Explain how voting bias could make the satisfaction rate rise while quality falls. Evidence: a short argument with an example.

## Challenge

Design the feedback loop for a product of yours: which signals you collect, how a person reviews candidates, how they enter the golden set, and how you stop tuning on them.

## Self-check quiz

1. Name two implicit signals.
2. Why not trust the vote rate as quality?
3. What goes through review before joining the golden set?
4. Why redact?
5. What should feedback never touch?

Answers are in [solutions.md](solutions.md). Try first.
