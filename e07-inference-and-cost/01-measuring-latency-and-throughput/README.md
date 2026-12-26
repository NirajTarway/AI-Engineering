# E07-01: Measuring latency and throughput

> **Learning objectives.** After this lesson you can:
> - Report latency as percentiles, not averages.
> - Compute time to first token, tokens per second and request throughput.
> - Check a service-level objective (SLO) against measurements.
>
> **Prerequisites:** [E01-04](../../e01-foundations/04-calling-models-well/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Who feels the average?](images/picture.png)

5% of requests are six times slower. The median does not notice, the average rises by a quarter, and the p95 doubles.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/01-measuring-latency-and-throughput/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Users do not feel the average. They feel the slow one in twenty. A model that answers in 1 second on average and 12 seconds one time in twenty feels broken. Percentiles show the tail, and streaming makes the first token matter more than the last.

## Intuition

Lay 100 request times in order. The 50th is the median (typical). The 95th is the time that 95 of 100 requests beat. The slowest few set how the product feels on bad days. For text that streams, users start reading at the first token, so time to first token (TTFT) is the wait they notice; tokens per second sets how fast the rest arrives.

## Concepts

- **Percentile (nearest-rank):** with `n` sorted values, p percent is the value at rank `ceil(p * n / 100)` (counting from 1).
- **p50, p95, p99:** median and tail percentiles.
- **TTFT:** time from sending the request to the first token arriving.
- **Decode speed:** `output_tokens / ((total_ms - ttft_ms) / 1000)` tokens per second.
- **Request latency (simple model):** `ttft + tokens * per_token_ms`.
- **Throughput:** requests per second the system completes.
- **SLO:** a promise like 'p95 under 3,000 ms'. You meet it when the measured percentile is at or under the limit.

## Walkthrough

Ten measured latencies (ms): 900, 950, 1000, 1000, 1100, 1150, 1200, 1300, 1400, 9000.

1. Mean = 1,900: looks fine.
2. p50 (rank 5) = 1,100: typical.
3. p95 (rank ceil(9.5) = 10) = 9,000: the tail.
4. SLO 'p95 <= 3,000 ms' fails, though the mean says 1.9 s.
5. A streamed answer with TTFT 400 ms and 200 tokens in 4,400 ms total decodes at `200 / 4.0 = 50` tokens per second.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Slow requests | Mean (ms) | p50 | p95 | p99 | Pages with 10 calls that hit a slow one |
| --- | --- | --- | --- | --- | --- |
| 0% | 929 | 900 | 1,360 | 1,614 | 0% |
| 2% | 1,024 | 905 | 1,443 | 5,542 | 18% |
| 5% | 1,163 | 916 | 2,821 | 6,714 | 40% |
| 10% | 1,388 | 933 | 5,359 | 7,445 | 65% |

- The mean describes nobody here: most users are faster, the unlucky ones far slower.
- p95 jumps as soon as the slow share reaches 5%: a percentile sees only what lies on its side of the line.
- A page that makes 10 calls is slow for four users in ten, if 5% of calls are slow.

**Where this picture is wrong:** Simulated times in two groups. Real tails are often longer and come in bursts.
<!-- end results -->

## In practice: the dashboard that said everything was fine

```mermaid
flowchart LR
  A["Request sent"] --> B["Queue"] --> C["Prompt read"] --> D["First token"] --> E["More tokens"] --> F["Done"]
  A -. "time to first token" .-> D
  D -. "decode time" .-> F
  A -. "total latency" .-> F
```

**A failure worth knowing (illustrative).** The model's p95 is 2 seconds and users complain about 10. The timer sat around the model call only. Each answer needed a rewrite, a retrieval, a model call and a judge, one after another, plus a queue at busy times. Measure from the user's click to the first useful word, and time each part inside that.

**Tails add up.** If one page needs 5 independent calls and each is slow 5% of the time, the chance that at least one is slow is `1 - 0.95 ** 5 = 23%`. A rare problem per call becomes a common problem per page. Run calls in parallel where you can, and set a deadline for optional ones.

**Small samples cannot see the tail.** With 10 measurements, nearest-rank p95 *is* the maximum, as the walkthrough shows. For p99 to mean anything you need several hundred requests. Averaging the p95 of ten servers does not give the overall p95 either; combine the raw values.

**Four ways to feel faster.** Stream the answer. Ask for shorter answers, since output tokens dominate the time. Do independent work in parallel. Show real progress ("searching 3 policies"), because a wait that explains itself feels shorter.

**Streaming has a cost.** Once words are on the screen you cannot unsay them. An output guard must check pieces as they arrive or hold back a short buffer.

**Before you ship, ask:** Where does the timer start and stop? How many samples are behind that p99? What does the user see during the first second?

## Common mistakes

- Reporting only the mean.
- Measuring on a quiet laptop and promising the number to users.
- Ignoring TTFT for streamed answers.
- Too few samples for p99.
- Mixing cached and uncached requests in one number.

<details>
<summary>Optional deep dive</summary>

Tail latency comes from queues, cold starts, long outputs and retries. Look at percentiles per request type and per output length, since long answers are slow by design.

</details>

## Summary and key takeaways

- Use percentiles, not means.
- TTFT and decode speed describe streaming.
- State an SLO as a percentile and a limit.
- Separate cached from uncached traffic.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e07-inference-and-cost/01-measuring-latency-and-throughput/lab.ipynb)

**Say it aloud:** [interview questions for E07](../../study/interview/e07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [The Tail at Scale (Dean and Barroso)](https://research.google/pubs/the-tail-at-scale/)

See also: [AI Odyssey: deploying an LLM application](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/06-deploying-llm-application) ([being written; read this until then](../../WHILE_YOU_WAIT.md#deploying-an-application))

---
Previous: [E06-04 Annotation and agreement](../../e06-dataset-engineering/04-annotation-and-agreement/README.md) · Module: [E07 Inference and cost](../README.md) · Next: [E07-02 Optimisation ideas, with a simulator](../02-optimisation-ideas-with-a-simulator/README.md)
