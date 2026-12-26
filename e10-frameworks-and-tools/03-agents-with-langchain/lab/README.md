# Lab: Agents with LangChain

**Goal:** Build a support agent that can look up orders and, after approval, pay refunds.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

`shop.py`, `fakechat.py` and `realmodel.py` are given; **do not edit them**.

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `own_order` and `on_tool_error`: one message for both kinds of "no", and no hiding of real bugs.
3. **You** implement the tools `order_status` and `refund`. The customer comes from `runtime.context`.
4. **You** implement `build_agent(model, max_tool_calls)`: both tools and four pieces of middleware.
5. **You** implement `report`, `ask` and `decide`: what your program does with a run that waits.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `agent.py`.

## Try it live (optional)

`python live.py` runs your finished code with a real model: one on your own computer (free) or a hosted one (may cost money; set a spending limit first). Set `LLM_MODEL`, and `LLM_BASE_URL` if it is not Ollama; [live/README.md](../../../live/README.md) explains both. It is not scored. Never write a real key into a file.
