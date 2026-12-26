# E09-07 exercises: Safety, privacy and records in operation

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Write three harmless attacks for a product of yours, one per kind, each with its `forbidden` text. Evidence: the list and the report against `FakeModel`.

### Exercise 2

**Easy.** Draw the map of user text: every place it is written, and how long it stays. Evidence: the list. Mark the place you had forgotten.

### Exercise 3

**Medium.** Add an over-refusal check: the share of harmless questions that are refused. Evidence: code and a result on five questions that only *look* dangerous.

### Exercise 4

**Medium.** Cut the last two entries from an audit log and run `verify_log`. Then add a check against a saved copy of the newest hash. Evidence: both results.

### Exercise 5

**Hard.** One group is flagged: 0.80 against 0.92. Write how you would find out why before changing anything. Evidence: at least four possible causes and the check for each.

## Challenge

Write a one-page product record: what it is for and not for, the data it uses, known weak points and groups, test results with dates, who approved the current release, and where a user can object.

## Self-check quiz

1. Why report attacks per kind?
2. What do you do with a group that has four cases?
3. Name four places where a user's text can live.
4. What does the chain of fingerprints prove, and what not?
5. Why does safety testing continue after launch?

Answers are in [solutions.md](solutions.md). Try first.
