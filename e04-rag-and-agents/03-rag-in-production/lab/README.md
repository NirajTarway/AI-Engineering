# Lab: RAG in production

**Goal:** Wrap a model call with abstention, freshness and citation checks.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `rag.py`. A chunk is `{"id", "text", "score", "updated"}` where `updated` is a day number.
3. **You** implement `drop_stale(chunks, now, max_age_days)`: keep chunks with `now - updated <= max_age_days`.
4. **You** implement `cited_ids(text)`: the ids written as `[id]` in the text, in order, without duplicates.
5. **You** implement `hallucinated_citations(cited, chunks)`: the cited ids that are not ids of `chunks`, sorted.
6. **You** implement `answer_with_citations(model, question, chunks, min_score=0.5)`: keep chunks with `score >= min_score`; if none remain, return `{"answer": "I don't know based on the documents.", "citations": [], "abstained": True, "uncited": False, "bad_citations": []}` **without calling the model**; otherwise build a prompt with one `[id] text` line per kept chunk and the question, call the model, and return a dict with `answer`, `citations` (from `cited_ids`), `abstained` `False`, `uncited` (`True` when there are no citations) and `bad_citations` (from `hallucinated_citations`).
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
