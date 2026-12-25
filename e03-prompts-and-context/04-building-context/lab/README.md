# Lab: Building context

**Goal:** Build the context assembler: dedupe, pack, order, format.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `context.py`. A chunk is `{"id", "text", "score"}`; use `count_tokens` from `fakellm` for sizes.
3. **You** implement `dedupe_chunks(chunks)`: drop chunks whose text is the same after lower-casing and collapsing spaces; keep the first.
4. **You** implement `pack_context(chunks, budget)`: go through chunks from highest score down; add a chunk if the running total stays within `budget`, otherwise skip it and keep going; return the chosen chunks in score order.
5. **You** implement `order_for_attention(chunks)`: given chunks in score order, return them with the best first, the second best last, and the rest between in score order (fewer than three chunks stay as they are).
6. **You** implement `build_prompt(question, chunks, budget)`: dedupe, pack, order, then return the lines `[id] text` (one per chunk) followed by `Question: <question>`.
7. **You** implement `used_fraction(chunks, window)`: tokens of the chunks divided by `window`.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
