# E04-04: Agent patterns for products

> **Learning objectives.** After this lesson you can:
> - Run a model-driven loop with an action format, a tool allowlist and a step limit.
> - Turn tool errors into observations the model can react to.
> - Keep a bounded memory of recent steps.
>
> **Prerequisites:** [E03-02](../../e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![Why do long agent tasks fail?](images/picture.png)

Every step works 95% of the time, which sounds good. Ten steps in a row work only 60% of the time.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/04-agent-patterns-for-products/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

An agent lets a model choose steps and call tools. In a product, the danger is not that the loop is clever but that it is unbounded: it may call tools you did not intend, loop forever or burn money. The product-engineering of an agent is mostly limits, allowlists and logs.

## Intuition

An agent is a while-loop where the model decides what to do next. You wrap that loop like any risky process: a maximum number of iterations, a fixed set of permitted tools, errors turned into information, and a full trace of everything that happened.

## Concepts

- **Action format:** a rule the model must follow so your code can parse its choice: here `ACTION: tool | argument` or `FINAL: answer`.
- **Tool allowlist:** the dictionary of tools the agent may call. Anything else is refused, never executed.
- **Observation:** the result of a tool call, or an error message, fed back to the model.
- **Step limit:** the loop stops after N steps with status `step_limit`.
- **Trace:** a record of every action and observation, essential for debugging and evaluation.
- **Memory:** the history the model sees. Keep it bounded: only the last N items, or the context fills up.

## Walkthrough

Task: `What is 6 times 7?` Tools: `calc`.

1. Model replies `ACTION: calc | 6*7`.
2. The loop parses it, calls `calc('6*7')`, gets `42`, adds `calc(6*7) -> 42` to the history.
3. Model replies `FINAL: 42`. The loop returns status `done`, answer `42` and a trace with one step.
4. If instead the model says `ACTION: delete | everything`, `delete` is not in the allowlist: the observation is `error: unknown tool delete` and **nothing runs**.
5. If the model keeps calling tools, after 5 steps the loop stops with `step_limit`.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Per step | 5 steps | 10 steps | 20 steps | 20 steps, one repair each |
| --- | --- | --- | --- | --- |
| 90% | 59% | 35% | 12% | 82% |
| 95% | 77% | 60% | 36% | 95% |
| 98% | 90% | 82% | 67% | 99% |
| 99% | 95% | 90% | 82% | 100% |

- Reliability multiplies: small losses per step become large ones per task.
- Noticing a failed step and trying it once more is worth more than a slightly better model.
- Shorter plans are the cheapest improvement of all.

**Where this picture is wrong:** Steps fail independently, and a failed step is always noticed in the repaired line. A silent error is worse than any of these curves.
<!-- end results -->

## In practice: the agent that a script could replace

```mermaid
flowchart TD
  T["Task and memory"] --> M["Model chooses"]
  M -->|FINAL| D["Done"]
  M -->|ACTION| A{"Tool on the allowlist?"}
  A -->|no| E["Observation: error"]
  A -->|yes| X["Run the tool"]
  X --> O["Observation"]
  E --> L{"Steps left?"}
  O --> L
  L -->|yes| T
  L -->|no| S["Stop: step_limit"]
```

**A failure worth knowing (illustrative).** A team builds an agent to handle address changes. It works in 90% of runs. Its trace always shows the same three calls in the same order: find the customer, check the address, save. A fixed three-step script does the same job every time, for a fraction of the cost. **If you can draw the flowchart, write the flowchart.** Use an agent when the steps really depend on what is found along the way.

**Why long tasks are hard.** If each step succeeds 95% of the time, a 10-step task succeeds `0.95 ** 10 = 60%` of the time. You improve this with fewer steps, better tools, and checks that let the agent notice and repair a mistake. A cleverer prompt alone rarely does it.

**The observation is a prompt.** `error: 400` teaches the model nothing. `error: date must be YYYY-MM-DD, got 5 March` usually gets fixed on the next step. Write tool errors for the reader who will act on them, and shorten huge outputs before they flood the context.

**Three kinds of memory.** *Working memory* is the current context. *Long-term memory* is stored notes that you retrieve, much like RAG. What the model learned in training is the third, and you cannot edit it. Text stored in long-term memory can carry an injection into every later session, so treat it as untrusted.

**Before you ship, ask:** Could a fixed workflow do this? What is the success rate at the *longest* real task? What does the agent see when a tool fails?

## Common mistakes

- No step limit.
- Executing whatever tool name the model writes.
- Letting a tool error crash the loop instead of returning it as an observation.
- No trace, so failures cannot be reproduced.
- Giving the agent tools with side effects that no human approves.

<details>
<summary>Optional deep dive</summary>

Real agents often use native tool-calling formats from a provider, parallel tool calls and planning steps. The engineering rules stay the same: bound the loop, allowlist the tools, log everything, and put a human in front of irreversible actions.

</details>

## Summary and key takeaways

- An agent is a bounded loop around a model.
- Parse a fixed action format; refuse unknown tools.
- Errors are observations.
- Keep a trace and a bounded memory.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/04-agent-patterns-for-products/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Building effective agents (Anthropic engineering blog)](https://www.anthropic.com/engineering/building-effective-agents)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)

See also: [AI Odyssey: agent loops, ReAct and planning](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/02-agent-loops-react-planning) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)) · [AI Odyssey: tool use and function calling](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/01-tool-use-function-calling) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

**With real tools:** [E10-04 workflows with LangGraph](../../e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) · [E10-05 memory and several agents](../../e10-frameworks-and-tools/05-memory-and-several-agents/README.md)

---
Previous: [E04-03 RAG in production](../03-rag-in-production/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-05 Evaluating and bounding agents](../05-evaluating-and-bounding-agents/README.md)
