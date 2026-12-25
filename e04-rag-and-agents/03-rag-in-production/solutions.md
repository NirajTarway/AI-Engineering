# E04-03 solutions: RAG in production

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`rag.py`** (also in [solution/rag.py](solution/rag.py))

```python
"""Abstain, cite and verify."""
import re


def drop_stale(chunks, now, max_age_days):
    return [c for c in chunks if now - c["updated"] <= max_age_days]


def cited_ids(text):
    out = []
    for i in re.findall(r"\[([^\[\]\s]+)\]", text):
        if i not in out:
            out.append(i)
    return out


def hallucinated_citations(cited, chunks):
    known = {c["id"] for c in chunks}
    return sorted(i for i in cited if i not in known)


def answer_with_citations(model, question, chunks, min_score=0.5):
    kept = [c for c in chunks if c["score"] >= min_score]
    if not kept:
        return {"answer": "I don't know based on the documents.", "citations": [], "abstained": True, "uncited": False, "bad_citations": []}
    lines = [f"[{c['id']}] {c['text']}" for c in kept]
    prompt = "Answer using only these sources and cite ids like [id].\n" + "\n".join(lines) + f"\nQuestion: {question}"
    text = model.complete(prompt).text
    cites = cited_ids(text)
    return {"answer": text, "citations": cites, "abstained": False, "uncited": not cites, "bad_citations": hallucinated_citations(cites, kept)}
```

## Exercise notes

- **Exercise 1.** Include one grounded question, one with no evidence and one where the model forgets to cite.
- **Exercise 2.** Raising `min_score` above every chunk score gives abstention.
- **Exercise 3.** Count results per flag and divide by the total.
- **Exercise 4.** Pass the message as a parameter with a default.
- **Exercise 5.** Ask the judge `Does the passage support the claim?` with the passage and the sentence, ask for one critique and a yes or no (E02-06), and flag every no. Test the judge first on sentences you have labelled yourself.

**Challenge.** Good answers include out-of-scope questions, questions about newer information than the index holds, and questions where sources conflict.

## Quiz answers

1. It would guess; abstaining is safer and cheaper.
2. A cited id that was not in the context.
3. Old facts can contradict current ones.
4. No; support needs a further check.
5. Abstention, uncited and bad-citation rates.
