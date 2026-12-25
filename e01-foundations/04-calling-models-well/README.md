# E01-04: Calling models well

> **Learning objectives.** After this lesson you can:
> - Retry transient failures with backoff and stop after a limit.
> - Ask for structured output and validate it instead of trusting it.
> - Test your code against a fake model so tests are fast, free and repeatable.
>
> **Prerequisites:** [E01-02](../02-foundation-models-for-builders/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

A call to a model is a call over a network to a stochastic service. It will time out, return malformed text and sometimes refuse. Code that assumes success works in the demo and fails in week two. The habits here (retry, validate, fake) apply to every later lesson.

## Intuition

Treat the model like a flaky colleague who is often right: ask for an answer in a form you can check, check it, and if the answer is unusable, try again a limited number of times, then fall back. Never let free text flow straight into code that acts.

## Concepts

- **Transient error:** a failure that may disappear on retry (overload, timeout). A permanent error (bad request) will not, so do not retry it.
- **Backoff:** wait longer between retries (for example 1, 2, 4 seconds) so you do not hammer a struggling service.
- **Retry limit:** a maximum number of attempts; after that, raise or fall back.
- **Structured output:** ask for JSON with named fields, then **validate**: parse, check required keys and types.
- **Repair:** one extra attempt that sends the bad output back with the error, asking for a fix.
- **Fake model:** a deterministic stand-in so tests do not need the network or luck.

## Walkthrough

The model overloads twice, then answers.

1. Attempt 1 raises `TransientError`: wait 1 (virtual) second.
2. Attempt 2 raises again: wait 2 seconds.
3. Attempt 3 returns text: `{"label": "negative", "confidence": 0.9}`.
4. **You** parse it, check that `label` is one of the allowed labels and `confidence` is a number between 0 and 1, and only then use it.
5. If parsing fails, you make *one* repair call that includes the error, then give up with a clear exception.

In the lab, waiting is recorded in a list instead of really sleeping, so the check runs instantly.

## Common mistakes

- Retrying forever.
- Retrying errors that cannot succeed.
- Waiting the same time between retries.
- Using `json.loads` and trusting the keys.
- Testing against the real model, so tests are slow, costly and sometimes red for no reason of yours.

<details>
<summary>Optional deep dive</summary>

Many providers offer constrained decoding or a JSON mode that makes valid syntax more likely. It does not make the *content* right, so validation stays.

</details>

## Summary and key takeaways

- Retry only transient errors, with backoff and a limit.
- Validate structured output; repair at most once.
- Inject the sleep function and the model so tests are instant.
- Fail loudly and early when output is unusable.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Exponential backoff and jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: using hosted LLM APIs](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/06-using-hosted-llm-apis) · [Agentic Engineering: M01-05 testing with pytest](https://github.com/NirajTarway/agentic-engineering/tree/main/m01-python/05-testing-with-pytest)

---
Previous: [E01-03 Planning an AI product](../../e01-foundations/03-planning-an-ai-product/README.md) · Module: [E01 Foundations of AI products](../README.md) · Next: [E02-01 Why evaluation is the hard part](../../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md)
