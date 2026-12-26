# E05-04: Evaluating a finetuned model

> **Learning objectives.** After this lesson you can:
> - Compare a finetuned model with its baseline on the task and on general ability.
> - Detect forgetting and overfitting from numbers.
> - Compute whether the training cost pays back.
>
> **Prerequisites:** [E05-03](../03-preparing-finetuning-data/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![When is the training paid back?](images/picture.png)

Training costs money first and saves a little on every request. In the walkthrough's example the lines cross after 200,000 requests, in month 4.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/04-evaluating-a-finetuned-model/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A finetune that improves the task can quietly damage everything else, or just memorise its training set. Without a before-and-after comparison on held-out data you will adopt a model that looked good on a number you could not trust.

## Intuition

You sent the model on a training course. Judge it with an exam it has not seen (validation), on the skill you trained (the task), and on a general test to see whether it forgot other things (forgetting). Then check the invoice: does the saving cover the course fee?

## Concepts

- **Task gain:** tuned pass rate minus baseline pass rate on held-out task cases.
- **Forgetting:** baseline general pass rate minus tuned general pass rate. Positive means it lost ability.
- **Overfit gap:** training pass rate minus validation pass rate. A large gap means memorising.
- **Verdict rule:** `adopt` if the gain reaches `min_gain` **and** forgetting stays within `max_forgetting`; `investigate` if the gain is there but forgetting is too high; otherwise `reject`.
- **Break-even:** `ceil(training_cost / saving_per_request)` requests; none if there is no saving. Costs here are plain numbers you supply (no prices are quoted in this course).

## Walkthrough

Baseline: task 0.70, general 0.90. Tuned: task 0.85, general 0.86. Train 0.99, validation 0.85.

1. Gain = 0.15 (>= 0.05).
2. Forgetting = 0.90 - 0.86 = 0.04, above the 0.02 limit: verdict **investigate**.
3. Overfit gap = 0.99 - 0.85 = 0.14: it is memorising a good deal.
4. **You** try fewer training steps or more varied data and re-measure.
5. Cost: training 400 units, saving 0.002 per request: break-even `ceil(400/0.002) = 200,000` requests. At 50,000 requests a month that is 4 months.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Requests per month | Break-even in requests | In months | Paid back before a new training after 6 months? |
| --- | --- | --- | --- |
| 10,000 | 200,000 | 20 | no |
| 50,000 | 200,000 | 4 | yes |
| 200,000 | 200,000 | 1 | yes |

- Break-even in requests does not depend on traffic; break-even in months does.
- If you retrain more often than you break even, you never save anything.
- The saving has to be real: measure the cost of both, on the same questions.

**Where this picture is wrong:** Made-up money units. Labelling, evaluation and the people who maintain it are not in the picture, and they often cost more than the training.
<!-- end results -->

## In practice: the specialist that forgot how to refuse

```mermaid
flowchart TD
  B["Best prompt on the base model"] --> C["Same held-out cases"]
  T["Tuned model"] --> C
  C --> G{"Task gain real?"}
  G -->|no| R["Reject"]
  G -->|yes| F{"General and safety scores held?"}
  F -->|no| I["Investigate"]
  F -->|yes| E{"Break-even acceptable?"}
  E -->|no| R
  E -->|yes| A["Adopt, keep the old model ready"]
```

**A failure worth knowing (illustrative).** A model tuned on 3,000 cheerful sales replies gains 12 points on its task. In production it also answers a medical question cheerfully, where the base model used to decline. None of the training examples showed a refusal, so tuning wore the habit away. Add a **safety and refusal set** to the general test, and include some "decline politely" examples in the training data.

**Is the gain bigger than the noise?** Going from 0.70 to 0.85 on 40 cases is 28 against 34 passes. Whether that is convincing depends on the cases where the two models *disagree*, so run the sign test from [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) before you celebrate.

**Watch training while it runs.** Training loss almost always falls. Validation loss falls, flattens and then rises as the model starts to memorise. Keep the checkpoint from the lowest point, not the last one.

**Break-even moves.** The walkthrough's 200,000 requests assume the saving never changes. If the base model gets cheaper next quarter, the saving shrinks and the break-even point moves away. Add the hours people spend on data and evaluation; they are often the larger cost.

**Release it like any other change.** Send a small share of traffic to the tuned model first, compare live signals, and keep the old one ready to take over.

**Before you ship, ask:** What did the model lose? Is the gain significant on decisive cases? How do we switch back in five minutes?

## Common mistakes

- Reporting the training-set score.
- Testing only the trained task.
- Comparing with a weak baseline (an unprompted model) instead of your best prompt.
- Ignoring cost and maintenance.
- Adopting after a gain smaller than the noise (use the sign test from E02-04).

<details>
<summary>Optional deep dive</summary>

General ability is measured by a small, fixed set of unrelated tasks you care about (for example your other product features). Keep it stable between experiments so results are comparable.

</details>

## Summary and key takeaways

- Compare with the best prompt baseline, on held-out data.
- Check forgetting and overfitting.
- Apply a pre-set verdict rule.
- Compute break-even before committing.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e05-finetuning-decisions/04-evaluating-a-finetuned-model/lab.ipynb)

**Say it aloud:** [interview questions for E05](../../study/interview/e05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)

See also: [AI Odyssey: evaluating fine-tuned models](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning/05-evaluating-fine-tuned-models) ([being written; read this until then](../../WHILE_YOU_WAIT.md#fine-tuning))

---
Previous: [E05-03 Preparing finetuning data](../03-preparing-finetuning-data/README.md) · Module: [E05 Finetuning decisions](../README.md) · Next: [E06-01 Auditing a dataset](../../e06-dataset-engineering/01-auditing-a-dataset/README.md)
