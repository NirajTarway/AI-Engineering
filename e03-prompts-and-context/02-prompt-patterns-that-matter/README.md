# E03-02: Prompt patterns that matter

> **Learning objectives.** After this lesson you can:
> - Build few-shot prompts and role-separated messages in a consistent format.
> - Split a task into a chain of smaller prompts.
> - Use repeated sampling with a majority vote and know what it costs.
>
> **Prerequisites:** [E03-01](../01-prompts-as-versioned-artifacts/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

Most product prompts use the same handful of patterns. Knowing them as small, testable functions, rather than hand-typed text, makes them reusable and evaluable.

## Intuition

A pattern is a shape you can test. Few-shot is 'show, then ask'. A chain is 'do this, then use the result to do that'. Self-consistency is 'ask several times and take the majority', which trades money for reliability. None of these is magic: each is a choice with a cost you can measure with module E02.

## Concepts

- **Instruction:** what the model must do, stated once and clearly.
- **Few-shot examples:** input-output pairs that show the format and the edge cases. Choose examples that cover the hard cases, not only the easy ones.
- **Roles:** a *system* message for standing rules and a *user* message for the request. Providers represent them as a list of messages.
- **Chain (decomposition):** one prompt per step, the output of one feeding the next. Easier to test and debug than one huge prompt, but costs more calls.
- **Self-consistency:** sample the same prompt `n` times at a temperature above 0, normalise the answers and take the most common. Costs `n` times as much.

## Walkthrough

Extract a city from a message, then fetch its weather note.

1. **Chain step 1:** `Extract the city from: {input}` returns `Lisbon`.
2. **Chain step 2:** `Write one line of travel advice for {input}` receives `Lisbon` and returns the advice.
3. Testing step 1 alone on 20 messages is easy; testing the combined prompt is harder.
4. For a shaky step, run it 5 times at temperature 0.7: answers `Lisbon, lisbon, Lisbon, Porto, Lisbon`. After normalising, `lisbon` wins 4 of 5.
5. Cost: step 1 now costs 5 calls instead of 1. **You** decide if the reliability gain earns that.

## In practice: the example that taught the wrong lesson

```mermaid
flowchart TD
  A["Task"] --> B{"One clear step?"}
  B -->|yes| C["Single prompt, add examples if the format drifts"]
  B -->|no| D{"Are the steps known in advance?"}
  D -->|yes| E["Chain: one prompt per step, check between steps"]
  D -->|no| F["Agent loop with limits, E04-04"]
  C --> G["Measure on the golden set"]
  E --> G
  F --> G
```

**A failure worth knowing (illustrative).** A classifier prompt has six examples, and the last four are all `refund`. In production it says `refund` far too often. Models pick up patterns you did not intend: the share of each label, the order, even the length of the examples. Balance the labels, shuffle the order, and test a second ordering. If the score moves a lot, you were measuring the order.

**Check between the steps.** Chains multiply errors. Three steps that are each right 95% of the time are all right only `0.95 ** 3 = 86%` of the time. The advantage of a chain is that you can put a cheap check after each step and stop early, so use it.

**Other shapes worth knowing.** *Routing* sends each input to a specialised prompt (E08-01). *Parallel calls* split independent parts and join the results. *Evaluator and optimiser* has one call write, another criticise, and the first revise, with a limit on rounds. All of these are ordinary code around model calls, and that is their strength: you decide the path.

**Self-consistency has a blind spot.** If the model is wrong in the same way every time, five votes give you a confident wrong answer. Voting removes *random* errors, not systematic ones.

**Before you ship, ask:** Do the examples match the real mix of inputs? What does the extra step buy, in points on the golden set? What is the total latency of the chain?

## Common mistakes

- Few-shot examples that all look alike.
- Examples that contradict the instruction.
- One giant prompt for a task that has natural steps.
- Using self-consistency on tasks with no single short answer.
- Forgetting that every chained step multiplies latency and cost.

<details>
<summary>Optional deep dive</summary>

Reasoning prompts (asking the model to think step by step) can improve accuracy on multi-step problems and increase tokens used. Measure with a golden set before you adopt one.

</details>

## Summary and key takeaways

- Build prompts from tested functions, not typed strings.
- Few-shot: cover hard cases.
- Chains trade calls for debuggability.
- Self-consistency trades cost for reliability.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)
- [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171)

See also: [AI Odyssey: prompt engineering basics](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/01-prompt-engineering-basics) · [AI Odyssey: advanced prompting techniques](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/02-advanced-prompting-techniques)

---
Previous: [E03-01 Prompts as versioned artifacts](../01-prompts-as-versioned-artifacts/README.md) · Module: [E03 Prompts and context](../README.md) · Next: [E03-03 Defending your prompts](../03-defending-your-prompts/README.md)
