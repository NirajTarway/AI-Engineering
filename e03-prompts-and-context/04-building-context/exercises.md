# E03-04 exercises: Building context

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Pack the same chunks with budgets 10, 30 and 100. Evidence: the chosen ids each time.

### Exercise 2

**Easy.** Add a duplicate with different capitalisation. Evidence: dedupe output.

### Exercise 3

**Medium.** Change `pack_context` so a chunk must clear a minimum score. Evidence: code and a test.

### Exercise 4

**Medium.** Show with an example why stopping at the first chunk that does not fit would waste budget. Evidence: two runs.

### Exercise 5

**Hard.** Add a `max_per_source` limit so one document cannot fill the whole context. Evidence: code and a test with a `source` field.

## Challenge

Take a prompt of yours that includes retrieved or pasted material. Decide the budget, the minimum score, the dedupe rule and the order, and say how you would test that quality does not drop when you shrink the budget.

## Self-check quiz

1. Why skip a chunk instead of stopping?
2. Why dedupe?
3. Where do you put the best chunk?
4. Why label chunks with ids?
5. Is more context always better?

Answers are in [solutions.md](solutions.md). Try first.
