# Lab: Your own MCP server

**Goal:** Write a read-only MCP server for a small shop, and a client that notices changed tools.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`make_shop.py` (data), `serve.py` (starts your server), `fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `safe_document(folder, name)` in `server.py`: no way out of the `docs` folder.
3. **You** implement `read_orders(folder, customer, limit)`: read-only, a parameter instead of glued text, at most 20 rows.
4. **You** implement `build_server(folder)`: three tools, a resource and a prompt. Write docstrings for a model that has never seen your shop.
5. **You** implement `fingerprint`, `approve` and `allowed_tools` in `client.py`.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `server.py` and `client.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
