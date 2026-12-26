# E02-06: Error analysis and validating a judge

> **Learning objectives.** After this lesson you can:
> - Read traces and turn what you see into a short list of named failure types.
> - Decide when you have read enough traces.
> - Measure how often a judge catches failures (TPR) and accepts good answers (TNR), and correct its numbers.
>
> **Prerequisites:** [E02-03](../03-ai-as-a-judge/README.md), [E02-05](../05-evaluating-a-whole-application/README.md) · **Time:** about 70 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What is the true failure rate behind a judge that makes mistakes?](images/picture.png)

What three imperfect judges report. When failures are rare, even a good judge reports far too many, unless you correct the number.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/06-error-analysis/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Teams often start evaluation by picking metrics: helpfulness, coherence, tone. Then the scores are fine and the users are not. The failures that matter are specific to your product, and you find them by reading what it actually did. Error analysis is that reading, done in an organised way. It is slow for one afternoon and saves months of measuring the wrong thing.

## Intuition

A doctor does not begin with every test in the hospital. They look at patients, write down symptoms, notice which ones belong together, and only then order a test for the illness they suspect. Your traces are the patients. The failure types are the illnesses. An automated judge is a test, and like any medical test it misses some cases and raises some false alarms, so you must know how often.

## Concepts

- **Trace:** everything that happened for one request: the question, what was retrieved, the calls and the answer (E08-02 shows how to record one).
- **Open coding:** read a trace and write a plain note about the *first* thing that went wrong. No categories yet.
- **Axial coding:** group the notes into a small set of named failure types, for example `missed the sale-item exception`. The result is a **failure taxonomy**.
- **Saturation:** the point where new traces stop revealing new types. A practical starting point from experienced practitioners is about 100 varied traces, with you reading at least the first 30 yourself.
- **Binary label:** each trace passes or fails one clear question. Easier to agree on than 1 to 5.
- **TPR (true positive rate):** of the traces a person marked as *failures*, the share the judge also marked as failures. In this lesson **positive means failure**; other texts may flip it, so always check.
- **TNR (true negative rate):** of the traces a person *passed*, the share the judge also passed.
- **Corrected failure rate:** a judge with known error rates gives a biased count, and you can undo the bias: `(observed + TNR - 1) / (TPR + TNR - 1)`.

## Walkthrough

A support bot. You read 100 traces: 80 pass and 20 fail.

1. **You** write notes such as "promised a refund on a sale item" and "ignored the second question". Grouping gives three types: `policy exception missed` 11, `second question ignored` 6, `wrong tone` 3.
2. **You** fix `second question ignored` with one line in the prompt. No judge is needed for a problem that goes away.
3. `policy exception missed` keeps coming back, so you build a judge that answers one question: did the answer respect the exceptions in the policy? To keep the numbers simple, say it is tested on all 100 traces.
4. It flags 16 of the 20 failures: `TPR = 16 / 20 = 0.80`. It passes 72 of the 80 good ones: `TNR = 72 / 80 = 0.90`.
5. Compare a lazy judge that always says "pass". It agrees with people on 80 of 100 traces, 80%, and its TPR is **0**. Agreement alone would have hidden that.
6. In production the judge flags 24% of answers. Corrected: `(0.24 + 0.90 - 1) / (0.80 + 0.90 - 1) = 0.14 / 0.70 = 0.20`. The true failure rate is about 20%, not 24%.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| True rate | Judge reports | After the correction |
| --- | --- | --- |
| 0% | 10.0% | 0.0% |
| 2% | 11.4% | 2.0% |
| 5% | 13.5% | 5.0% |
| 20% | 24.0% | 20.0% |
| 50% | 45.0% | 50.0% |

- At a true rate of 0 the judge still reports 1 - TNR: with rare failures you mostly see its false alarms.
- The correction works backwards from the judge's known mistakes.
- A judge near TPR + TNR = 1 is a coin: the line is flat and nothing can be corrected.

**Where this picture is wrong:** TPR and TNR are treated as exact. They come from a small labelled set, so the corrected number has an error bar too.
<!-- end results -->

## In practice: the dashboard of generic scores

```mermaid
flowchart LR
  T["About 100 varied traces"] --> O["Open coding: note the first thing wrong"]
  O --> A["Axial coding: group into failure types"]
  A --> S{"New types still appearing?"}
  S -->|yes| T
  S -->|no| C["Count and rank the types"]
  C --> F["Fix the obvious ones"]
  C --> J["Build a check or judge for the ones that persist"]
  J --> V["Validate: TPR and TNR against people"]
```

**A failure worth knowing (illustrative).** A team buys an evaluation tool and tracks helpfulness, coherence and fluency, all above 4.5 out of 5. Customers leave anyway. An afternoon with 60 traces shows that the bot answers *last* year's plan names. No generic metric has a box for that. Off-the-shelf scores measure what is easy to name for everyone; error analysis finds what is wrong with *yours*.

**Do not hand the first reading to a model.** A model can help to group your notes, and later to apply a definition you have written. If it also decides what counts as wrong, you will find only the failures it already understands. Read the first traces yourself, with someone who knows the subject.

**Split your labels.** Use a few labelled traces as examples in the judge's prompt, a second part to improve the prompt, and a final part that you look at **once**. If the final TPR is much worse than during development, you tuned the judge to its own exam.

**The correction has limits.** It assumes that the judge makes the same share of mistakes on live traffic as on your labels, and it is shaky when few failures were labelled. With 20 failures, one more catch moves TPR by 5 points. Say "about 20%", not "20.0%".

**Before you ship, ask:** Who read the traces, and when was the last time? Which failure type would we fix first, and what does it cost us? What are the judge's TPR and TNR, on how many labelled failures?

## Common mistakes

- Choosing metrics before reading any traces.
- Starting with categories copied from a blog post, then forcing traces into them.
- Noting every problem in a trace instead of the first one, which often causes the rest.
- Building a judge for a problem that one prompt edit would fix.
- Reporting agreement when failures are rare.

<details>
<summary>Optional deep dive</summary>

The corrected rate is known as the Rogan-Gladen estimator and comes from medical screening. When `TPR + TNR` is 1 or less, the judge is no better than a coin and the formula has no meaning, which is why the lab returns `None`. With small samples, also give an interval, for example by resampling the labelled traces (E02-04, Exercise 5).

</details>

## Summary and key takeaways

- Read traces first; let the failures name the metrics.
- Stop when new traces bring no new types.
- Fix the simple problems, build judges for the stubborn ones.
- Judge the judge with TPR and TNR, never with agreement alone.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/06-error-analysis/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (the first source was read in part, including its error-analysis steps; the second in abstract).

- [AI Evals: Everything You Need to Know (Hamel Husain and Shreya Shankar)](https://hamel.dev/blog/posts/evals-faq/)
- [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)

See also: [E08-04 The iteration loop](../../e08-architecture-and-feedback/04-the-iteration-loop/README.md) · [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E02-05 Evaluating a whole application](../05-evaluating-a-whole-application/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E03-01 Prompts as versioned artifacts](../../e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md)
