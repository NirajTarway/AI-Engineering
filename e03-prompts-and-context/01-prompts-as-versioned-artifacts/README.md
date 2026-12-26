# E03-01: Prompts as versioned artifacts

> **Learning objectives.** After this lesson you can:
> - Store prompts as named, versioned templates instead of strings scattered through code.
> - Fail loudly when a template is rendered with missing or unexpected variables.
> - Detect that a prompt changed, using a fingerprint.
>
> **Prerequisites:** [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md) · **Time:** about 40 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Which prompt caused the change?](images/picture.png)

The same daily scores twice. Without the version you see a noisy product; with the version on every call you see which prompt cost quality, and since when.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e03-prompts-and-context/01-prompts-as-versioned-artifacts/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Simulated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A one-word edit to a prompt can change every answer your product gives. If prompts live as unnamed strings, nobody can say which version produced yesterday's bad answer, and your evaluation results cannot be tied to what was running.

## Intuition

Treat a prompt like a database migration or a config file: it has a name, a version, a reviewable text and a fingerprint. Then the sentence 'quality dropped after v3' means something, because you can compare v2 and v3 on the golden set from module E02.

## Concepts

- **Template:** prompt text with named holes, such as `{question}`.
- **Version:** an integer that increases when the text changes. A published version is never edited; you add a new one.
- **Strict rendering:** a missing variable is an error, and so is an unexpected one; a silent `{question}` left in the prompt is a bug that the model will politely work around.
- **Fingerprint:** a short hash of the template text. Log it with every call so you can tell which text ran.
- **Registry:** the one place that holds all templates and answers 'which is the latest?'.

## Walkthrough

1. **You** write `answer_v1`: `Answer using only the notes.\nNotes: {notes}\nQuestion: {question}`.
2. Registry adds it as version 1 and gives the fingerprint, say `3f9a1c2e`.
3. Someone edits the wording. The registry refuses to overwrite version 1 with different text: you must add version 2.
4. Rendering with `question` only raises a `KeyError` that names the missing value, `notes`. Rendering with an extra `tone=` raises `ValueError`.
5. Every logged call carries `answer@2#c01d77aa`. When the metrics change, you know which prompt to compare with which.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| What you look at | First 11 days | Last 11 days |
| --- | --- | --- |
| daily average, no version | 0.858 | 0.784 |
| answer@1 only | 0.858 | not used |
| answer@2 only | not used | 0.784 |

- Both prompts run side by side during a rollout, so the daily average mixes them.
- The version answers the question without any statistics.
- A version in the log costs a few characters; finding the change afterwards costs days.

**Where this picture is wrong:** One change and two versions. In real life the model, the index and the traffic change as well: log their versions too (E09-01).
<!-- end results -->

## In practice: the note that rewrote the prompt

```mermaid
flowchart LR
  T["Template v2 with holes"] --> R["Strict render, one pass"]
  V["Values"] --> R
  R -->|missing or extra| E["Error"]
  R -->|ok| P["Prompt text"]
  P --> M["Model"]
  T --> F["Fingerprint"]
  F --> L["Log line for this call"]
  M --> L
```

**A failure worth knowing (this one was in this lesson).** The first version of this lab's reference solution filled the holes one after another with `replace`. If a *note* happened to contain the text `{question}`, the user's question was pasted into the middle of the note as well. With several values, one user's text could pull in another value it should never see. The fix is to fill every hole in a **single pass** over the template, so inserted text is never scanned again. The lab now checks for this. It is the same mistake as SQL injection: treating data as a template.

**What belongs to a version.** The text is only part of it. The model name, temperature, token limit, tool list and output schema change behaviour just as much. Version them together as one configuration, or "prompt v7" will mean two different things on two days.

**Roll back is a feature.** Because versions never change, undoing a bad prompt is one setting: point back to the previous number. Practise it once before you need it.

**Before you ship, ask:** Can we tell which exact text produced a given answer last Tuesday? How long does a rollback take? What happens when user text contains curly braces?

## Common mistakes

- Building prompts with string concatenation in many places.
- Editing a published prompt in place.
- Letting an unfilled `{placeholder}` reach the model.
- Not logging which prompt version ran.
- Changing the prompt and the model in the same release, so no one can tell which mattered.

<details>
<summary>Optional deep dive</summary>

Some teams keep prompts in files reviewed like code, others in a prompt-management service. Either works if you keep versions immutable, render strictly and log the fingerprint.

</details>

## Summary and key takeaways

- Name and version every prompt; never edit a published version.
- Render strictly: missing and unexpected variables are errors.
- Log a fingerprint with every call.
- One change at a time, so results are attributable.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e03-prompts-and-context/01-prompts-as-versioned-artifacts/lab.ipynb)

**Say it aloud:** [interview questions for E03](../../study/interview/e03.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)
- [Semantic Versioning (a model for 'versions never change')](https://semver.org/)

See also: [AI Odyssey: prompt engineering basics](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/01-prompt-engineering-basics) ([being written; read this until then](../../WHILE_YOU_WAIT.md#prompting))

---
Previous: [E02-06 Error analysis and validating a judge](../../e02-evaluation/06-error-analysis/README.md) · Module: [E03 Prompts and context](../README.md) · Next: [E03-02 Prompt patterns that matter](../02-prompt-patterns-that-matter/README.md)
