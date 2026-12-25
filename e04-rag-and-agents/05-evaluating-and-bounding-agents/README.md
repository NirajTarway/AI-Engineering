# E04-05: Evaluating and bounding agents

> **Learning objectives.** After this lesson you can:
> - Score agent runs on success, steps, tool errors and loops.
> - Detect a stuck agent from its trace.
> - Summarise many runs into numbers a release gate can use.
>
> **Prerequisites:** [E04-04](../04-agent-patterns-for-products/README.md), [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md). · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

## Why it matters

An agent that works once is a demo. Because runs differ and a single failure can be expensive, you need numbers over many runs: how often it succeeds, how many steps it takes, how often tools fail and whether it loops. These feed the same release gates as the rest of the product.

## Intuition

Judge an agent like a delivery driver: did the parcel arrive (success), how many stops did it take (steps), how often did it hit a locked door (tool errors), and did it circle the same block (loops)? A route you cannot replay is a route you cannot improve, so the trace from E04-04 is the raw data.

## Concepts

- **Trajectory:** one run's record: status, answer and the list of steps.
- **Success:** status `done` and the expected text in the answer.
- **Tool-error rate:** the share of steps whose observation starts with `error`.
- **Loop:** the same tool and argument called `repeat` times in a row.
- **Budget:** limits on steps (and, in real systems, tokens and time) that a run must respect.
- **Run-level summary:** success rate, mean steps, loop rate and mean tool-error rate across many trajectories.

## Walkthrough

Three runs of the task `6*7`.

1. Run A: 1 step, answer `42`: success, 0 errors.
2. Run B: 3 steps, one `error: unknown tool`, answer `42`: success, tool-error rate 1/3.
3. Run C: 5 steps all `calc | 1+1`, status `step_limit`: failure, **loop**.
4. Summary: success 2/3; mean steps 3; loop rate 1/3; mean tool-error rate (0 + 0.33 + 0)/3 = 0.11.
5. A gate rule such as `success >= 0.9 and loop rate == 0` blocks this release.

## Common mistakes

- Reporting success only.
- Ignoring cost: a correct answer after 40 steps may be a failure.
- Not detecting loops until the bill arrives.
- Judging from a few hand-picked runs.
- Letting the agent mark its own work as done.

<details>
<summary>Optional deep dive</summary>

Success itself can be judged by a rule (answer contains X), a test (the side effect happened) or a judge (E02-03). Prefer a check on the **outcome in the world** over what the agent says about itself.

</details>

## Summary and key takeaways

- Evaluate agents on many runs of a fixed task set.
- Track success, steps, tool errors and loops.
- Define loops and budgets in code.
- Feed the numbers into a release gate.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Building effective agents (Anthropic engineering blog)](https://www.anthropic.com/engineering/building-effective-agents)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: agent loops](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/02-agent-loops-react-planning) · [Agentic Engineering: M06-06 loops and stop conditions](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/06-loops-and-stop-conditions)

---
Previous: [E04-04 Agent patterns for products](../../e04-rag-and-agents/04-agent-patterns-for-products/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E05-01 Prompt, RAG or finetune?](../../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md)
