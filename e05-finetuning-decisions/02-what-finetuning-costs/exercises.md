# E05-02 exercises: What parameter-efficient finetuning costs and saves

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute the LoRA fraction for ranks 1, 4, 16 and 64 on a 4,096 square matrix. Evidence: a table.

### Exercise 2

**Easy.** Compute weights memory for a 70-billion-parameter model at 16, 8 and 4 bits. Evidence: three numbers.

### Exercise 3

**Medium.** For a model with 32 layers and four 4,096 x 4,096 matrices per layer, compute total LoRA parameters at rank 16. Evidence: arithmetic and the answer.

### Exercise 4

**Medium.** State two things the rule-of-thumb training memory ignores. Evidence: a short note.

### Exercise 5

**Hard.** Find a budget (in GB) below which you cannot full-finetune a 7B model but can LoRA it, and explain what other costs remain. Evidence: the numbers and a paragraph.

## Challenge

Choose a model size you could plausibly use and the memory you actually have. Work out whether you can store it, serve it, LoRA-tune it and fully tune it, and write down which assumptions you made.

## Self-check quiz

1. How many parameters does a rank-r adapter add to a d_in x d_out matrix?
2. Why does LoRA save training memory?
3. What is 7 billion parameters in 16-bit?
4. Do adapters add facts?
5. What does the lab's training-memory rule ignore?

Answers are in [solutions.md](solutions.md). Try first.
