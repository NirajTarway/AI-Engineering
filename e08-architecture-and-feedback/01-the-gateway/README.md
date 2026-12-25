# E08-01: The gateway: guards, routing and fallback

> **Learning objectives.** After this lesson you can:
> - Place input and output guards around a model call.
> - Route requests between a small and a large model by simple rules.
> - Fall back to another model when one fails, and fail politely when both do.
>
> **Prerequisites:** [E03-03](../../e03-prompts-and-context/03-defending-your-prompts/README.md), [E07-04](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md). · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

See also: [AI Odyssey: AI safety, guardrails and responsible AI](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/07-ai-safety-guardrails-responsible) · [AI Odyssey: agent frameworks and MCP](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp)

---
Previous: [E07-04 A cost model for your product](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) · Module: [E08 Architecture and feedback](../README.md) · Next: [E08-02 Observability for LLM apps](../../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md)
