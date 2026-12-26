# E04-05: Evaluating and bounding agents

> **Learning objectives.** After this lesson you can:
> - Score agent runs on success, steps, tool errors and loops.
> - Detect a stuck agent from its trace.
> - Summarise many runs into numbers a release gate can use.
>
> **Prerequisites:** [E04-04](../04-agent-patterns-for-products/README.md), [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md) · **Time:** about 45 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab uses `fakellm`, a deterministic stand-in for a model.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How many runs until you see the rare loop?](images/picture.png)

A loop that happens in 2% of runs is probably invisible in 20 runs. You need about 150 to be 95% sure of seeing it.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/05-evaluating-and-bounding-agents/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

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

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| The failure happens in | Seen in 20 runs | Seen in 100 runs | Runs to be 95% sure |
| --- | --- | --- | --- |
| 10.0% | 88% | 100% | 29 |
| 5.0% | 64% | 99% | 59 |
| 2.0% | 33% | 87% | 149 |
| 1.0% | 18% | 63% | 299 |
| 0.5% | 10% | 39% | 598 |

- "We tested it and it never looped" means little without the number of runs.
- Rule of three: no failure in n runs means the true rate is probably below 3/n.
- Rare and expensive failures need a hard limit in code, because testing will not find them all.

**Where this picture is wrong:** Every run is a fair sample of real use. If your test tasks are easier than reality, you see even less.
<!-- end results -->

## In practice: the agent that said it was finished

```mermaid
flowchart LR
  T["Fixed task set"] --> R["Run each task several times"]
  R --> J["Trajectories"]
  J --> A["Outcome: did the world change correctly?"]
  J --> B["Path: steps, errors, loops, cost"]
  A & B --> G{"Release gate"}
```

**A failure worth knowing (illustrative).** An agent reports "I have cancelled the order." The text matches, so the run counts as a success. The cancel tool had returned an error two steps earlier. Check the **state**, not the sentence: after the run, look the order up and see whether it is cancelled. For each test task, write down the end state you expect and compare it with a database, a file or a fake service that you reset before every run.

**Loops can wear a disguise.** The lab spots the same call repeated in a row. Real agents also alternate, A, B, A, B, or change one word of a search each time. A simple addition is to count how often any single `(tool, argument)` pair appears in the whole run, plus a limit on cost and time whatever the pattern.

**Judge the path as well.** Two runs can reach the right answer while one of them read a file it had no business opening. List actions that must *never* appear in a trace, and fail the run if one does.

**Run enough times.** Agents vary more than single prompts. Three good runs out of three are still consistent with a true success rate of 50% (`0.5 ** 3` is 12.5%, about one chance in eight).

**Before you ship, ask:** How do we verify the end state? Which actions must never appear? What does the most expensive 5% of runs cost?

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

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/05-evaluating-and-bounding-agents/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (links opened and returned a page; contents not re-read in full).

- [Building effective agents (Anthropic engineering blog)](https://www.anthropic.com/engineering/building-effective-agents)
- [Chip Huyen: AI Engineering (book page)](https://huyenchip.com/books/)

See also: [AI Odyssey: agent loops](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/02-agent-loops-react-planning) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)) · [Agentic Engineering: M06-06 loops and stop conditions](https://github.com/NirajTarway/agentic-engineering/tree/main/m06-harnesses-loops/06-loops-and-stop-conditions)

**With real tools:** [E10-03 agents with LangChain](../../e10-frameworks-and-tools/03-agents-with-langchain/README.md)

---
Previous: [E04-04 Agent patterns for products](../04-agent-patterns-for-products/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E04-06 Better retrieval: rewrite, fuse, re-rank](../06-better-retrieval/README.md)
