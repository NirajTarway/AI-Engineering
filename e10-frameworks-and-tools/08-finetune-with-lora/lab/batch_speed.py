"""Why servers put requests into batches: measured on YOUR graphics card. Do not edit; read it.

    python batch_speed.py [model folder]     (needs requirements-train.txt; default: tuned)
"""
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

TOKENS = 100
name = sys.argv[1] if len(sys.argv) > 1 else "tuned"
tok = AutoTokenizer.from_pretrained(name)
tok.padding_side = "left"
kind = torch.bfloat16 if torch.cuda.is_available() else torch.float32
model = AutoModelForCausalLM.from_pretrained(name, dtype=kind, device_map="auto", use_kernels=False).eval()


def write(together):
    """Write TOKENS tokens for each of `together` prompts at once. Return the seconds."""
    batch = tok([f"A long story about the number {n}:" for n in range(together)], return_tensors="pt", padding=True).to(model.device)
    start = time.perf_counter()
    with torch.no_grad():
        model.generate(**batch, min_new_tokens=TOKENS, max_new_tokens=TOKENS, do_sample=False, temperature=None, top_p=None, top_k=None, pad_token_id=tok.pad_token_id)
    return time.perf_counter() - start


write(1)  # the first run is always slower: do not measure it
print("requests at once   tokens per second   seconds until all are done")
for together in (1, 4, 8, 16):
    seconds = min(write(together) for _ in range(3))
    print(f"{together:16}   {together * TOKENS / seconds:17.0f}   {seconds:26.1f}")
