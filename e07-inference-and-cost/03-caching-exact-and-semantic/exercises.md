# E07-03 exercises: Caching: exact and semantic

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Show a hit, a miss and an expiry with an injected clock. Evidence: the sequence.

### Exercise 2

**Easy.** Print the similarity of five prompt pairs and propose a threshold. Evidence: the table.

### Exercise 3

**Medium.** Add the prompt version to `make_key` and show it forces a miss. Evidence: code and a test.

### Exercise 4

**Medium.** Add a `user_id` to the key for personalised answers. Evidence: a test that two users do not share answers.

### Exercise 5

**Hard.** Describe an attack or accident where a semantic cache returns a wrong answer, and a check that would catch it. Evidence: a paragraph.

## Challenge

Estimate for a product of yours what share of requests are repeats or near-repeats (from logs), the saving from a cache at that rate, and the correctness risk you accept.

## Self-check quiz

1. What goes into an exact cache key?
2. Why an injected clock?
3. What does a semantic threshold control?
4. Name a caching risk.
5. How do you know a cache helps?

Answers are in [solutions.md](solutions.md). Try first.
