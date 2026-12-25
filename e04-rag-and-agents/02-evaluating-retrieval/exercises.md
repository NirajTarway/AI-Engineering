# E04-02 exercises: Evaluating retrieval

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute recall@1, @3 and @5 for a ranking of your own. Evidence: the three numbers.

### Exercise 2

**Easy.** Make a ranking where precision@3 is high and recall@3 is low. Evidence: the example.

### Exercise 3

**Medium.** Run `evaluate_retriever` with the hybrid retriever from E04-01 at `alpha` 0, 0.5 and 1. Evidence: a table.

### Exercise 4

**Medium.** Add a `hit_rate(retrieve, cases, k)` (the share of questions with at least one relevant chunk). Evidence: code and a result.

### Exercise 5

**Hard.** Explain why raising k always raises recall but can lower the answer quality. Evidence: a paragraph.

## Challenge

Label 15 real questions with their relevant chunks, run two retrieval settings, and decide which is better with the sign test from E02-04.

## Self-check quiz

1. What does recall@k measure?
2. What is MRR?
3. Why evaluate retrieval separately?
4. What is a retrieval failure here?
5. How should you choose k?

Answers are in [solutions.md](solutions.md). Try first.
