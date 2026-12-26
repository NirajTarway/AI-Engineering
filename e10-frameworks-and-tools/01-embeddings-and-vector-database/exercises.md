# E10-01 exercises: Real embeddings and a vector database

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Search the lab's four documents for "What is the capital of France?" with `k=4`. Evidence: the ids and similarities, and one sentence on what they mean.

### Exercise 2

**Easy.** Embed "The meeting is on Monday." and "The meeting is on Tuesday." and compute their similarity. Evidence: the number, and a kind of question for which this is dangerous.

### Exercise 3

**Medium.** How much work does a sync do? Change one text of four and print `len(embedder.embedded)` before and after. Evidence: both numbers.

### Exercise 4

**Medium.** Create a collection *without* the `configuration` argument and search for "How do I cancel my purchase?". Evidence: the distance, and why `1 - distance` is wrong here.

### Exercise 5

**Hard.** Truncation. Take a filler text of about 375 words. Put the sentence "The warranty lasts two years." once at its beginning and once at its end, and compare both with the question "How long is the warranty?". Evidence: the similarities, and what you conclude for chunk sizes.

## Challenge

Move the store to a database your team already runs (for example PostgreSQL with pgvector, or Qdrant). Keep the four functions and their checks; replace only what is inside. Write down what became easier and what became harder.

## Self-check quiz

1. Why does a vector search always return something?
2. What must you store beside the vectors so that a model change is noticed?
3. A contradiction gets similarity 0.82. Is the model broken?
4. Why filter in the database and not afterwards?
5. What happens to the end of a 2,000-word text in MiniLM?

Answers are in [solutions.md](solutions.md). Try first.
