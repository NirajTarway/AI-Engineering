# E02-02 exercises: Exact and functional checks

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Normalise five strings of your own. Evidence: input and output pairs.

### Exercise 2

**Easy.** Show two answers with the same `token_f1` but opposite meaning. Evidence: the pair and the scores.

### Exercise 3

**Medium.** Add `date_pass(text)` that accepts ISO dates like 2026-12-25 only. Evidence: tests for 3 good and 3 bad dates.

### Exercise 4

**Medium.** Extend `valid_json_keys` to check value types. Evidence: signature, code and tests.

### Exercise 5

**Hard.** Design a functional check for a model that writes a SQL query: how do you run it safely and compare results? Evidence: a half-page design.

## Challenge

For one task in your own work, place the possible checks on the ladder (rule, overlap, judge). Write the cheapest honest check for it and one example it would wrongly pass.

## Self-check quiz

1. Why normalise before exact match?
2. Give one weakness of token F1.
3. What does valid JSON not guarantee?
4. Why use tolerance for numbers?
5. When should you run model-written code?

Answers are in [solutions.md](solutions.md). Try first.
