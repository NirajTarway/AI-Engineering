# E08-01: The gateway: guards, routing and fallback

> **Learning objectives.** After this lesson you can:
> - Place input and output guards around a model call.
> - Route requests between a small and a large model by simple rules.
> - Fall back to another model when one fails, and fail politely when both do.
>
> **Prerequisites:** [E03-03](../../e03-prompts-and-context/03-defending-your-prompts/README.md), [E07-04](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What do you win with a router?](images/picture.png)

A router that recognises hard questions beats a random split at every price. If its signal is worthless, it falls back onto the straight line.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/01-the-gateway/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Calling a model straight from application code spreads rules everywhere: where is length checked, who retries, what happens when the provider is down? A gateway is one place where every request passes, so guards, routing, fallback and logging are written once and tested once.

## Intuition

Think of a front desk. Everyone arrives there. The desk turns away empty or oversized requests, sends simple ones to the quick clerk and hard ones to the expert, covers when one clerk is out, and checks what leaves the building. The rest of the product talks only to the desk.

## Concepts

- **Gateway:** one component that every model call goes through.
- **Input guard:** reject empty, too-long or suspicious requests *before* spending money.
- **Router:** choose a model per request: here the large model for long prompts or prompts containing hard terms, otherwise the small one.
- **Fallback:** if the chosen model raises a model error, try the other; if both fail, return a polite error and mark it.
- **Output guard:** block answers that contain secrets (here fake `sk-...` keys).
- **Result record:** the gateway returns a dict saying what it did (route, answer, blocked, reason, fell back, error) so tests and logs can see it.

## Walkthrough

Small model is cheap and fast, large is stronger. Limits: 200 tokens.

1. `Where is my parcel?`: short, no hard terms: route **small**.
2. A 90-word contract question: long, and mentions `contract`: route **large**.
3. The large model is overloaded (raises `TransientError`): the gateway falls back to **small**, and the result says `fell_back: True`.
4. An empty request is blocked with reason `empty`; no model is called.
5. The model's answer contains a fake key `sk-FAKE-abc12345`: the output guard replaces the answer with `[blocked]`.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Sent to the small model | Random split | Signal 0.3 | Signal 0.5 | Perfect signal |
| --- | --- | --- | --- | --- |
| 25% | 85.4% | 87.3% | 88.9% | 90.4% |
| 50% | 78.8% | 80.7% | 83.3% | 85.5% |
| 75% | 72.2% | 74.2% | 75.8% | 77.3% |
| 100% | 65.7% | 65.7% | 65.7% | 65.7% |

- Compare a router with the random split at the same cost, not with "everything to the large model".
- The first requests you move are the easy ones and cost almost no quality; the last ones cost a lot.
- The signal can be simple (length, a word list): what counts is how well it separates easy from hard.

**Where this picture is wrong:** Simulated difficulty. The small model fails on hard questions, the large one much less.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is the share of requests for the small model, the other is how well the router recognises hard questions, upwards the right answers. The orange sheet is the quality you need. Look from above: how does the part above the sheet grow with a better signal?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/01-the-gateway/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

A better signal is worth money: at the same quality you may send more to the small model. At both ends the signal does not matter, because there is nothing left to decide.

**What this view hides:** The signal itself has a price: a router needs time, and somebody has to test it.

</details>
<!-- end 3d -->

## In practice: the fallback nobody noticed

```mermaid
flowchart LR
  U["Request"] --> G["Input guard"]
  G -->|blocked| B["Reason logged"]
  G --> R{"Router"}
  R --> S["Small model"]
  R --> L["Large model"]
  S -. "on error" .-> L
  L -. "on error" .-> S
  S & L --> O["Output guard"] --> A["Answer and a record of what happened"]
```

**A failure worth knowing (illustrative).** The large model's key expires on a Friday. Every request falls back to the small model, answers keep flowing, and no error reaches a user. Quality on contract questions drops, and it takes nine days to find out why. The fallback worked; the *alarm* was missing. Count fallbacks as a rate, and page someone when it leaves its normal range.

**Rules match more than you think.** The lab's router looks for `legal` anywhere in the text, so `illegal parking` goes to the expensive model, and `contract` also matches `contractor`. Match whole words, and check what the router really does: sample 50 requests per route and read them.

**Evaluate the router as a classifier.** It makes two kinds of mistake with different prices. Easy requests sent to the large model waste money. Hard requests sent to the small one lose quality. Measure both on labelled requests, and compare with the simplest alternative, which is sending everything to one model.

**Stop calling a service that is down.** If the provider has failed 20 times in a row, trying again on each request only makes users wait. A **circuit breaker** stops calling for a minute, then lets a single test request through.

**A gateway is a single point of failure.** Everything passes through it, so keep it small, run more than one copy, and decide whether a broken guard should block requests or let them pass. For safety checks the answer is usually to block.

**Before you ship, ask:** What is the normal fallback rate, and who is told when it changes? What do 50 real requests per route look like? If a guard crashes, what happens?

## Common mistakes

- Guards scattered through the application.
- Routing by a rule nobody evaluates: check that the small model is good enough on what it gets.
- Falling back silently, so a quality drop goes unseen.
- Blocking without logging a reason.
- A fallback that retries the failing model forever.

<details>
<summary>Optional deep dive</summary>

Real gateways add rate limits, per-user budgets, caching (E07-03), logging (next lesson) and secret management. Keep each as a small, separately tested step in the same pipeline.

</details>

## Summary and key takeaways

- One gateway for every model call.
- Guard before spending, route by simple tested rules, fall back, guard the output.
- Return a record of what happened.
- Log every fallback and block.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e08-architecture-and-feedback/01-the-gateway/lab.ipynb)

**Say it aloud:** [interview questions for E08](../../study/interview/e08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

See also: [AI Odyssey: AI safety, guardrails and responsible AI](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/07-ai-safety-guardrails-responsible) ([being written; read this until then](../../WHILE_YOU_WAIT.md#ai-safety-and-guardrails)) · [AI Odyssey: agent frameworks and MCP](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp) ([being written; read this until then](../../WHILE_YOU_WAIT.md#mcp))

---
Previous: [E07-04 A cost model for your product](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-02 Observability for LLM apps](../02-observability-for-llm-apps/README.md)
