# E10-04: Workflows with LangGraph

> **Learning objectives.** After this lesson you can:
> - Describe a workflow as a graph with typed state, nodes and edges.
> - Loop with a limit, pause for a person, and continue after a restart.
> - Avoid doing a side effect twice when a node runs again.
>
> **Prerequisites:** [E10-03](../03-agents-with-langchain/README.md), [E04-04](../../e04-rag-and-agents/04-agent-patterns-for-products/README.md), [E09-05](../../e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) · **Time:** about 75 minutes · **Tools:** Python 3.11+, LangGraph 1.3.6 with its SQLite checkpointer. No key: `check.py` uses a scripted model.

## Why it matters

An agent decides its own next step. Many products need the opposite: *you* decide the steps, and the model fills in some of them. Draft, check, revise, ask a person, send. **LangGraph** is a library for such workflows. It is also what runs underneath LangChain's agents. Its real value shows on a bad day: the server restarts while 40 replies wait for approval, and none of them is lost.

## Intuition

A board game. The **state** is the board: everything that matters is on it. **Nodes** are the squares where something happens. **Edges** are the arrows; some of them have a sign "if the check fails, go back". After every move the game takes a photo of the board (a **checkpoint**). If the lights go out, you put the pieces back from the last photo and play on.

## Concepts

- **State:** a typed dictionary. A node gets it and returns only what changed.
- **Reducer:** says how an update is combined with the old value. Without one it is replaced; with `Annotated[list, operator.add]` it is added.
- **Conditional edge:** a function that looks at the state and returns the name of the next node.
- **Checkpointer:** saves the state after every step under a `thread_id`: in memory for tests, SQLite or PostgreSQL for real use.
- **`interrupt(value)`:** stops the run and shows `value` to a person. `Command(resume=...)` continues; its value becomes the result of `interrupt`.
- **Idempotent:** doing it twice has the same effect as doing it once.

## Walkthrough

A first draft that promises a date, then a good one:

1. Path: `draft, check, draft, check`, then the run waits. Two model calls.
2. The second prompt contains the bad draft and the names of its problems: `promises a date, no greeting`.
3. SQLite now holds 6 checkpoints of this thread. Your program may end.
4. A new process opens the same file. The person approves. Path: `..., approve, send`. The model is **not** asked again.
5. One mail in the outbox, 8 checkpoints. A second click on "approve" raises an error, because the thread is not waiting.

A draft that is good at once needs 4 checkpoints before the pause and 6 at the end.

## What it hides

**When a run continues, the interrupted node starts again from its first line**, not from the line of the `interrupt`. The library has to do this: it saved the state, not the inside of your function. So everything above `interrupt()` happens twice. The rule: ask first, act afterwards, in a node of its own, with a key that makes a repetition harmless.

## With a real model

`live.py` sends six customer messages through the graph. With **Qwen3-1.7B** without a reasoning step (2026-12-26), four drafts passed the rules at the first try. Two never did:

> **Customer:** Do you deliver tomorrow if I order now?
> **Third draft:** Hello! I'm glad you asked. Yes, we do deliver tomorrow if you order now. Just place your order and we'll ship it out as soon as possible.

Told three times that it `promises a date`, the model promised it three times, and the graph handed the case to a person. The limit did its job.

And one draft that **passed** all rules: *"The item should arrive within the next few days."* Nobody had told the model anything about the parcel. The rules look for forbidden words, not for invented facts. This is why a person still reads the draft, and why a rule check is a filter and not a judge (E02-02).

Your own run: set `LLM_MODEL` (and `LLM_BASE_URL`) as described in [live/README.md](../../live/README.md), then `python live.py` in the lab folder. Other models give other results.

## In practice: the e-mail that went out twice

```mermaid
flowchart LR
  S((start)) --> D["draft<br/>(model)"]
  D --> C["check<br/>(rules)"]
  C -- problems, under 3 drafts --> D
  C -- problems, 3 drafts --> G["give_up"]
  C -- fine --> A["approve<br/>(interrupt)"]
  A -- yes --> M["send<br/>(once per key)"]
  A -- no --> E((end))
  M --> E
  G --> E
```

**A failure worth knowing (illustrative).** A node sends a reminder to the manager and then calls `interrupt()` to wait for the decision. In the tests, someone clicks at once and nobody counts the mails. In production every manager gets the reminder twice: once before the pause and once when the node starts again. You can see it in exercise 3.

**The other half of the problem.** The mail server accepts the mail, and the connection breaks before it says so. The node fails, the run is repeated, and the mail goes out again. No framework can know whether it was sent. The lab's outbox takes a **key** and ignores a second mail with the same key. Payment services offer the same under the name *idempotency key*. Ask for it wherever a repetition hurts.

**When a graph is too much.** Three steps, no pause, no branch, done in two seconds: write a function. You need a graph when a run must survive a restart, wait for people, branch into parallel work, or be shown step by step.

**Before you ship, ask:** What happens if the process dies after each node? Which node has an effect outside, and what is its key? How long do we keep checkpoints, which hold customers' texts (E09-07)?

## Common mistakes

- Side effects above `interrupt()`.
- State in global variables or in the function: it is gone after a restart.
- A loop without a limit.
- `InMemorySaver` in production: a restart forgets everything.
- Changing the state's fields while old threads are still waiting: old checkpoints have the old shape.

<details>
<summary>Optional deep dive</summary>

Checkpoints also let you look back: `app.get_state_history(config)` lists every state of a thread, and you can continue from an older one. This is useful for "why did it do that?" and for trying a changed node on a real case. The same feature means that old checkpoints are personal data you must be able to delete.

</details>

## Summary and key takeaways

- You draw the path; the model fills in single steps.
- The state is stored after every step, so a run can wait and survive a restart.
- A node that was interrupted runs again from the top.
- Effects come after the pause, in their own node, with a key.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/04-workflows-with-langgraph/lab.ipynb)

**Say it aloud:** [interview questions for E10](../../study/interview/e10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page). Frameworks change quickly: the pages may describe a newer version than this lab's `requirements.txt`.

- [LangGraph: overview](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangGraph: interrupts, with the rules](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [LangGraph: persistence](https://docs.langchain.com/oss/python/langgraph/persistence)

See also: [AI Odyssey: agent frameworks and MCP](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp) ([being written; read this until then](../../WHILE_YOU_WAIT.md#mcp)) · [Agentic Engineering: M07-08 your own agent workflow in LangGraph](https://github.com/NirajTarway/agentic-engineering/tree/main/m07-orchestration/08-your-own-agent-workflow)

---
Previous: [E10-03 Agents with LangChain](../03-agents-with-langchain/README.md) · Module: [E10 Frameworks and tools](../README.md) · Next: [E10-05 Memory and several agents](../05-memory-and-several-agents/README.md)
