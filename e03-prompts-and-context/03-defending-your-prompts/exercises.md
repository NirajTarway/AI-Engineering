# E03-03 exercises: Defending your prompts

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** List three more attack phrases and add them. Evidence: the new list.

### Exercise 2

**Easy.** Write one harmless attack the tripwire misses (for example in another language or spelled with spaces). Evidence: the text.

### Exercise 3

**Medium.** Extend `redact_secrets` to also hide fake email addresses like `user@example.invalid`. Evidence: code and test.

### Exercise 4

**Medium.** Add logging: store every flagged input with a timestamp in a list. Evidence: a short run.

### Exercise 5

**Hard.** Write a one-page threat model for a product that summarises emails: what the model can reach, what an attacker controls, and which control limits each risk. Evidence: the page.

## Challenge

List every tool and data source a product of yours gives the model. For each, write what an attacker who controls the input could cause, and the least-privilege change that would reduce it.

## Self-check quiz

1. What is prompt injection?
2. Why escape the closing delimiter?
3. Why are phrase lists weak?
4. What is the strongest defence?
5. Why guard the output?

Answers are in [solutions.md](solutions.md). Try first.
