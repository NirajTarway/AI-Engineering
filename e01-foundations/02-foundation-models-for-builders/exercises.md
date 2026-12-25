# E01-02 exercises: Foundation models for builders

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Use `count_tokens` on three of your own prompts. Evidence: the three counts.

### Exercise 2

**Easy.** Compute `softmax_with_temperature([2,1,0], t)` for t = 0.1, 1, 10. Evidence: the three lists; describe the trend in one sentence.

### Exercise 3

**Medium.** Write `fit_prompt(system, notes, question, window, reserve)` that drops the last note until it fits. Evidence: a call that drops two notes.

### Exercise 4

**Medium.** Use `FakeModel` with a list of variants and `temperature=0.8` over 20 calls. Evidence: the set of distinct answers seen, and the same run at temperature 0.

### Exercise 5

**Hard.** Explain, in five lines, why cutting the *beginning* of a prompt can remove the instructions. Evidence: the note, plus a better truncation policy.

## Challenge

Take a real prompt from a project of yours. Count its parts, list what you would cut first when it grows by 50%, and justify the order.

## Self-check quiz

1. Why leave an output reserve?
2. What does a lower temperature do?
3. Does temperature add knowledge?
4. Why measure tokens with your provider's tokenizer in production?
5. What does post-training add to a base model?

Answers are in [solutions.md](solutions.md). Try first.
