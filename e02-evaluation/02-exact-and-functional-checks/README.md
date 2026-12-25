# E02-02: Exact and functional checks

> **Learning objectives.** After this lesson you can:
> - Choose between exact match, token overlap, pattern and format checks.
> - Normalise text so formatting differences do not count as errors.
> - Check structured output and numbers for validity, not just for looks.
>
> **Prerequisites:** [E02-01](../01-why-evaluation-is-the-hard-part/README.md). · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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
3. For `The tower in Paris called Eiffel` token F1 is: shared {eiffel, tower} = 2; predicted tokens 6 (after normalising `tower in paris called eiffel`: 5), reference 2: P = 2/5, R = 2/2, F1 = 0.57. Partial credit, not a pass.
4. For a price, the model says `about 1,200 dollars` and the reference is `1200`: extract 1200, compare with tolerance 1%: pass.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [SQuAD: 100,000+ questions (exact match and F1 explained)](https://arxiv.org/abs/1606.05250)
- [F-score (Wikipedia)](https://en.wikipedia.org/wiki/F-score)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications)

---
Previous: [E02-01 Why evaluation is the hard part](../../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) · Module: [E02 Evaluation](../README.md) · Next: [E02-03 AI as a judge](../../e02-evaluation/03-ai-as-a-judge/README.md)
