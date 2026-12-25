# E06-03: Synthetic data and its limits

> **Learning objectives.** After this lesson you can:
> - Generate varied test or training examples from templates.
> - Measure diversity and check that synthetic data does not leak real evaluation items.
> - State the risks of training on generated data.
>
> **Prerequisites:** [E06-02](../02-curating-and-deduplicating/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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
3. Add the template `Where is my {item}?` again: duplicates appear; distinct ratio falls to 0.67.
4. Real evaluation set contains `where is my parcel?`: normalised, one synthetic row equals it. **Contamination** found: remove it from the synthetic set.
5. The check returns the reasons so **you** can decide.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560)
- [The Curse of Recursion: Training on Generated Data Makes Models Forget](https://arxiv.org/abs/2305.17493)

See also: [AI Odyssey: data science](https://github.com/NirajTarway/ai-odyssey/tree/main/02-data-science)

---
Previous: [E06-02 Curating and deduplicating](../../e06-dataset-engineering/02-curating-and-deduplicating/README.md) · Module: [E06 Dataset engineering](../README.md) · Next: [E06-04 Annotation and agreement](../../e06-dataset-engineering/04-annotation-and-agreement/README.md)
