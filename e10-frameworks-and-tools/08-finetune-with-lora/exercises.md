# E10-08 exercises: Fine-tune with LoRA and serve it

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Count the trainable numbers of the 256 x 256 layer for rank 16. Evidence: the number and its share of the frozen ones.

### Exercise 2

**Easy.** Fill `B` with random numbers instead of zeros. Evidence: how much the untrained layer's answers change. Then set both `A` and `B` to zero and look at the gradients.

### Exercise 3

**Medium.** A prompt has 60 tokens, the answer 4. Which share of the tokens does the loss see? What would the model mostly learn without the mask? Evidence: the calculation and two sentences.

### Exercise 4

**Medium.** Merge a layer and convert it to 16 bits (`.half()`). Evidence: the largest difference to the unmerged layer. Is it a problem?

### Exercise 5

**Hard.** Build a data set in which every text appears twice and split it at random (20% test). Evidence: the share of test texts whose twin is in the training set, and the same for your `split`.

## Challenge

Take a sorting task of your own with at least 300 labelled examples. Compare three candidates on the same held-out set: a small model with a good prompt, a larger model with the same prompt, and the small model after LoRA. Decide with quality, seconds per answer and the work of keeping it up to date.

## Self-check quiz

1. Why does `B` start with zeros, and `A` not?
2. What does `-100` in the labels mean?
3. What does merging change?
4. Accuracy 92% after training. Which two other numbers do you want to see?
5. Your documents change every week. LoRA or retrieval?

Answers are in [solutions.md](solutions.md). Try first.
