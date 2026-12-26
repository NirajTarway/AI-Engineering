# E04-03: RAG in production

> **Learning objectives.** After this lesson you can:
> - Answer with citations, and abstain when the evidence is weak.
> - Drop stale sources before they reach the prompt.
> - Catch citations that point to sources the model was never given.
>
> **Prerequisites:** [E04-02](../02-evaluating-retrieval/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![When should the product say 'I don't know'?](images/picture.png)

Raising the minimum score removes wrong answers, and right ones too. The curve shows the price of every step.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/03-rag-in-production/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A demo answers every question. A product must know when not to. Users trust a cited answer and are harmed by a confident, wrong one. Citations, abstention and freshness are what turn a RAG demo into something a support team can rely on.

## Intuition

A good research assistant says 'according to the 2026 policy, section 4' or 'I could not find that'. Both are useful. The bad assistant invents a section number. You build the first behaviour with three small rules around the model: refuse on weak evidence, drop old sources, and check the citations the model returns.

## Concepts

- **Abstention:** answering `I don't know based on the documents` when no chunk scores above a minimum. The model is not called at all, which also saves money.
- **Citation:** the answer names the chunk ids it used, such as `[policy-4]`.
- **Hallucinated citation:** an id that was not in the context. Detect it by comparing with the ids you sent.
- **Uncited answer:** an answer with no citations. Treat it as unverified.
- **Staleness:** a chunk older than the allowed age. Filter by an `updated` date before building the prompt.

## Walkthrough

Question: `What is the refund window?` Retrieved: `[policy-4] Refunds within 30 days.` (score 0.8), `[faq-2] Shipping is free over 50.` (0.3), `[old-1] Refunds within 14 days.` (0.7, updated 400 days ago).

1. Drop stale: `old-1` goes (max age 365 days).
2. Keep chunks with score at least 0.5: `policy-4` stays; `faq-2` goes.
3. The model replies `30 days [policy-4]`. Citations found: `policy-4` (it was in the context): fine.
4. Another question retrieves nothing above 0.5: the product answers `I don't know based on the documents.` without calling the model.
5. A reply citing `[policy-9]` is flagged: that id was never sent.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Minimum score | Right | Wrong | I don't know | Wrong among the answers given |
| --- | --- | --- | --- | --- |
| 0.0 | 65 | 35 | 0 | 35% |
| 0.3 | 65 | 25 | 10 | 28% |
| 0.4 | 63 | 19 | 19 | 23% |
| 0.5 | 57 | 12 | 31 | 18% |
| 0.6 | 46 | 7 | 47 | 13% |
| 0.7 | 31 | 3 | 65 | 10% |

- At the start you win a lot: many wrong answers go, few right ones. Later every step costs more right answers than it saves.
- "I don't know" is only cheap if the user has another way to get help.
- The right point depends on the price of a wrong answer, not on the curve.

**Where this picture is wrong:** Simulated scores. The lesson's lab uses 0.5; your scores have another scale, so measure your own curve.
<!-- end results -->

## In practice: the citation that did not say so

```mermaid
flowchart TD
  Q["Question"] --> F["Drop stale and forbidden sources"]
  F --> S{"Evidence strong enough?"}
  S -->|no| A["Abstain and offer a next step"]
  S -->|yes| M["Answer with ids"]
  M --> C{"Every cited id was sent?"}
  C -->|no| X["Reject or retry once"]
  C -->|yes| J{"Does the passage support the claim?"}
  J -->|sampled check| O["Show with links"]
```

**A failure worth knowing (illustrative).** An answer says "Refunds take 5 days [policy-4]". The id is real, it was in the prompt, and every check in this lab passes. Policy 4 says the refund *window* is 30 days and mentions no processing time. The citation is genuine and the claim is invented. Measure this separately: split a sample of answers into claims and have a person, or a judge you have validated, mark each claim as *supported* or *not supported* by the cited passage. The share supported is often called **faithfulness** or groundedness.

**Abstaining is a trade.** Raise the minimum score and wrong answers fall while "I don't know" rises, including on questions you could have answered. Plot both on the golden set and choose the point on purpose. A product that abstains on 60% of questions is safe and useless.

**Make "I don't know" helpful.** Say what was searched, link the closest page and offer a person. Log every abstention too: a cluster of them is a list of documents you should write.

**Freshness is a pipeline.** A policy changes at 9:00. When does the index know? Track the delay between an edit and its appearance, and make sure that **deleted** documents leave the index.

**Before you ship, ask:** What share of claims do the sources support? What does the user see when we abstain? How long after an edit is the old answer still served?

## Common mistakes

- Always answering, even with no evidence.
- Old policy documents still in the index.
- Accepting any `[id]` in the answer as proof.
- Showing citations the user cannot open.
- Treating abstention rate as a failure instead of a metric to tune.

<details>
<summary>Optional deep dive</summary>

A cited answer can still be wrong if the cited passage does not support the claim. Checking support needs a judge or a human sample (see E02-03); the cheap checks in this lesson only catch the structural problems.

</details>

## Summary and key takeaways

- Abstain when evidence is weak.
- Filter stale sources first.
- Make the model cite ids and verify them against what you sent.
- Track abstention and uncited rates.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/03-rag-in-production/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: the RAG pipeline](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/05-rag-pipeline) ([being written; read this until then](../../WHILE_YOU_WAIT.md#rag))

**With real tools:** [E10-02 RAG with LangChain](../../e10-frameworks-and-tools/02-rag-with-langchain/README.md)

---
Previous: [E04-02 Evaluating retrieval](../02-evaluating-retrieval/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-04 Agent patterns for products](../04-agent-patterns-for-products/README.md)
