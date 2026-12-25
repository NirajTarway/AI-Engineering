# Capstone exercises: Capstone: a document Q&A product, from brief to release gate

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Add a sixth note and two cases (one answerable, one not). Evidence: the new `run_eval` output.

### Exercise 2

**Easy.** Raise `min_score` to 0.6 and find which answerable questions are now refused. Then write one unanswerable question that Docsy answers anyway at the original 0.5. Evidence: the failing questions and the wrong answer.

### Exercise 3

**Medium.** Add the gateway from E08-01 around `answer`. Evidence: a short run showing a blocked and a fell-back request.

### Exercise 4

**Medium.** Add a trace (E08-02) for each `answer` call. Evidence: three JSON lines with no secrets.

### Exercise 5

**Hard.** Replace `score` with the hybrid scorer from E04-01 and compare retrieval metrics (E04-02) on ten questions of your own. Evidence: a table and a verdict with the sign test.

## Challenge

Give your documents to a colleague (or reread them tomorrow) and ask them to find a threshold, an assumption or a failure case that you did not think of. Fix the documents and note what you changed.

## Self-check quiz

1. Why write the brief before the code?
2. What does Docsy do when no note scores high enough?
3. Why score answerable and unanswerable cases separately?
4. What can the checker not tell you?
5. Why re-run with a real model before launch?

Answers are in [solutions.md](solutions.md). Try first.
