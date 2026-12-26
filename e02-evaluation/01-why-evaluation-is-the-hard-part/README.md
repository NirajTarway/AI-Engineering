# E02-01: Why evaluation is the hard part

> **Learning objectives.** After this lesson you can:
> - Explain why scoring model output is harder than testing ordinary code.
> - Measure the same prompt several times and find the flaky cases.
> - Separate 'passes once' from 'passes every time'.
>
> **Prerequisites:** [E01-04](../../e01-foundations/04-calling-models-well/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How far can one run be from the truth?](images/picture.png)

Nothing changes between these runs. Still, single scores jump up and down; the average of five runs is much calmer.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/01-why-evaluation-is-the-hard-part/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Ordinary code returns the same output for the same input, so one test is enough. A model can answer the same question differently each time, there are many correct phrasings, and the cost of checking grows with the number of cases. Teams that skip evaluation ship on vibes, then cannot tell whether a change made things better.

## Intuition

Imagine marking exams where students may answer in any words, sometimes change their answer, and you must mark thousands of papers every time you change the syllabus. Evaluation is the marking scheme plus the habit of marking *the same way each time*. Without it, you only have anecdotes.

## Concepts

- **Test case:** an input and what a good answer must contain or satisfy.
- **Pass rate:** the fraction of runs that pass. With randomness, count *runs*, not just cases.
- **Flaky case:** a case that passes on some runs and fails on others. It signals instability you must measure, not hide.
- **Consistent pass:** a case that passes on **every** run. For a product users rely on, this is usually the number that matters.
- **Open-ended output:** many different answers are right, so 'equal to the reference' is too strict. Later lessons add looser checks.
- **Evaluation set vs. training/prompt-tuning set:** keep cases you do not tune against, or you are marking your own homework.

## Walkthrough

You have 3 test cases and run each 4 times at temperature 0.7.

1. Case A passes 4 of 4, case B passes 2 of 4, case C passes 0 of 4.
2. **Pass rate** over all 12 runs = 6/12 = 0.50.
3. **Consistent pass** = cases that passed every run = 1 of 3 = 0.33.
4. **Flaky** = case B only. Case C is simply broken.

A single run could have reported anything from 0.33 to 0.67. That spread is why you repeat runs before you believe a number.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Runs averaged | Score, middle 90% | Standard deviation |
| --- | --- | --- |
| 1 | 0.50 to 0.80 | 0.080 |
| 3 | 0.57 to 0.73 | 0.046 |
| 5 | 0.59 to 0.71 | 0.036 |
| 20 | 0.62 to 0.68 | 0.018 |

- If you compare one run before a change with one run after it, you mostly measure luck.
- More runs calm the score, but only more cases tell you about new questions.
- Without flaky cases, one run is enough: look at the flaky cases first.

**Where this picture is wrong:** Flaky cases pass half of the time here. Real ones are somewhere between always and never.
<!-- end results -->

## In practice: the improvement that was only luck

```mermaid
flowchart LR
  C["Case"] --> R1["Run 1"] & R2["Run 2"] & R3["Run 3"] & R4["Run 4"]
  R1 & R2 & R3 & R4 --> V{"How many passed?"}
  V -->|all| P["Consistent pass"]
  V -->|some| F["Flaky: investigate"]
  V -->|none| B["Broken: fix"]
```

**A failure worth knowing (illustrative).** A prompt change moves the score from 78% to 82% on 50 cases, and the team celebrates. Two days later the *unchanged* prompt scores 82% too. The change did nothing; the score simply wobbles.

**How big is the wobble?** For a pass rate `p` on `n` independent cases, the standard error is `sqrt(p * (1 - p) / n)`. At p = 0.8 and n = 50 that is 0.057, so about plus or minus 11 points at 95% confidence. With 400 cases it is 0.02, about plus or minus 4 points. A 4-point gain on 50 cases tells you nothing by itself. Repeating a case measures *flakiness*; only more **different** cases narrow this interval.

**Why "consistent pass" matters to users.** A case that passes 90% of the time sounds fine. A user who asks five such questions sees five good answers only `0.9 ** 5 = 59%` of the time.

**Public benchmarks do not replace this.** They help you shortlist models. They do not contain your documents, your users or your failure costs, and their questions may have leaked into training data. Your own small set decides.

**Before you ship, ask:** What is the interval around this number? Which cases are flaky, and why? Who wrote the cases, and do they look like real traffic?

## Common mistakes

- Judging on one run of one prompt.
- Reporting the pass rate and hiding the flaky cases.
- Tuning the prompt against the same cases you report.
- Using only cases where the model already does well.
- Treating 'looks fine to me' as a test.

<details>
<summary>Optional deep dive</summary>

If the model were deterministic, repeating runs would add nothing, and for temperature 0 it often looks that way. Still repeat at least a few runs, because providers can change models behind a name and results can drift (model drift is covered in module E08).

</details>

## Summary and key takeaways

- Model output is variable, open-ended and costly to check.
- Run each case several times and report both pass rate and consistent pass.
- List flaky cases explicitly.
- Keep evaluation cases separate from the cases you tune on.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/7; your goal is 7/7)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/01-why-evaluation-is-the-hard-part/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Holistic Evaluation of Language Models (HELM)](https://arxiv.org/abs/2211.09110)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E01-04 Calling models well](../../e01-foundations/04-calling-models-well/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-02 Exact and functional checks](../02-exact-and-functional-checks/README.md)
