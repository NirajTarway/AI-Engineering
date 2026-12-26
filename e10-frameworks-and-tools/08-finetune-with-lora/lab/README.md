# Lab: Fine-tune with LoRA and serve it

**Goal:** Build a LoRA layer and the parts of a training run that fail silently.

## Setup

Use a virtual environment of its own for this module, so that its packages do not change your other projects:

```bash
cd lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python check.py                  # the scorecard; it starts red on purpose
```

No download of a model and no graphics card: the checks use a tiny random model. To save space, install PyTorch for the CPU first: `pip install torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu`. `train.py`, `batch_speed.py` and `live.py` are given for the real run (`pip install -r requirements-train.txt`).

The versions in `requirements.txt` are the ones we tested. No key and no money are needed for the checks.

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** implement `LoRALinear`: `__init__`, `forward` and `merged`.
3. **You** implement `count_parameters(model)` and `add_lora(model, rank, targets)` with the PEFT library.
4. **You** implement `build_example(prompt_ids, answer_ids, eos_id)`: the label mask.
5. **You** implement `split(examples, test_share)` without leaks, and `decide(before, after)`.
6. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0. Your work goes into `lora.py`.

## The real run (optional)

`pip install -r requirements-train.txt`, then `python train.py` (a graphics card with 6 GB or more, or a free one in Colab with [finetune.ipynb](../finetune.ipynb)). It writes the merged model to `tuned/`. Then try `python batch_speed.py`, or serve the folder and run `live.py`.
