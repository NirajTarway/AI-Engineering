# E01-04: Calling models well

> **Learning objectives.** After this lesson you can:
> - Retry transient failures with backoff and stop after a limit.
> - Ask for structured output and validate it instead of trusting it.
> - Test your code against a fake model so tests are fast, free and repeatable.
>
> **Prerequisites:** [E01-02](../02-foundation-models-for-builders/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How many retries are enough, and what do they cost in waiting?](images/picture.png)

Each extra attempt helps less, and the waiting time doubles. After three or four attempts there is little left to win.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/04-calling-models-well/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Attempts | Success at 5% failures | at 20% | at 50% | Longest wait (first wait 1 s) |
| --- | --- | --- | --- | --- |
| 1 | 95.0% | 80.0% | 50.0% | 0 s |
| 2 | 99.8% | 96.0% | 75.0% | 1 s |
| 3 | 100.0% | 99.2% | 87.5% | 3 s |
| 4 | 100.0% | 99.8% | 93.8% | 7 s |
| 6 | 100.0% | 100.0% | 98.4% | 31 s |

- Three attempts turn 80% into more than 99%, if failures are independent.
- In a real outage they are not independent: every attempt fails, and retries only add load (E09-03).
- The worst case is what the unlucky user feels, not the average.

**Where this picture is wrong:** Independent failures and exact doubling. Real clients add a random part to the wait, so that not everybody comes back at the same moment.
<!-- end results -->

## In practice: the retry storm

```mermaid
sequenceDiagram
  participant App
  participant Model
  App->>Model: request
  Model-->>App: overloaded
  Note over App: wait 1 s plus a random bit
  App->>Model: retry 1
  Model-->>App: overloaded
  Note over App: wait 2 s plus a random bit
  App->>Model: retry 2
  Model-->>App: malformed JSON
  App->>Model: one repair call with the error
  Model-->>App: valid JSON
  Note over App: validate, then use
```

**A failure worth knowing (illustrative).** A provider has a ten-second hiccup. Two thousand clients fail together, all wait exactly one second, and all retry together. The provider falls over again. The fix is **jitter**: add a random part to each wait so the retries spread out. The lab leaves jitter out to stay repeatable; production code should not.

**Count the worst case.** Retries multiply. With 3 retries on the first call and 3 more on the repair call, one user request can become 8 model calls. Set a **deadline** for the whole request as well as a retry limit, or a user waits a minute for an answer they gave up on.

**Timeouts can hide success.** If a call times out, the work may still have been done. Repeating a question is harmless; repeating "send the refund" is not. Anything with a side effect needs an idempotency key (lesson [E04-07](../../e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md)).

**Valid is not the same as true.** `{"label": "negative", "confidence": 0.9}` passes every check in the lab, yet the 0.9 is only text the model wrote. Do not treat a self-reported confidence as a probability until you have compared it with real accuracy.

**Before you ship, ask:** What is the largest number of calls one request can cause? Is there a total deadline? Which errors do we never retry?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/04-calling-models-well/lab.ipynb)

**Say it aloud:** [interview questions for E01](../../study/interview/e01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Exponential backoff and jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: using hosted LLM APIs](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/06-using-hosted-llm-apis) ([being written; read this until then](../../WHILE_YOU_WAIT.md#hosted-apis)) · [Agentic Engineering: M01-05 testing with pytest](https://github.com/NirajTarway/agentic-engineering/tree/main/m01-python/05-testing-with-pytest)

**With real tools:** [E10-09 framework or plain code?](../../e10-frameworks-and-tools/09-framework-or-plain-code/README.md)

---
Previous: [E01-03 Planning an AI product](../03-planning-an-ai-product/README.md) · Module: [E01 Foundations of AI products](../README.md) · Next: [E02-01 Why evaluation is the hard part](../../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md)
