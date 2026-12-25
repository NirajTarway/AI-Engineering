# E04-04: Agent patterns for products

> **Learning objectives.** After this lesson you can:
> - Run a model-driven loop with an action format, a tool allowlist and a step limit.
> - Turn tool errors into observations the model can react to.
> - Keep a bounded memory of recent steps.
>
> **Prerequisites:** [E03-02](../../e03-prompts-and-context/02-prompt-patterns-that-matter/README.md). · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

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
3. Model replies `FINAL: 42`. The loop returns `{status: done, answer: 42, steps: 1}`.
4. If instead the model says `ACTION: delete | everything`, `delete` is not in the allowlist: the observation is `error: unknown tool delete` and **nothing runs**.
5. If the model keeps calling tools, after 5 steps the loop stops with `step_limit`.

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

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Building effective agents (Anthropic engineering blog)](https://www.anthropic.com/engineering/building-effective-agents)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)

See also: [AI Odyssey: agent loops, ReAct and planning](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/02-agent-loops-react-planning) · [AI Odyssey: tool use and function calling](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/01-tool-use-function-calling)

---
Previous: [E04-03 RAG in production](../../e04-rag-and-agents/03-rag-in-production/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-05 Evaluating and bounding agents](../../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md)
