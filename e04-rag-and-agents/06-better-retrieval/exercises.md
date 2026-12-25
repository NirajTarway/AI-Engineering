# E04-06 exercises: Better retrieval: rewrite, fuse, re-rank

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Recompute the walkthrough's fusion with `k = 0`. Does the order change? Evidence: the four sums and the order.

### Exercise 2

**Easy.** Write three follow-up questions that cannot be searched alone, with their stand-alone versions. Evidence: three pairs.

### Exercise 3

**Medium.** Build a case where the first stage misses the right chunk, and show that no scorer can rescue it. Evidence: code and one sentence.

### Exercise 4

**Medium.** Use `recall_at_k` from E04-02 to compare keyword search alone with `two_stage` on five questions of your own. Evidence: a before-and-after table, including any question that got worse.

### Exercise 5

**Hard.** Write a check for the rewriter: every number in the original question must also be in the rewritten one; otherwise use the original. Evidence: code, and a fake model that drops the number.

## Challenge

You have a budget of 300 ms for retrieval. Keyword search takes 10 ms, vector search 40 ms, rewriting 400 ms, and re-ranking 8 ms per candidate. Design the pipeline and defend every stage you keep or drop.

## Self-check quiz

1. Why fuse ranks and not scores?
2. What is the first stage's job, and what is the re-ranker's?
3. Why can a re-ranker not fix low recall@50?
4. When should you skip query rewriting?
5. Why filter by metadata before cutting to the top k?

Answers are in [solutions.md](solutions.md). Try first.
