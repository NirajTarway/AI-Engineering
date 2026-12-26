# E09-03: Capacity, rate limits and overload

> **Learning objectives.** After this lesson you can:
> - Estimate how many requests are in progress at once and how many copies you need.
> - Respect a provider's limits and share them fairly between customers.
> - Refuse work early when overloaded, and retry without making things worse.
>
> **Prerequisites:** [E09-01](../01-from-code-to-a-running-service/README.md), [E07-01](../../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md), [E01-04](../../e01-foundations/04-calling-models-well/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Why does everything get slow at 90%?](images/picture.png)

Waiting time stays invisible for a long time and then explodes. Several copies behind one queue move the explosion to the right, but do not remove it.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/03-capacity-and-overload/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A web page answers in 50 ms; a model answers in 5 seconds. The same traffic therefore keeps a hundred times more requests open. Add a provider that allows only so many tokens per minute, and a product that worked in the demo falls over on its first good day.

## Intuition

A small café with slow, excellent coffee. How full it gets depends on how many people arrive **and** how long each one stays. When the queue reaches the street, a sign "30 minutes from here" is kinder than letting everyone wait for a cup they will leave without.

## Concepts

- **Little's law:** requests in progress = arrival rate x time each one takes. It holds for averages in any stable system.
- **Copies needed:** in progress / (what one copy can hold x a target below 100%), rounded up. Here the target is `0.7`: the rest absorbs bursts and one failing copy.
- **Token bucket:** a bucket fills at `rate` per second up to `burst`. A request takes its cost out, or is refused. It allows short bursts and enforces the average. Count **tokens**, not only requests, because providers limit both.
- **Fair share:** one bucket per customer, so that one script cannot use up everybody's limit.
- **Load shedding:** refuse at the door if the expected wait is longer than the user will stay. A fast "please try later" beats a slow failure.
- **Backoff with jitter:** wait a random time up to a limit that doubles with each attempt. Without the randomness all clients come back in the same moment.
- **Retry amplification:** if a call fails with probability `f` and you retry up to `r` times, you send `1 + f + f² + … + f^r` calls per request.

## Walkthrough

The product gets 4 requests per second and an answer takes 5 seconds.

1. In progress: `4 x 5 = 20`.
2. One copy holds 8 requests. With a target of 0.7 it should carry 5.6. `20 / 5.6 = 3.57`, so 4 copies.
3. The provider slows down to 15 seconds per answer. The traffic is the same, but now 60 requests are in progress and you need 11 copies. **Slowness alone creates load.**
4. The queue holds 40 requests and you finish 4 per second. A new request would wait `41 / 4 = 10.25` seconds. The limit is 10: refuse it now.
5. In a full outage (`f = 1`) with 3 retries, every request becomes 4 calls. If your client library, your gateway and your job runner each do that, it becomes `4 x 4 x 4 = 64`.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Load | 1 place, simulated | 1 place, formula | 8 places, simulated |
| --- | --- | --- | --- |
| 50% | 5.2 s | 5.0 s | 0.08 s |
| 70% | 11.9 s | 11.7 s | 0.58 s |
| 80% | 20.0 s | 20.0 s | 1.43 s |
| 90% | 43.7 s | 45.0 s | 4.18 s |

- With 8 places the wait is short up to 80% and then climbs steeply: that is why the target is 70% and not 95%.
- Many places behind one queue are much better than many separate queues.
- At 100% there is no stable state: the queue only grows, so refuse early.

**Where this picture is wrong:** Random arrivals and answer times (a standard queue model). Real traffic comes in bursts, which makes it worse.
<!-- end results -->

<!-- 3d: made by tools/build_playgrounds.py -->
## In 3D

[![A still image of the 3D view](images/view3d.png)](playground.ipynb)

One axis is how busy the places are, the other is how many places share one queue, upwards the average waiting time. Turn the view until you look along the load: where does the ground stop being flat?

**Turn it yourself:** the last part of [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/03-capacity-and-overload/playground.ipynb) or of [playground.ipynb](playground.ipynb). This page can show only a still image.

<details><summary>What there is to see</summary>

The ground is flat for a long time and then becomes a wall. More places move the wall to the right, but it is still there: with 16 places that are 95% busy, a 5-second answer waits another 5 seconds. Slower answers make the same wall higher.

**What this view hides:** It is an average. The unlucky requests wait much longer (E07-01). And the formula assumes steady random traffic, not a rush. The view is cut off at 100 seconds. It uses a formula; the simulation above comes close to it.

</details>
<!-- end 3d -->

## In practice: the retries that kept the outage alive

```mermaid
flowchart LR
  R["Request"] --> F{"Customer within its share?"}
  F -->|no| L["429: try later, with a time"]
  F -->|yes| Q{"Expected wait acceptable?"}
  Q -->|no| D["503 at once, or a simpler answer"]
  Q -->|yes| M["Call the model"]
  M -->|temporary error| B["Wait: backoff with jitter"]
  B --> M
  M -->|success| A["Answer"]
```

**A failure worth knowing (illustrative).** The provider has trouble for two minutes. Every request is retried three times by the client library, and the gateway, which nobody remembered, retries three times as well. When the provider returns, it meets sixteen times the usual traffic and fails again. The two-minute problem lasts an hour. **Retry in one place only**, cap the total time, and stop retrying altogether while most calls fail (a circuit breaker does this).

**Average numbers hide the morning.** Little's law uses averages. If half of a day's traffic comes in two hours, plan for those two hours. Measure the arrival rate per minute, not per day.

**Decide what to drop before you must.** Under pressure, not all work is equal. A person waiting comes before a nightly summary. Move work that can wait into a queue with its own, smaller limit, and prefer a cheaper mode (a smaller model, a shorter answer, a cached one) over an error page.

**Long answers hold everything.** Limit the length of the output. Stream the answer so that waiting feels shorter, and stop generating when the user closes the page: many products pay for answers nobody reads.

**Test it before the users do.** Send twice the expected peak to a test system with a **fake** model that has realistic delays. That costs nothing and finds the smallest limit in *your* part. Then check the provider's limits for your account; ask for more early, because raising them can take time.

**Before you ship, ask:** What is the first thing to break at twice today's traffic? Where are all the places that retry? What does a refused user see?

## Common mistakes

- Planning with requests per day.
- Limiting requests but not tokens.
- Retries in several layers.
- An endless queue: everyone waits and nobody is served in time.
- Planning for 100% use, with no room for a burst or a lost copy.

<details>
<summary>Optional deep dive</summary>

As use approaches 100%, waiting time does not grow in a straight line, it explodes: in the simplest queue model the average time in the system is the service time divided by (1 - utilisation). At 70% that is about 3.3 times the service time, at 90% ten times. Real systems with many parallel workers behave better than this model, but the shape is the same.

</details>

## Summary and key takeaways

- In progress = rate x time. Slow answers need more room.
- Token buckets per customer keep limits fair.
- Refuse early rather than fail late.
- Retry in one place, with backoff and jitter.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/03-capacity-and-overload/lab.ipynb)

**Say it aloud:** [interview questions for E09](../../study/interview/e09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [Google SRE Book: Handling Overload](https://sre.google/sre-book/handling-overload/)
- [Google SRE Book: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)
- [Amazon Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

See also: [E08-01 The gateway](../../e08-architecture-and-feedback/01-the-gateway/README.md) · [E07-04 A cost model](../../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md)

---
Previous: [E09-02 Safe rollouts: shadow, canary, rollback](../02-safe-rollouts/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [E09-04 SLOs, alerts and error budgets](../04-slos-alerts-and-error-budgets/README.md)
