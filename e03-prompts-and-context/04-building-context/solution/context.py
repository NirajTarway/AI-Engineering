"""Assemble context under a token budget."""
from fakellm import count_tokens


def dedupe_chunks(chunks):
    seen, out = set(), []
    for c in chunks:
        key = " ".join(c["text"].lower().split())
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def pack_context(chunks, budget):
    chosen, total = [], 0
    for c in sorted(chunks, key=lambda c: -c["score"]):
        size = count_tokens(c["text"])
        if total + size <= budget:
            chosen.append(c)
            total += size
    return chosen


def order_for_attention(chunks):
    if len(chunks) < 3:
        return list(chunks)
    return [chunks[0]] + list(chunks[2:]) + [chunks[1]]


def build_prompt(question, chunks, budget):
    picked = order_for_attention(pack_context(dedupe_chunks(chunks), budget))
    lines = [f"[{c['id']}] {c['text']}" for c in picked]
    return "\n".join(lines + [f"Question: {question}"])


def used_fraction(chunks, window):
    return sum(count_tokens(c["text"]) for c in chunks) / window
