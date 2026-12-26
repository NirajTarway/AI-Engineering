# E06-03: Synthetic data and its limits

> **Learning objectives.** After this lesson you can:
> - Generate varied test or training examples from templates.
> - Measure diversity and check that synthetic data does not leak real evaluation items.
> - State the risks of training on generated data.
>
> **Prerequisites:** [E06-02](../02-curating-and-deduplicating/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![When do more synthetic examples stop helping?](images/picture.png)

Ten templates with three values can produce 30 different sentences and never more. After that, you only pay for copies.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/03-synthetic-data-and-its-limits/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Real labelled data is slow and expensive, so teams generate more with templates or with models. Synthetic data can fill gaps (rare cases, new formats), and it can also hide problems: low diversity, mistakes copied at scale and contamination of the exam.

## Intuition

Synthetic data is photocopying with variations. If the original has an error or a narrow view, copies repeat it faster. Useful when you know the shape of what you need; dangerous when it replaces evidence about what real users send.

## Concepts

- **Template:** a text with named slots, such as `Where is my {item}?`.
- **Slots:** lists of values per name. The generator takes every combination for each template.
- **Diversity (distinct ratio):** unique normalised texts divided by total texts. Low means many copies.
- **Contamination:** a synthetic example equal to a real evaluation example. If you train or tune on it, the evaluation is no longer a test.
- **Limits:** synthetic data reflects the generator's assumptions; model-generated data can repeat the generating model's errors and flatten variety over repeated generations.
- **Rule:** never evaluate on synthetic data alone, and keep a real, held-out set.

## Walkthrough

Templates: `Where is my {item}?` and `Cancel my {item} order`. Slots: item = parcel, invoice, refund.

1. Each template has one slot with 3 values: 6 examples.
2. Distinct ratio: all 6 differ: 1.0.
3. Paste in the first template's three texts a second time, as a careless export might: 9 texts, 6 distinct, so the ratio falls to 0.67. (The lab's `generate` removes exact repeats itself, so repeating a *template* changes nothing.)
4. Real evaluation set contains `where is my parcel?`: normalised, one synthetic row equals it. **Contamination** found: remove it from the synthetic set.
5. The check returns the reasons so **you** can decide.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Source | Possible | Different after 30 | after 100 | after 1,000 | Share that is new |
| --- | --- | --- | --- | --- | --- |
| 5 templates x 2 values | 10 | 10 | 10 | 10 | 1% |
| 10 templates x 3 values | 30 | 19 | 29 | 30 | 3% |
| 40 templates x 10 values | 400 | 30 | 91 | 361 | 36% |

- The curve becomes flat long before "1,000 examples" is reached: count different rows, not rows.
- A model that writes the examples has templates too, you just cannot see them.
- Variety comes from new kinds of questions, taken from real users.

**Where this picture is wrong:** Different words are counted as different examples. Thirty sentences about one topic still teach only one topic.
<!-- end results -->

## In practice: the ten thousand rows that were really six

```mermaid
flowchart LR
  S["Real examples and gaps"] --> G["Generate"]
  G --> F["Filter: valid, varied, not in the test set"]
  F --> H["A person reviews a sample"]
  H -->|rejects| G
  H -->|accepts| M["Mix with real data"]
  M --> E["Evaluate on REAL held-out data only"]
```

**A failure worth knowing (illustrative).** A team generates 10,000 questions from six templates and gets a distinct ratio of 1.0, because every order number is different. The model learns six sentences. The lab's `distinct_ratio` has this weakness: it counts different *strings*. Replace numbers and names with a placeholder before measuring, and the ratio falls to 0.0006.

**Generated text is too tidy.** Real users write `wheres my stuff??`, mix languages and ask two things at once. If you generate with a model, give it real messages as seeds, ask for specific difficult kinds (angry, vague, misspelt, off-topic), and compare word counts and vocabulary with real traffic.

**The question is easier than the answer.** Generating *inputs* is fairly safe, because a strange input is still an input. Generating *labels* is risky, because an error becomes a lesson. Where possible, create the answer first and write a question for it, or check the answer with code: run the SQL, evaluate the sum.

**Do not feed a model its own output forever.** Research has found that training repeatedly on generated data makes models lose the rare cases of the original distribution. Keep a core of real data in every round, and tag every synthetic row so you can remove it later.

**Before you ship, ask:** How varied is it once the names and numbers are removed? Who checked the labels? Can we tell synthetic rows from real ones a year from now?

## Common mistakes

- Generating 10,000 rows from three templates and calling it a dataset.
- Evaluating on data the generator also produced.
- Letting the generator see the evaluation set.
- Not reading a sample of the output.
- Assuming model-written labels are correct without review.

<details>
<summary>Optional deep dive</summary>

Synthetic data works best when a stronger process (rules, a better model, a human review) checks it. Even then, mix it with real data and measure on real held-out examples.

</details>

## Summary and key takeaways

- Templates and slots give controlled variety.
- Measure diversity.
- Check contamination against the real evaluation set.
- Keep real held-out data and review samples.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e06-dataset-engineering/03-synthetic-data-and-its-limits/lab.ipynb)

**Say it aloud:** [interview questions for E06](../../study/interview/e06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560)
- [The Curse of Recursion: Training on Generated Data Makes Models Forget](https://arxiv.org/abs/2305.17493)

See also: [AI Odyssey: data science](https://github.com/NirajTarway/ai-odyssey/tree/main/02-data-science)

---
Previous: [E06-02 Curating and deduplicating](../02-curating-and-deduplicating/README.md) · Module: [E06 Dataset engineering](../README.md) · Next: [E06-04 Annotation and agreement](../04-annotation-and-agreement/README.md)
