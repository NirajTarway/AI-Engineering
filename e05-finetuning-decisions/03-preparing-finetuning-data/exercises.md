# E05-03 exercises: Preparing finetuning data

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Build 10 records from your own question and answer pairs and validate them. Evidence: the problems list.

### Exercise 2

**Easy.** Show that splitting before dedupe can leak. Evidence: a small example.

### Exercise 3

**Medium.** Add a check for assistant answers longer than 500 characters. Evidence: code and a test.

### Exercise 4

**Medium.** Add a `tag` field and split so each tag keeps its share. Evidence: code and counts per tag.

### Exercise 5

**Hard.** Write a data-review checklist for a human who samples 50 records before upload (accuracy, tone, privacy, coverage). Evidence: the checklist.

## Challenge

Take a real set of examples from your work. Run the full pipeline, count what each stage removed, and write down the three records you would worry about most.

## Self-check quiz

1. Why dedupe before splitting?
2. Why split with a hash?
3. What is leakage?
4. What does JSONL mean?
5. What must never be in training files?

Answers are in [solutions.md](solutions.md). Try first.
