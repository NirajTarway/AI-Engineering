# E01-02: Foundation models for builders

> **Learning objectives.** After this lesson you can:
> - Count tokens and keep a prompt inside a context window with room for the answer.
> - Explain what temperature does to the model's choice of next token.
> - Describe why post-training changes how a model behaves, without needing the maths.
>
> **Prerequisites:** [E01-01](../01-from-ml-engineering-to-ai-engineering/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Every product decision you make later (cost, latency, truncation, flaky answers) comes from three facts: a model reads and writes tokens, it has a limited context window, and it picks the next token from a probability distribution. If you only know the model as 'a box that answers', these surprises look like bugs.

## Intuition

Think of the model as an autocomplete with a huge memory of text. It reads a limited number of tokens (the *context window*), then repeatedly picks a next token. Each pick is a roll of weighted dice; **temperature** makes the dice fairer (high) or more loaded (low). The window is a table of fixed size: your instructions, examples, retrieved documents, the user's question *and the answer* must all fit on it.

## Concepts

- **Token:** a piece of text the model reads, often a word or part of one. Costs and limits are counted in tokens. The lab uses a *toy* rule (a word or punctuation mark is one token); real tokenizers differ, so measure with your provider's tokenizer in a real product.
- **Context window:** the maximum tokens for input plus output.
- **Output reserve:** tokens you keep free for the answer. A prompt that fills the window leaves no room to reply.
- **Temperature:** divides the model's raw scores before turning them into probabilities. Low means more repeatable; high means more varied.
- **Softmax:** the function that turns scores into probabilities: `exp(score / T)`, divided by the sum.
- **Post-training:** extra training after the base model (instruction following, preference tuning). It is why a chat model follows instructions and a base model just continues text.

## Walkthrough

You are building a prompt from a system message (20 tokens), three retrieved notes (300 tokens each), and the user question (30 tokens). The window is 1,000 tokens and you want 200 free for the answer.

1. Input budget = 1,000 - 200 = 800.
2. The parts add up to 20 + 900 + 30 = 950: **too big by 150**.
3. **You** decide what to cut: drop the lowest-ranked note (300) and the prompt fits at 650.
4. For temperature, take scores `[2.0, 1.0, 0.0]`. At T=1 the probabilities are about 0.67, 0.24, 0.09. At T=0.5 they sharpen to about 0.87, 0.12, 0.02. Lower T, more repeatable.

The lab builds `fits`, `truncate_to_budget` and `softmax_with_temperature`.

## Common mistakes

- Counting characters or words as tokens and then hitting the limit.
- Forgetting the output reserve.
- Cutting the end of a prompt, where the user's question is, instead of the least important context.
- Assuming temperature 0 guarantees identical answers on every provider and every day.
- Treating a model's confident tone as evidence it is right.

<details>
<summary>Optional deep dive</summary>

Temperature 0 is usually implemented as 'always pick the top token' (greedy), but servers can still return slightly different text because of floating-point ordering and batching. Build tests that tolerate small variation, as in module E02.

</details>

## Summary and key takeaways

- Everything is counted in tokens; leave room for the answer.
- The context window holds the whole prompt plus the answer.
- Temperature reshapes the next-token probabilities; it does not add knowledge.
- Post-training turns a text continuer into an assistant.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Attention Is All You Need (the Transformer paper)](https://arxiv.org/abs/1706.03762)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: temperature, top-k, top-p](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/04-temperature-top-k-top-p) · [AI Odyssey: subword tokenizers](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/02-subword-tokenizers-bpe-wordpiece)

---
Previous: [E01-01 From ML engineering to AI engineering](../../e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) · Module: [E01 Foundations of AI products](../README.md) · Next: [E01-03 Planning an AI product](../../e01-foundations/03-planning-an-ai-product/README.md)
