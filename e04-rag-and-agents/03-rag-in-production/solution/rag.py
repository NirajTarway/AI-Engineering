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
