# E04-03 exercises: RAG in production

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Run three questions through your function with a scripted model. Evidence: the result dicts.

### Exercise 2

**Easy.** Change `min_score` and show an answer flip to abstention. Evidence: two outputs.

### Exercise 3

**Medium.** Track abstention rate, uncited rate and bad-citation rate over a list of results. Evidence: a summary function and its output.

### Exercise 4

**Medium.** Make the lab's abstention message configurable and add the nearest topic found. Evidence: code.

### Exercise 5

**Hard.** Design a check that the cited chunk actually supports the claim, using a judge from E02-03. Evidence: the prompt and the cases it would catch.

## Challenge

List three questions a user of your product could ask where the right behaviour is to abstain. Write the rule that makes your system abstain on each, and the test that proves it.

## Self-check quiz

1. Why not call the model when evidence is weak?
2. What is a hallucinated citation?
3. Why filter stale chunks first?
4. Does a citation prove the claim is supported?
5. What rates would you track?

Answers are in [solutions.md](solutions.md). Try first.
