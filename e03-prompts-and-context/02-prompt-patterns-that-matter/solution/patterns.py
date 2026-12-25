"""Prompt patterns as small functions."""
from collections import Counter


def few_shot_prompt(instruction, examples, query):
    blocks = [f"Input: {x}\nOutput: {y}" for x, y in examples]
    blocks.append(f"Input: {query}\nOutput:")
    return instruction + "\n\n" + "\n\n".join(blocks)


def system_user(system, user):
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def run_chain(model, steps, text):
    replies = []
    for step in steps:
        text = model.complete(step.replace("{input}", text)).text
        replies.append(text)
    return replies


def self_consistency(model, prompt, n, temperature=0.7):
    answers = [model.complete(prompt, temperature=temperature).text.strip().lower() for _ in range(n)]
    counts = Counter(answers)
    best = max(counts.values())
    return next(a for a in answers if counts[a] == best)
