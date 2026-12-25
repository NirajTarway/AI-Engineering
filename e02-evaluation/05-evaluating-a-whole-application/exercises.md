# E02-05 exercises: Evaluating a whole application

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Run the gate on two result lists of your own. Evidence: the `(ok, reasons)` output.

### Exercise 2

**Easy.** Change `max_slice_drop` and show a release flip from blocked to allowed. Evidence: two outputs.

### Exercise 3

**Medium.** Add a `min_cases` argument so thin slices are reported but not gated. Evidence: code and test.

### Exercise 4

**Medium.** Write the gate result as a short Markdown report. Evidence: the report.

### Exercise 5

**Hard.** Add caching: do not re-run cases whose prompt and model version are unchanged. Evidence: a count of model calls with and without the cache.

## Challenge

Write the release rule for a product of yours as a paragraph: which slices, which limits, who may waive, and where the waiver is recorded.

## Self-check quiz

1. What does a slice reveal?
2. What is a thin slice?
3. Why must a gate return reasons?
4. Who decides on a waiver?
5. Which two things does the gate compare?

Answers are in [solutions.md](solutions.md). Try first.
