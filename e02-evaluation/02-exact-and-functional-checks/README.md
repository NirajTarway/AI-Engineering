# E02-02: Exact and functional checks

> **Learning objectives.** After this lesson you can:
> - Choose between exact match, token overlap, pattern and format checks.
> - Normalise text so formatting differences do not count as errors.
> - Check structured output and numbers for validity, not just for looks.
>
> **Prerequisites:** [E02-01](../01-why-evaluation-is-the-hard-part/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Where do you draw the line between right and nearly right?](images/picture.png)

24 invented answers that a person judged. A strict threshold rejects good answers, a loose one accepts bad ones, and no threshold gets all of them right.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/02-exact-and-functional-checks/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Where an answer can be checked by rule, a rule is cheaper, faster and more repeatable than any judge. Many real tasks (extraction, classification, structured output, maths) can be checked this way. Use the cheapest check that is honest, and save judgement for what rules cannot capture.

## Intuition

Think of a ladder of checks. At the bottom are rules: does the output parse, does it contain the required field, is the number right. They are cheap and exact but narrow. Above them are fuzzy checks (token overlap). At the top are judges, which handle anything but cost more and add their own errors. Climb only as high as the task forces you to.

## Concepts

- **Exact match:** equal after normalisation (lower-case, no punctuation, no articles, single spaces).
- **Token F1:** overlap of words between prediction and reference: precision = shared / predicted, recall = shared / reference, F1 = their harmonic mean `2PR/(P+R)`.
- **Format check:** valid JSON with required keys; a regex for a date or an id.
- **Numeric check:** extract the number and compare with a tolerance, so '1,200' and '1200.0' agree.
- **Functional check:** run the output (for code, the tests; for a query, the result). Powerful, but run untrusted output only in a sandbox.

## Walkthrough

The reference answer is `The Eiffel Tower`. The model says `eiffel tower!`.

1. Raw equality fails: different case, punctuation and a missing article.
2. **Normalise** both: lower-case, remove punctuation, drop `a/an/the`, collapse spaces: `eiffel tower` on both sides. Exact match passes.
3. For `The tower in Paris called Eiffel` token F1 is: shared {eiffel, tower} = 2; predicted tokens 5 (after normalising: `tower in paris called eiffel`), reference 2: P = 2/5, R = 2/2, F1 = 0.57. Partial credit, not a pass.
4. For a price, the model says `about 1,200 dollars` and the reference is `1200`: extract 1200, compare with tolerance 1%: pass.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Threshold | Bad answers accepted | Good answers rejected | All mistakes |
| --- | --- | --- | --- |
| 0.3 | 8 | 2 | 10 |
| 0.5 | 7 | 3 | 10 |
| 0.7 | 2 | 8 | 10 |
| 0.9 | 0 | 10 | 10 |
| 1.0 | 0 | 10 | 10 |

- At every threshold in the table the number of mistakes is the same, 10: only the kind of mistake changes. So ask which kind hurts more.
- "Not refundable" and "refundable" share a word and mean the opposite: token F1 cannot see that.
- Long correct answers get low scores because of the extra words, and "24 months" gets 0 although it is right.

**Where this picture is wrong:** 24 short invented answers. Your own data will put the crossing point somewhere else.
<!-- end results -->

## In practice: the check that passed the wrong answer

```mermaid
flowchart TD
  A["Model output"] --> B{"Parses and has the right fields?"}
  B -->|no| X["Fail: cheap and certain"]
  B -->|yes| C{"Can a rule decide it?"}
  C -->|yes| D["Exact, numeric or functional check"]
  C -->|no| E{"Is there a reference answer?"}
  E -->|yes| F["Overlap as a filter, then a judge or a person"]
  E -->|no| G["Rubric with a validated judge"]
```

**A failure worth knowing (illustrative).** The test expects the answer to contain `30 days`. The model says: "Refunds are **not** available after 30 days, and sale items cannot be returned at all." The second half is invented, and the check passes. "Contains the expected text" is the most used check in this course and in many real suites, and it is blind to everything else in the answer.

**Make weak checks stronger.** Pair each *must contain* with a *must not contain* (`cannot be returned`, a competitor's name, a second price). Test the checker itself: write one answer that is clearly wrong and confirm it **fails**. A check you have never seen fail is not yet a check.

**Normalising can destroy meaning.** The lab's `normalize` removes punctuation, so `1.5` and `15` become equal and `C++` becomes `c`. That is right for prose and wrong for numbers, code and product names. Use the numeric check for numbers.

**Functional checks are the strongest rule.** For generated SQL, compare the *rows returned*, not the query text, because many different queries are correct. For code, run the tests, in a sandbox with no network and a time limit.

**Before you ship, ask:** Which wrong answer would this check let through? Have we seen each check fail? Are we normalising away something that matters?

## Common mistakes

- Exact match without normalisation, which marks correct answers wrong.
- Token F1 treated as meaning: 'the cat ate the fish' and 'the fish ate the cat' score 1.0.
- Checking that JSON parses but not that the keys exist.
- Running model-written code outside a sandbox.
- Using a judge where a regex would do.

<details>
<summary>Optional deep dive</summary>

Overlap measures such as F1 reward matching words, not matching meaning; they are blind to word order and negation. Use them as a coarse filter and add stricter checks where a wrong word is costly.

</details>

## Summary and key takeaways

- Use the cheapest honest check: exact, overlap, format, numeric, functional.
- Normalise before comparing.
- Overlap is not meaning.
- Validate structure and values, not only syntax.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e02-evaluation/02-exact-and-functional-checks/lab.ipynb)

**Say it aloud:** [interview questions for E02](../../study/interview/e02.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [SQuAD: 100,000+ questions (exact match and F1 explained)](https://arxiv.org/abs/1606.05250)
- [F-score (Wikipedia)](https://en.wikipedia.org/wiki/F-score)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E02-01 Why evaluation is the hard part](../01-why-evaluation-is-the-hard-part/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-03 AI as a judge](../03-ai-as-a-judge/README.md)
