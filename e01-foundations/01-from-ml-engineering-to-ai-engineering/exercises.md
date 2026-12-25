# E01-01 exercises: From ML engineering to AI engineering

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Change one `NEGATIVE` word and re-run `evaluate`. Evidence: the two scores, before and after, in a note.

### Exercise 2

**Easy.** Add three of your own labelled messages to `CASES`. Evidence: the new baseline accuracy.

### Exercise 3

**Medium.** Write a fake model with `FakeModel(rules=[...])` that gets 9 of 10 right, wrap it as `predict`, and use `should_use_model`. Evidence: your code and the decision.

### Exercise 4

**Medium.** Show a case where a larger margin flips the decision. Evidence: two calls and their results.

### Exercise 5

**Hard.** Add `per_class_accuracy(preds, labels)` and find the class where the baseline is worst. Evidence: the numbers.

## Challenge

Pick a small task from your own work (tagging, routing, summarising). Write the baseline you would try first, the test set you would need (20 examples is enough to start), and the margin you would demand. One page, no code needed.

## Self-check quiz

1. What do you do first, before calling a model?
2. When do you pick the margin?
3. Why use the same test set for the baseline and the model?
4. Where does the work move when you build on a foundation model?
5. Name one problem with accuracy.

Answers are in [solutions.md](solutions.md). Try first.
