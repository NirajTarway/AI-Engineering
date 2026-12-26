# E02-03: AI as a judge

> **Learning objectives.** After this lesson you can:
> - Use a model to score open-ended answers against a rubric.
> - Detect and reduce position bias with a swap test.
> - Measure how well a judge agrees with human scores before trusting it.
>
> **Prerequisites:** [E02-02](../02-exact-and-functional-checks/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does a judge that likes the first answer do to your result?](images/picture.png)

A judge that picks the first answer in 30% of cases, whatever it says. Always shown first, a product that wins half of the time seems to win 65%.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/03-ai-as-a-judge/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Summaries, explanations and advice have no single correct string. Humans can judge them but not at scale, so teams use a model as the judge. A judge is cheap and fast, and it has biases of its own. If you never measure the judge, you are measuring the judge's habits, not your product.

## Intuition

A judge is an assistant marker you hired without references. Before letting it mark the exam, you give it a rubric, test it on papers you have marked yourself, and check that it does not simply prefer whatever is shown first or whatever is longest.

## Concepts

- **Rubric:** the written criteria and the score scale (for example 1 to 5 with descriptions).
- **Pointwise judging:** score one answer against the rubric.
- **Pairwise judging:** pick the better of two answers. Easier for a model, but exposed to position bias.
- **Position bias:** preferring answer A (or B) because of where it appears.
- **Swap test:** ask twice with the answers swapped; accept a winner only if both orders agree, otherwise call it a tie.
- **Agreement with humans:** the share of items where the judge's score is within a tolerance of the human score. Measure it on a labelled sample before relying on the judge.
- **Other biases:** verbosity (longer wins), self-preference (a model likes its own style).

## Walkthrough

Two answers: A is short and right, B is long and padded. A biased judge always says `A`.

1. Ask with (A, B): the judge says `A`.
2. Swap and ask with (B, A): the judge says `A` again, which is now the padded answer.
3. The two verdicts name different underlying answers, so they **disagree**: result `tie`. A judge that is fair would say `A` then `B`, and both agree on the short right answer.
4. Over 20 pairs, count how often the judge picks the same slot both times: that is its **position bias**.
5. On 10 answers you scored yourself, compare the judge's scores: 8 of 10 within 1 point is an agreement of 0.8.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Position bias | Measured for an equal product, always first | With both orders | Ties |
| --- | --- | --- | --- |
| 0% | 50% | 50% | 0% |
| 10% | 55% | 50% | 10% |
| 30% | 65% | 50% | 30% |
| 50% | 75% | 50% | 50% |

- The bias helps weak products most: the orange line is far too high on the left.
- Asking twice with the order swapped takes the advantage away: an equal product gets 50% again.
- The doubtful cases become ties, and many ties are a message: the judge cannot tell these answers apart.

**Where this picture is wrong:** Bias is a fixed share here. With real judges it is larger when the two answers are similar.
<!-- end results -->

<!-- real data: made by tools/build_playgrounds.py -->
## With real data

A public set of 5,755 votes on pairs of answers ([MT-Bench human judgments](https://huggingface.co/datasets/lmsys/mt_bench_human_judgments), CC BY 4.0) lets you test a judge the way this lesson asks. GPT-4 agrees with a person in 66% of the pairs of votes, two people agree with each other in 66%; without ties it is 86% and 83%. When only the order of the two answers was swapped, the judge changed its mind in 16% of the cases.

**Do it yourself:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/03-ai-as-a-judge/real_data.ipynb) or open [real_data.ipynb](real_data.ipynb).
<!-- end real data -->

## In practice: the judge that always voted A

```mermaid
flowchart LR
  Q["Question, answers x and y"] --> O1["Ask: A = x, B = y"]
  Q --> O2["Ask again: A = y, B = x"]
  O1 --> C{"Same underlying winner?"}
  O2 --> C
  C -->|yes| W["Accept the winner"]
  C -->|no| T["Tie: send to a person or count as no evidence"]
```

**A failure worth knowing (this one was in this lesson).** The first version of this lab's reference solution read the *first letter* of the reply. A judge that wrote `Answer B is better` was recorded as a vote for **A**, because "Answer" starts with A. Every check passed, since the fake judge only ever replied with a single letter. The lab now accepts `B`, `B.` or `Answer B`, and raises an error for anything else. Two lessons: a parser that guesses is worse than one that fails, and a test double hides whatever it is too tidy to do.

**The same trap in scores.** `parse_score` takes the first digit from 1 to 5, so `On a scale of 1 to 5, I give 4` scores **1**. Ask for a fixed format (`SCORE: 4`), and in real work match exactly that.

**Prefer pass or fail to 1 to 5.** People and models disagree about whether an answer is a 3 or a 4, and drift to the middle. A yes-or-no question with a written definition ("does the answer state the refund window from the policy?") is easier to agree on and to act on. If you need more detail, ask several yes-or-no questions.

**Agreement can flatter a useless judge.** If 90% of answers are good, a judge that always says "good" agrees with people 90% of the time. Measure how often it catches the bad ones; [E02-06](../06-error-analysis/README.md) shows how.

**Before you ship, ask:** What does the parser do with a reply it does not expect? How many bad answers did the judge miss? When the judge model is upgraded, who re-checks it?

## Common mistakes

- Trusting a judge never checked against humans.
- Judging a model's output with the same model and calling it independent.
- Asking only one order in pairwise comparison.
- A vague rubric ('is it good?').
- Using one judge score as precise; scores near each other are noise.

<details>
<summary>Optional deep dive</summary>

Judges can be improved with a clear rubric, reasoning before the score, several judges (a panel), and calibration against human labels. Each adds cost, so apply them where the decision matters.

</details>

## Summary and key takeaways

- Use judges for open-ended output, with a written rubric.
- Always swap positions in pairwise tests.
- Measure agreement with humans first.
- Know the biases: position, verbosity, self-preference.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/03-ai-as-a-judge/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E02-02 Exact and functional checks](../02-exact-and-functional-checks/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-04 Golden sets and comparing models](../04-golden-sets-and-comparing-models/README.md)
