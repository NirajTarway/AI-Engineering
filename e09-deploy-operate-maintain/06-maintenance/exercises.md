# E09-06 exercises: Maintenance: models retire, documents change

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** List every model you use (also the one for embeddings and the judge) with its retirement date. Evidence: the table with sources and the day you looked. Write "not found" where that is the truth.

### Exercise 2

**Easy.** Make a comparison in which both models score the same and the verdict is `hold`. Evidence: the two dictionaries.

### Exercise 3

**Medium.** Run `sync_plan` on a folder of your own notes, change one, delete one, add one, and run it again. Evidence: both plans.

### Exercise 4

**Medium.** Protect against a half-broken loader: refuse a plan that would delete more than 20% of the index unless a person confirms. Evidence: code and two tests.

### Exercise 5

**Hard.** Write the complete plan for moving to a new embedding model without downtime and with a way back. Evidence: the steps, with the check that must pass before each one.

## Challenge

Write a one-year maintenance calendar for a product of yours: tasks, intervals, owners, and the evidence each task leaves behind. Then cross out a third of it, and say what you accept by doing so.

## Self-check quiz

1. Why is a retirement date a deadline for you and not for the provider?
2. Why compare two models case by case?
3. Which part of an index sync is forgotten most often?
4. Why does a new embedding model need a new index?
5. How do you know that a backup works?

Answers are in [solutions.md](solutions.md). Try first.
