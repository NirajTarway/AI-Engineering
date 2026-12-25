# E04-01 exercises: Retrieval basics

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Chunk a paragraph of your own with two settings. Evidence: the chunk counts.

### Exercise 2

**Easy.** Find a query where keyword search wins and one where it loses (use a plural or a synonym). Evidence: two queries and scores.

### Exercise 3

**Medium.** Add simple stemming (strip a trailing `s`) to `keyword_scores`. Evidence: before and after on `item` vs `items`.

### Exercise 4

**Medium.** Add a metadata filter: only rank docs whose `lang` field matches. Evidence: code and a test.

### Exercise 5

**Hard.** Show with a small example why vector search with real embeddings can match 'automobile' to 'car' while keyword search cannot, and what the toy embedding cannot do. Evidence: a paragraph.

## Challenge

Take ten real questions and ten real documents from your work. Rank by keyword, vector and hybrid, and write down where each fails.

## Self-check quiz

1. Why overlap chunks?
2. When does keyword search beat vector search?
3. When does vector search win?
4. What does `alpha` control in hybrid?
5. Why does retrieval set a ceiling?

Answers are in [solutions.md](solutions.md). Try first.
