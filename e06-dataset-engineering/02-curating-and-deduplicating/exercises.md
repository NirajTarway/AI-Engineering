# E06-02 exercises: Curating and deduplicating

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Run the pipeline on 10 questions of your own. Evidence: before and after counts.

### Exercise 2

**Easy.** Print the similarity of five pairs and choose a threshold. Evidence: the table and your choice.

### Exercise 3

**Medium.** Add a function that drops rows from a training set that are near-duplicates of any evaluation row. Evidence: code and a test.

### Exercise 4

**Medium.** Change `n` to 2 and 4 and show how similarities change. Evidence: numbers.

### Exercise 5

**Hard.** Explain how MinHash approximates Jaccard and why it avoids comparing every pair. Evidence: half a page.

## Challenge

Take two real files (training and evaluation questions). Measure how many evaluation rows have a near-duplicate in the training set, and decide what to do about it.

## Self-check quiz

1. Why shingles instead of single words?
2. What is Jaccard similarity?
3. Who chooses the threshold?
4. Why dedupe against the evaluation set?
5. What is the cost problem of pairwise comparison?

Answers are in [solutions.md](solutions.md). Try first.
