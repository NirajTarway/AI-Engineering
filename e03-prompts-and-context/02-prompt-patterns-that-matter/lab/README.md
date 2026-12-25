# Lab: Prompt patterns that matter

**Goal:** Implement the four patterns as small, testable functions.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `patterns.py`.
3. **You** implement `few_shot_prompt(instruction, examples, query)`: the instruction, a blank line, each example as `Input: <x>` and `Output: <y>` lines separated by blank lines, then `Input: <query>` and a final line `Output:`.
4. **You** implement `system_user(system, user)`: a list of two dicts with `role` and `content`.
5. **You** implement `run_chain(model, steps, text)`: each step is a template containing `{input}`; fill it with the current text, call the model, use the reply text as the next input; return the list of every reply.
6. **You** implement `self_consistency(model, prompt, n, temperature=0.7)`: call `n` times; normalise each answer (strip, lower-case); return the most common one; on a tie, the answer seen first.
7. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
