# Lab: RAG with LangChain

**Goal:** Rebuild the E04 pipeline from LangChain's parts, with a typed and checked answer.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`fakechat.py` (a scripted model with LangChain's interface), `embedder.py` (toy embeddings) and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** read the class `Answer` and the text `SYSTEM`: both are sent to the model.
3. **You** implement `split(docs, size, overlap)`: passages with `source`, `id` and `start_index`.
4. **You** implement `build_store(passages, embeddings)` and `build_chain(model)`.
5. **You** implement `ask(question, store, chain, k, min_score)`: five honest outcomes, no invented sources, and no model call without a passage.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `rag.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
