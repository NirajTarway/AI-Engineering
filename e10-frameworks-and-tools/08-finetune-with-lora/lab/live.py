"""Speed of a REAL model server, for one and for several requests at a time. Run: python live.py

    LLM_MODEL     the name your server shows (for example the folder "tuned" that train.py wrote)
    LLM_BASE_URL  default http://localhost:8000/v1  (vLLM and `transformers serve`)
"""
import concurrent.futures
import json
import os
import time
import urllib.request

URL = (os.environ.get("LLM_BASE_URL") or "http://localhost:8000/v1") + "/chat/completions"
TOKENS = 100


def one(n):
    """Ask for a text of TOKENS tokens. Return (seconds, tokens written)."""
    body = {"model": os.environ["LLM_MODEL"], "max_tokens": TOKENS, "temperature": 0,
            "messages": [{"role": "user", "content": f"Write a long story about the number {n}."}]}
    key = os.environ.get("LLM_API_KEY") or "not-needed-locally"
    request = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    start = time.perf_counter()
    with urllib.request.urlopen(request, timeout=300) as reply:
        used = json.load(reply)["usage"]["completion_tokens"]
    return time.perf_counter() - start, used


one(0)  # the first call loads the model: do not measure it
print("at a time   tokens per second   seconds per request")
for together in (1, 4, 8, 16):
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(together) as pool:
        results = list(pool.map(one, range(together * 2)))
    total = time.perf_counter() - start
    print(f"{together:9}   {sum(t for _, t in results) / total:17.0f}   {sum(s for s, _ in results) / len(results):19.1f}")
