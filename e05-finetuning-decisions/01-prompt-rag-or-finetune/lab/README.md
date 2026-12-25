# Lab: Prompt, RAG or finetune?

**Goal:** Encode the decision rules and have them explain themselves.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `decide.py`. A situation is a dict with `baseline`, `target`, `knowledge_changes` (bool), `examples` (int), `needs_format_or_style` (bool) and `cost_pressure` (bool).
3. **You** implement `recommend(s)` returning `(choice, reason)` with `choice` one of `prompt`, `rag`, `finetune`, applying the rules **in this order**: baseline at or above target gives `prompt` (reason mentions `target`); knowledge changes gives `rag`; fewer than `MIN_EXAMPLES` examples gives `prompt` (reason mentions `examples`); needs format/style or cost pressure gives `finetune`; otherwise `prompt`.
4. **You** implement `finetune_prerequisites(s)`: the list of missing things for a finetune, from `["baseline measured", "enough examples", "a reason prompting cannot meet"]`: the first is missing when `baseline` is `None`; the second when `examples < MIN_EXAMPLES`; the third when neither `needs_format_or_style` nor `cost_pressure` is set.
5. **You** implement `next_step(choice)`: return the text in `NEXT` for the choice (raise `KeyError` for an unknown one).
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
