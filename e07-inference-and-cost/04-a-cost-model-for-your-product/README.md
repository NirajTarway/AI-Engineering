# E07-04: A cost model for your product

> **Learning objectives.** After this lesson you can:
> - Compute the cost of a request from token counts and per-million-token prices you supply.
> - Project monthly cost with a cache and a router.
> - Compute the cost per success and the break-even of an optimisation.
>
> **Prerequisites:** [E07-03](../03-caching-exact-and-semantic/README.md), [E01-03](../../e01-foundations/03-planning-an-ai-product/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does a successful answer cost?](images/picture.png)

The small model is cheap, but its failures cost too. As soon as every failure means extra work, the cheapest call is not the cheapest answer.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/04-a-cost-model-for-your-product/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

'It is cheap per call' is not a plan. Usage grows, prompts grow and retries multiply. A cost model turns the question 'can we afford this?' into arithmetic you can update. This course quotes no prices: you supply your provider's current numbers, and the lab's examples are made up.

## Intuition

Cost per request is tokens times price. Monthly cost multiplies that by traffic and subtracts what caching saves. But what the business cares about is the cost of a **successful** answer: if only 80% of answers are good, each good one costs a quarter more.

## Concepts

- **Price per million tokens:** you provide input and output prices. (Lab examples use made-up values such as 3 and 15 units.)
- **Request cost:** `(input_tokens * price_in + output_tokens * price_out) / 1e6`.
- **Monthly cost:** `requests * (1 - cache_hit_rate) * request_cost`.
- **Cost per success:** `cost_per_request / success_rate`; undefined (None) at 0% success.
- **Routing:** send easy requests to a cheaper model: `share_small * small_cost + (1 - share_small) * large_cost`.
- **Break-even hit rate:** a cache that costs `c` per request to run pays for itself when `hit_rate * request_cost >= c`, so `hit_rate = c / request_cost` (not possible if above 1).
- **Savings:** `(before - after) / before` as a fraction.

## Walkthrough

Made-up prices: input 3, output 15 per million tokens. A request has 1,000 input and 500 output tokens.

1. Request cost = `(1000*3 + 500*15) / 1e6 = 0.0105`.
2. 100,000 requests a month with a 30% cache hit rate: `100000 * 0.7 * 0.0105 = 735`.
3. If 80% of answers are successful, cost per success = `0.0105 / 0.8 = 0.013125`.
4. A router sends 60% of requests to a model costing 0.002 and 40% to one costing 0.0105: average = `0.6*0.002 + 0.4*0.0105 = 0.0054`; saving versus all-large: `(0.0105 - 0.0054)/0.0105 = 48.6%`.
5. A cache that costs 0.001 per request to run needs a hit rate of at least `0.001/0.0105 = 9.5%`.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Sent to the small model | Only the calls | Plus 0.05 per wrong answer |
| --- | --- | --- |
| 0% | 0.0114 | 0.0158 |
| 30% | 0.0093 | 0.0179 |
| 60% | 0.0069 | 0.0203 |
| 100% | 0.0029 | 0.0243 |

- Without follow-up costs the small model wins easily, although it fails more often.
- With follow-up costs the line turns around: most of the money is spent after the call.
- So put the cost of a failure into the model before you optimise tokens.

**Where this picture is wrong:** Invented costs. The share sent to the small model is random here; a good router keeps the hard questions away from it (E08-01).
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is the share of requests for the small model, the other is the price of a wrong answer, upwards the cost of one right answer. The orange line marks the cheapest share for every price. Follow it from price 0 upwards: where does it jump?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/04-a-cost-model-for-your-product/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

With a random split, the cheapest choice is all or nothing. While wrong answers are nearly free, send everything to the small model. Above a certain price of a wrong answer, send nothing. Nothing in between is ever the cheapest.

**What this view hides:** A random split is the weakest router. One that recognises hard questions makes the middle worth it (E08-01).

</details>
<!-- end 3d -->

## In practice: the cheap model that cost more

```mermaid
flowchart LR
  T["Tokens per call"] --> C["Cost per call"]
  C --> R["times calls per request: steps, retries, judge"]
  R --> S["divided by success rate"]
  S --> H["plus the cost of fixing failures"]
  H --> V["Cost per solved problem"]
```

**A failure worth knowing (illustrative, made-up numbers).** A team moves to a model that costs 0.002 per request instead of 0.010. Success falls from 90% to 70%. Cost per success still looks better: `0.002 / 0.7 = 0.0029` against `0.010 / 0.9 = 0.0111`. But each failure goes to a person at a cost of 2.00. The real totals per request are `0.002 + 0.3 * 2 = 0.602` against `0.010 + 0.1 * 2 = 0.210`. The "cheap" model is almost three times as expensive. **Put the price of a failure in the formula.**

**One request is many calls.** An agent sends its whole history again at every step. If each step adds 500 tokens to a 1,000-token start, five steps read `1,000 + 1,500 + 2,000 + 2,500 + 3,000 = 10,000` input tokens, not 5,000. Long conversations grow the same way.

**Averages hide the heavy users.** Look at cost by customer and by feature. Often a small share of requests carries much of the cost, and one limit or one fix pays for the project.

**Put a limit in the code.** A monthly report finds a runaway loop after 30 days. A budget per request, per user and per day stops it in minutes. Decide in advance what happens at the limit: a smaller model, a shorter answer or a polite stop.

**Before you ship, ask:** What does one *failure* cost us? How many model calls does one request make at the 95th percentile? What stops a loop at 3 a.m.?

## Common mistakes

- Quoting a price from memory in a plan.
- Ignoring retries, long prompts and chains.
- Optimising cost per request while success falls.
- Forgetting that output tokens usually cost more than input tokens.
- A model with no growth assumption.

<details>
<summary>Optional deep dive</summary>

Add a column for each part of the product (retrieval, generation, judge, retries) so you can see where money goes. Optimise the largest row first.

</details>

## Summary and key takeaways

- Cost is tokens times price; you supply the prices.
- Cache and routing change the average.
- Judge cost per success, not per request.
- Update the model with real usage.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/04-a-cost-model-for-your-product/lab.ipynb)

**Say it aloud:** [interview questions for E07](../../study/interview/e07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176)

See also: [AI Odyssey: using hosted LLM APIs](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/06-using-hosted-llm-apis) ([being written; read this until then](../../WHILE_YOU_WAIT.md#hosted-apis)) · [Agentic Engineering: M08-02 cost](https://github.com/NirajTarway/agentic-engineering/tree/main/m08-risk/02-cost)

---
Previous: [E07-03 Caching: exact and semantic](../03-caching-exact-and-semantic/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E08-01 The gateway: guards, routing and fallback](../../e08-architecture-and-feedback/01-the-gateway/README.md)
