# E06-02: Curating and deduplicating

> **Learning objectives.** After this lesson you can:
> - Remove exact and near duplicates using word shingles and Jaccard similarity.
> - Filter rows by simple quality rules.
> - Explain what near-duplicate removal protects against.
>
> **Prerequisites:** [E06-01](../01-auditing-a-dataset/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Exact-match dedupe misses `Reset my password` and `how do I reset my password?`. Near-duplicates inflate scores, bias training toward common phrasings and leak between training and evaluation sets. Curation keeps the data you want and drops the rest.

## Intuition

Two texts are near-duplicates when they share most of their short word sequences. Cut each text into overlapping word triples (shingles) and compare the sets: the fraction they share is the Jaccard similarity. If two rows share more than, say, 80%, keep only the first.

## Concepts

- **Normalise:** lower-case, remove punctuation, collapse spaces.
- **Shingle:** an overlapping run of `n` words (here `n = 3`). Texts with fewer than `n` words have one shingle: the whole text.
- **Jaccard similarity:** `|A and B| / |A or B|`, between 0 (nothing shared) and 1 (identical).
- **Near-duplicate threshold:** a similarity above which two rows are treated as the same example. It is a judgement call; look at examples around it.
- **Quality filter:** simple rules such as minimum and maximum words and banned strings.
- **Cost:** comparing every pair is quadratic; at scale use hashing methods such as MinHash (beyond this lab).

## Walkthrough

Rows: (1) `how do I reset my password`, (2) `How do I reset my password?`, (3) `how can I reset my password today`, (4) `what are your opening hours`.

1. Normalise 1 and 2: identical, so **exact dedupe** drops row 2.
2. Shingles of 1: {how do i, do i reset, i reset my, reset my password}. Of 3: {how can i, can i reset, i reset my, reset my password, my password today}.
3. They share 2 shingles; the union has 7: Jaccard = 2/7 = 0.29: not near-duplicates at 0.8.
4. Row 4 shares nothing. Result: rows 1, 3, 4 stay.
5. At a threshold of 0.25 rows 1 and 3 would merge: the threshold is a choice, so inspect pairs near it.

## In practice: the duplicate that wore different words

```mermaid
flowchart LR
  A["Rows"] --> B["Normalise"]
  B --> C["Exact match: hash"]
  C --> D["Near match: shingles and Jaccard"]
  D --> E["Same meaning: embeddings"]
  E --> F["Review pairs near the threshold"]
  F --> G["Keep one per cluster"]
```

**A failure worth knowing (illustrative).** After near-duplicate removal a team still finds dozens of ways to ask for a password reset. Try the lesson's opening pair: `reset my password` has one 3-word shingle, `how do I reset my password` has four, and they share one, so the Jaccard similarity is 1/4 = 0.25. No sensible threshold catches that. Shingles find *copied text*, not *repeated meaning*. For meaning, compare embeddings, and expect to review more pairs by hand.

**Short texts need gentler settings.** Changing one word in the middle of a 10-word sentence destroys 3 of its 8 shingles. The two versions then share 5 of 11, a similarity of 0.45. For short messages use smaller shingles (`n = 2` or characters) and a lower threshold.

**Repetition is also information.** If 400 people ask the same question, that is your most important question. For *training and testing*, keep one copy so that it does not dominate. For *deciding what to build*, keep the count. Store it as a weight before you delete the rows.

**Which copy survives?** The lab keeps the first. Often you want the newest, the longest or the one a person has reviewed. Sort by that preference before removing duplicates.

**Filters have side effects.** "At least 3 words" removes `Cancel order`, a perfectly good request. Look at a sample of what each filter **deletes**, not only at what it keeps.

**Before you ship, ask:** What did we delete, and did anyone look? Did we compare with the evaluation set? Did we save the counts?

## Common mistakes

- Only exact matching.
- A threshold copied from a blog post without looking at pairs.
- Deduplicating the training set but not against the evaluation set.
- Quadratic comparison on a million rows.
- Dropping rare but valid rows with an over-strict quality filter.

<details>
<summary>Optional deep dive</summary>

Large-scale pipelines hash shingles into short signatures (MinHash) and bucket similar signatures so only candidates are compared. The idea is the same; the cost is not quadratic.

</details>

## Summary and key takeaways

- Normalise, then compare shingle sets with Jaccard.
- Choose and inspect the threshold.
- Keep the first of each near-duplicate cluster.
- Dedupe across train and evaluation sets too.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499)
- [Jaccard index (Wikipedia)](https://en.wikipedia.org/wiki/Jaccard_index)

See also: [AI Odyssey: data science](https://github.com/NirajTarway/ai-odyssey/tree/main/02-data-science)

---
Previous: [E06-01 Auditing a dataset](../01-auditing-a-dataset/README.md) · Module: [E06 Dataset engineering](../README.md) · Next: [E06-03 Synthetic data and its limits](../03-synthetic-data-and-its-limits/README.md)
