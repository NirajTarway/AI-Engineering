# E01-02: Foundation models for builders

> **Learning objectives.** After this lesson you can:
> - Count tokens and keep a prompt inside a context window with room for the answer.
> - Explain what temperature does to the model's choice of next token.
> - Describe why post-training changes how a model behaves, without needing the maths.
>
> **Prerequisites:** [E01-01](../01-from-ml-engineering-to-ai-engineering/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does temperature do to the next token?](images/picture.png)

The same three scores at three temperatures. Low temperature nearly always takes the favourite; high temperature gives the others a real chance.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/02-foundation-models-for-builders/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Temperature | Token A | Token B | Token C |
| --- | --- | --- | --- |
| 0.2 | 0.99 | 0.01 | 0.00 |
| 0.5 | 0.87 | 0.12 | 0.02 |
| 1.0 | 0.67 | 0.24 | 0.09 |
| 2.0 | 0.51 | 0.31 | 0.19 |
| 5.0 | 0.40 | 0.33 | 0.27 |

- Temperature never changes the order, only the distances.
- At temperature 1 one answer in three is not the favourite: that is where flaky tests come from (E02-01).
- Low temperature makes answers repeatable, not correct: a wrong favourite stays the favourite.

**Where this picture is wrong:** Three tokens instead of many thousands, and only one step. Over a long answer, small chances add up.
<!-- end results -->

## In practice: the answer that stopped mid-sentence

```mermaid
flowchart LR
  subgraph W["Context window: 1,000 tokens"]
    S["System 20"] --- N["Notes 900"] --- Q["Question 30"] --- R["Reserve for the answer 200"]
  end
  W --> X["Total 1,150: over by 150"]
  X --> Y["Drop the least useful note, never the question"]
```

**A failure worth knowing (illustrative).** A summariser works in testing and returns half a sentence in production. The long documents left only 40 tokens for the answer, so generation hit the limit and stopped. The text looked plausible, so nothing raised an error. Most chat APIs report *why* generation ended (often a `finish_reason` field, with a value such as `length`). Treat "stopped because of length" as a failure and never show it as a finished answer.

**Sampling has more than one knob.** Temperature reshapes the whole distribution. **Top-k** keeps only the k likeliest tokens; **top-p** keeps the smallest set of likeliest tokens whose probabilities add up to at least p. With the probabilities 0.67, 0.24 and 0.09 from the walkthrough, top-p 0.9 keeps the first two (0.67 + 0.24 = 0.91) and the third can never be chosen. Change one knob at a time, or you cannot say which one helped.

**Languages do not cost the same.** Real tokenizers split some languages and code into many more tokens than English. Measure your own traffic with your provider's tokenizer before you promise a limit or a cost.

**Before you ship, ask:** What happens when the input is ten times longer than usual? Do we check why generation stopped? Have we counted tokens for every language we support?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/02-foundation-models-for-builders/lab.ipynb)

**Say it aloud:** [interview questions for E01](../../study/interview/e01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Attention Is All You Need (the Transformer paper)](https://arxiv.org/abs/1706.03762)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: temperature, top-k, top-p](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/04-temperature-top-k-top-p) ([being written; read this until then](../../WHILE_YOU_WAIT.md#sampling)) · [AI Odyssey: subword tokenizers](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/02-subword-tokenizers-bpe-wordpiece) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tokenizers))

---
Previous: [E01-01 From ML engineering to AI engineering](../01-from-ml-engineering-to-ai-engineering/README.md) · Module: [E01 Foundations of AI products](../README.md) · Next: [E01-03 Planning an AI product](../03-planning-an-ai-product/README.md)
