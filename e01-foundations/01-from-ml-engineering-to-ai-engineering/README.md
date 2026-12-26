# E01-01: From ML engineering to AI engineering

> **Learning objectives.** After this lesson you can:
> - Explain how building on a foundation model changes the order of work compared with training your own model.
> - Always measure a simple baseline before reaching for a model.
> - Decide, with numbers, whether a model earns its place in a product.
>
> **Prerequisites:** You can write small Python programs · **Time:** about 40 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Is a measured gain real, or is it a small test set?](images/picture.png)

The same model with the same true gain of 0.04. With 50 test cases you may measure anything from -0.12 to +0.20; with 1,000 you get close to the truth.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/01-from-ml-engineering-to-ai-engineering/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Teams often start an AI product by calling a model and only later ask whether it was needed, or how good it is. Because a model is easy to call, the habit of measuring first gets skipped. This lesson sets the habit that the rest of the course builds on: baseline first, evidence always.

## Intuition

In classic machine learning you start with data, train a model, then build a product around it. With a foundation model the model already exists, so you start from the **product** and the model is a part you rent or run. The hard work moves from training to everything around the model: deciding what 'good' means, evaluating, giving the model the right context, keeping latency and cost under control, and watching what happens once users arrive.

A good picture is a restaurant that buys its bread. You no longer bake, but you still own the menu, the taste tests and the bill.

## Concepts

- **Foundation model:** a large pre-trained model you adapt by prompting, adding data at call time or fine-tuning. You usually do not train it from scratch.
- **AI engineering:** building, evaluating, optimising and operating products on foundation models.
- **Baseline:** the simplest thing that could work (a rule, a lookup, last year's answer). Any model must beat it by a margin that matters.
- **Margin:** the smallest improvement worth the extra cost, latency and risk. You choose it *before* you look at results.
- **Accuracy:** correct answers divided by all answers. Simple, and misleading when classes are unbalanced; later lessons add better measures.

## Walkthrough

Imagine a product that tags support messages as `positive`, `negative` or `neutral`.

1. **You** write the simplest rule: a few positive and negative keywords. That is the baseline.
2. **You** collect a small set of messages with the labels you trust (a *test set*).
3. **You** compute the baseline's accuracy. Say it is 0.60 (the lab's rules score 0.80 on its ten cases).
4. **You** decide the margin: a model must gain at least 0.05, or the extra cost is not worth it.
5. **You** measure the model on the same set. Say 0.64. The gain is 0.04, below the margin: **keep the rule**, or improve the model and measure again.

Notice what did *not* happen: nobody said 'the model is smart, so use it'. The lab asks you to build these steps as small functions.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Test cases | Measured gain, middle 90% | Reaches the 0.05 margin | Looks no better than the rule |
| --- | --- | --- | --- |
| 10 | -0.30 to +0.40 | 49% | 51% |
| 50 | -0.12 to +0.20 | 46% | 37% |
| 200 | -0.04 to +0.12 | 44% | 22% |
| 1000 | +0.00 to +0.08 | 33% | 4% |

- With 10 cases the gain can only move in steps of 0.1, so 'plus 0.04' cannot even be seen.
- A margin of 0.05 protects you from paying for nothing only if the test set is large enough to measure 0.05.
- The spread shrinks slowly: four times as many cases make it half as wide.

**Where this picture is wrong:** Rule and model are drawn independently here. In reality they are tested on the same cases, which makes the comparison sharper (E02-04 uses that).
<!-- end results -->

## In practice: the model that lost to a keyword list

```mermaid
flowchart LR
  A["Real inputs with trusted labels"] --> B["Baseline: simplest rule"]
  A --> C["Candidate: a model"]
  B --> D{"Gain at least the margin you set first?"}
  C --> D
  D -->|yes| E["Ship the model, keep the baseline as fallback"]
  D -->|no| F["Ship the rule, revisit when inputs change"]
```

**A failure worth knowing (illustrative).** A team replaces its keyword tagger with a model and reports 91% accuracy. Nobody re-measured the keyword list on the same messages. When someone does, it scores 90%, answers in under a millisecond and never times out. The model stays, because by then three other features depend on it. The mistake was not the model; it was that no one could say what it had to beat.

**What the lab leaves out.** Accuracy treats all errors alike. Suppose 5% of messages are angry customers who are about to leave. A tagger that never says `negative` scores 95% and misses every one of them. When one class is rare or expensive, report the error rate **per class** and choose the margin on the class that matters.

**A useful habit.** Keep the baseline running after launch. It is your fallback when the provider is down, and the day it catches up with the model is the day you can delete a cost.

**Before you ship, ask:** What does the simplest rule score on this exact set? Which single error would hurt most, and how often does each candidate make it? Who chose the margin, and when?

## Common mistakes

- Starting with the model and measuring nothing, so nobody knows if it helps.
- Choosing the margin after seeing the results.
- Judging on three examples you liked.
- Comparing the baseline and the model on different test sets.
- Treating accuracy as the whole story when one class is rare.

<details>
<summary>Optional deep dive</summary>

Classic ML engineering also needs baselines, but a foundation model changes the cost structure: the first version is cheap to build and the cost shows up later, in evaluation, per-call spend and maintenance. That is why this course spends so many lessons after the first prototype.

</details>

## Summary and key takeaways

- With a foundation model you start from the product, and the model is one part of it.
- Measure a baseline first; decide the margin before you look at results.
- Use the same test set for every candidate.
- The work moves to evaluation, context, cost and operation.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e01-foundations/01-from-ml-engineering-to-ai-engineering/lab.ipynb)

**Say it aloud:** [interview questions for E01](../../study/interview/e01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Rules of Machine Learning (Google): start simple](https://developers.google.com/machine-learning/guides/rules-of-ml)

See also: [AI Odyssey: how LLMs work](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/03-how-llms-work) ([being written; read this until then](../../WHILE_YOU_WAIT.md#how-llms-work))

---
Previous: this is the first lesson · Module: [E01 Foundations of AI products](../README.md) · Next: [E01-02 Foundation models for builders](../02-foundation-models-for-builders/README.md)
