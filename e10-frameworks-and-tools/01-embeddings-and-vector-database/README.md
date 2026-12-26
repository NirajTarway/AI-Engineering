# E10-01: Real embeddings and a vector database

> **Learning objectives.** After this lesson you can:
> - Store texts with real embeddings in a vector database and search them by meaning.
> - Keep the index in step with the documents, and filter by metadata before you search.
> - Choose a similarity limit from measurements, and refuse to mix two embedding models.
>
> **Prerequisites:** [E04-01](../../e04-rag-and-agents/01-retrieval-basics/README.md), [E04-02](../../e04-rag-and-agents/02-evaluating-retrieval/README.md), [E09-06](../../e09-deploy-operate-maintain/06-maintenance/README.md) · **Time:** about 60 minutes · **Tools:** Python 3.11+, Chroma 1.5.9 and the embedding model all-MiniLM-L6-v2 (about 80 MB, downloaded once; free, no key, runs on any CPU).

**Play with it:** [embeddings.ipynb](embeddings.ipynb) shows the texts as points in space that you can turn, and lets you search with your own questions. [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/01-embeddings-and-vector-database/embeddings.ipynb)

## Why it matters

In E04-01 you built vector search with a toy embedding that only sees shared words. A customer who writes "How do I cancel my purchase?" shares no word with "To call off an order, open it and press Stop." The toy finds nothing. A real embedding model finds it, and a **vector database** keeps thousands or millions of such vectors on disk, searchable and up to date. Almost every RAG product has these two parts.

## Intuition

Think of a library that sorts books by what they are about, not by title. A new question gets a place on the shelves, and you take the books standing next to it. Two warnings come with the picture. There is always a nearest book, even if the library has nothing on your subject. And a book *for* a thing stands right beside the book *against* it, because both are about the same thing.

## Concepts

- **Embedding model:** a small neural network that turns a text into a list of numbers. MiniLM gives 384 of them. Texts with a similar meaning get a similar direction.
- **Cosine similarity and distance:** similarity 1 means the same direction, about 0 means unrelated. Chroma returns a *distance*: for cosine it is `1 - similarity`. Its default is another measure (squared L2), so choose cosine yourself.
- **Collection:** a named set of ids, vectors, texts and metadata.
- **Metadata filter:** "search only in this customer's documents" is a rule for the database, not a wish in a prompt.
- **HNSW:** the index most vector databases use. It looks at a small part of the vectors and is *approximate*: fast, and once in a while it misses a neighbour.
- **Truncation:** MiniLM reads at most 256 tokens. The rest of a longer text is silently ignored.

## Walkthrough

Ten short help texts of a shop and ten questions, written on purpose so that they share almost no words with the right text (measured on 2026-12-26):

| Search | Right text first | Right text in the top 3 |
|---|---|---|
| shared words | 1 of 10 | 1 of 10 |
| MiniLM | 8 of 10 | 10 of 10 |

1. "How do I cancel my purchase?" against "To call off an order, open it and press Stop.": similarity 0.539, no shared word.
2. "When will my package be sent?" gets the *refund* text first (0.458) and the right one third (0.318). Real embeddings are better, not perfect: this is why E04-06 adds a second look.
3. "What is the capital of France?" also gets an answer, with similarity 0.098. Nearest is not relevant: you need a limit.
4. The limit with the fewest mistakes on these 30 question-text pairs is 0.536, and it still makes 5 mistakes. A limit is a trade, not a truth.

Now the part that surprises people:

| Two texts | Similarity |
|---|---|
| We pay your money back. / We do **not** pay your money back. | 0.821 |
| The meeting is on **Monday**. / The meeting is on **Tuesday**. | 0.933 |
| We pay your money back. / You get a refund. | 0.562 |
| We pay your money back. / Wir zahlen Ihr Geld zurück. *(the same in German)* | 0.029 |

The opposite is closer than the paraphrase, and this model does not know German. For other languages, take a multilingual model and measure again.

## What it hides

Chroma can embed for you: pass texts and it picks a default model. Then nothing in your code says which model made the index. The lab passes the vectors itself and writes the model's name into the collection.

## In practice: the search that got worse overnight

```mermaid
flowchart LR
  D["Documents"] --> H{"Hash changed?"}
  H -- no --> K["Keep the vector"]
  H -- yes --> E["Embedding model"]
  E --> V[("Vector database<br/>+ model name")]
  Q["Question"] --> E2["The SAME model"]
  E2 --> F["Filter, then nearest k"]
  V --> F
  F --> T{"Above the limit?"}
  T -- yes --> A["Passages"]
  T -- no --> N["Say: nothing found"]
```

**A failure worth knowing (illustrative).** A team switches to a newer embedding model. New documents get new vectors, the old ones stay. Both models give 384 numbers, so nothing crashes. The search simply becomes strange, and it takes two weeks until someone notices. Vectors of two models live in different spaces: their similarity means nothing. Store the model's name with the index, refuse a mix, and build a new index beside the old one when you change the model (E09-02).

**A second one, from building this lab.** On 2026-12-15 version 1.0 of the package `tokenizers` came out, and Chroma 1.5.9 stopped being able to run its built-in MiniLM (`'Tokenizer' object has no attribute 'enable_truncation'`). Chroma allows any version from 0.13.2 on, so a fresh install broke without anyone changing a line. That is why `requirements.txt` says `tokenizers<1`.

**Which database?** Look at what you already run. PostgreSQL users often take the extension **pgvector** and keep one database. **Qdrant**, **Weaviate** and **Milvus** are servers made for vectors. **FAISS** is a fast library without storage or metadata. **Chroma** starts inside your program, which is why this lab uses it. For a few thousand texts, a plain array in memory is fine.

**Before you ship, ask:** Which model made this index, and how would we notice a mix? Who may see which document, and does the database enforce it? What do we show when nothing is above the limit?

## Common mistakes

- Reading a distance as a similarity: with a distance, *smaller* is better.
- Showing the nearest text without a limit.
- Trusting similarity to tell yes from no, or Monday from Tuesday.
- Filtering *after* the search: the top 3 may then all belong to someone else.
- Putting long documents in one vector: everything after 256 tokens is invisible to MiniLM.
- Treating vectors as anonymous. They come from the text and belong under the same deletion and access rules.

<details>
<summary>Optional deep dive</summary>

Recall of an approximate index can be measured: for a sample of questions, compare its top 10 with an exact search over all vectors. If 95 of 100 neighbours agree, its recall is 0.95. HNSW has settings that trade speed for recall (in Chroma `ef_search` and `max_neighbors`). Measure before you turn them: with a few thousand vectors, the search is rarely your slowest or weakest part.

</details>

## Summary and key takeaways

- A real embedding model finds meaning where words differ, and still makes mistakes.
- Store the vector, the text, a hash and the model's name.
- Embed only what changed; delete what is gone.
- Choose the limit from labelled pairs, and say so when nothing is found.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/01-embeddings-and-vector-database/lab.ipynb)

**Say it aloud:** [interview questions for E10](../../study/interview/e10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page). Frameworks change quickly: the pages may describe a newer version than this lab's `requirements.txt`.

- [Chroma documentation: getting started](https://docs.trychroma.com/docs/overview/getting-started)
- [Model card of all-MiniLM-L6-v2 (its limits are on this page)](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- [Malkov and Yashunin: the HNSW paper](https://arxiv.org/abs/1603.09320)

See also: [AI Odyssey: vector databases](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/04-vector-databases) ([being written; read this until then](../../WHILE_YOU_WAIT.md#embeddings))

---
Previous: [E09-07 Safety, privacy and records in operation](../../e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) · Module: [E10 Frameworks and tools](../README.md) · Next: [E10-02 RAG with LangChain](../02-rag-with-langchain/README.md)
