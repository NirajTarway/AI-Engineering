# E10-09: Framework or plain code?

> **Learning objectives.** After this lesson you can:
> - Compare a plain, a LangChain and a LangGraph version of the same agent with one test suite.
> - Place the other well-known frameworks: what each is built for.
> - Write a decision that names what would make you change it.
>
> **Prerequisites:** [E10-02](../02-rag-with-langchain/README.md) to [E10-07](../07-tracing-and-evaluating/README.md), [E01-03](../../e01-foundations/03-planning-an-ai-product/README.md) · **Time:** about 60 minutes · **Tools:** Python 3.11+, LangChain 1.7.1 and LangGraph 1.3.6. No key: `check.py` uses a scripted model.

## Why it matters

Interviewers ask "which framework do you use?". The better question is "which one does this product need, if any?". A framework saves work today and costs work at every upgrade. This lesson compares three versions of one agent with numbers, shows the wider landscape, and ends with a decision you can defend.

## Intuition

Do you rent a furnished flat, buy furniture, or build it? Furnished is fastest, until you want another kitchen. Building fits exactly, and you are your own carpenter for ever. Nobody can answer this without knowing how long you will stay and what you need. The same is true here.

## Concepts

- **Framework:** gives you the structure; you fill in parts (LangChain).
- **Runtime:** runs long, stateful work: stores it, pauses it, continues it (LangGraph).
- **Harness:** a ready agent with files, planning and sub-agents, which you configure (Deep Agents, Claude Agent SDK).
- **SDK of a provider:** the shortest way to one provider's models.
- **Dependency:** every installed package is code from someone else that can break or be attacked.
- **Seam:** the place where you could take the framework out again.

## Walkthrough

The same agent, two tools, five cases, a scripted model:

| | Plain loop | LangChain | LangGraph |
|---|---|---|---|
| Cases passed | 5 of 5 | 5 of 5 | 5 of 5 |
| Model calls | 10 | 10 | 10 |
| Lines of code | 21 | 12 | 23 |
| Packages behind it | 34 | 40 | 39 |
| Seconds to import | 0.8 | 2.9 | 2.7 |
| Stops a stubborn model after | 4 calls | 4 calls | 4 calls |
| If the model times out | exception | exception | exception |

1. All three behave the same: the framework does not make the agent better.
2. LangChain is shortest. The plain loop is 9 lines longer, and every line is yours to read and to debug.
3. The graph is longest here. It pays off when a run must wait or survive a restart (E10-04); this one does neither.
4. Import time depends on the computer. It matters for short-lived functions in the cloud and not for a server.

## What it hides

The packages behind the package. `pip install langchain` is one line; behind it stand 40 installed packages (counted on 2026-12-26 with this lab's versions). Even the "plain" version stands on 34, because it uses `langchain-core` for its messages and its model client. Truly plain, with only the standard library, is `livellm.py` in this course's `live/` folder.

## With a real model

`live.py` runs the five cases with all three versions. With **Qwen3-1.7B** answering directly, without a reasoning step (2026-12-26):

| Version | Cases passed | Model calls | The cases that failed |
|---|---|---|---|
| plain | 2 of 5 | 8 | the three about orders |
| LangChain | 2 of 5 | 8 | the same three |
| LangGraph | 2 of 5 | 8 | the same three |

This table is the lesson. The framework changed **nothing**. The model skipped the tool call in the same cases every time (E10-07 shows why, and what helped). If your agent is not good enough, exchanging the framework is the wrong repair. Look at the model, the tools' descriptions and the prompt first.

Your own run: set `LLM_MODEL` (and `LLM_BASE_URL`) as described in [live/README.md](../../live/README.md), then `python live.py` in the lab folder. Other models give other results.

## In practice: the upgrade that took a week

```mermaid
flowchart TD
  A{"Must a run wait for people,<br/>survive restarts, or branch?"} -- yes --> G["LangGraph<br/>or another runtime"]
  A -- no --> B{"Many providers, or ready-made<br/>limits, approval, summaries?"}
  B -- yes --> L["LangChain<br/>or another framework"]
  B -- no --> P["Plain code and one client"]
  G & L & P --> T["The same tests decide"]
```

**A failure worth knowing (illustrative).** A product was built on a framework's early version. Prompts, tools and tests were all written in its classes. When version 1.0 arrived, half of the names had moved. The upgrade took a week, and nobody could say whether the agent still behaved the same, because the tests had to be rewritten, too. Compare the lab: prompt, tools and cases are plain Python in `tools_and_cases.py`, and three frameworks can use them. **Keep what is yours free of what is theirs.**

**It really does move.** While we built this module (December 2026), three things we knew from earlier were gone or no longer worked together: `create_react_agent` had been replaced by `create_agent`, `langchain-mcp-adapters` could not be installed with the new MCP SDK, and a new `tokenizers` broke Chroma's embedding model.

**The landscape** (from each project's own page or PyPI entry, read on 2026-12-26; we ran only the first three):

| Name | What it says it is for |
|---|---|
| **LangChain** 1.7 | agents and integrations with many providers |
| **LangGraph** 1.3 | stateful workflows and agents with several actors |
| **Chroma, MCP, OpenTelemetry** | not frameworks: a database and two standards you can use with any of them |
| **LlamaIndex** 0.14 | connecting models with your data |
| **OpenAI Agents SDK** 0.30 | agents, by OpenAI |
| **Claude Agent SDK** 0.2 | the agent behind Claude Code, as a library |
| **Google ADK** 2.17 | Google's Agent Development Kit |
| **Microsoft Agent Framework** 1.29 | agents for Python and .NET; new users of AutoGen are sent here |
| **CrewAI** 1.15 | teams of agents with roles |
| **Pydantic AI** 2.84 | agents built around typed data |
| **smolagents** 1.26 | a very small library; its agents write Python code to call tools |
| **DSPy** 3.5 | you write the task and the metric, and it optimises the prompts |
| **Deep Agents** 0.7 | a ready harness on top of LangGraph, with files and planning |

You do not have to learn them all. They share the ideas of this course: a loop, tools with schemas, state, limits, traces. Whoever has written the loop once can read a new one in an afternoon.

**Before you ship, ask:** Could we leave this framework in a week? Do our tests run without it? Who reads its release notes?

## Common mistakes

- Choosing by the number of stars.
- Choosing because the first demo was fast.
- Writing your own framework by accident: a loop, then retries, then storage, then ...
- Mixing two frameworks for one agent.
- Upgrading without a test suite, or never upgrading.

<details>
<summary>Optional deep dive</summary>

A good seam is small: one function `ask(question) -> {"answer", "model_calls"}`, as in the lab. Behind it anything may change. The same holds for models: if your code says `model.invoke(...)` in 40 places, wrap it. The gateway of E08-01 is this idea for a whole company.

</details>

## Summary and key takeaways

- All three versions can be equally good: compare them with the same tests.
- Use a runtime when runs must wait, branch or survive.
- Keep prompts, tools and tests free of the framework.
- Write down what would change your mind.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/09-framework-or-plain-code/lab.ipynb)

**Say it aloud:** [interview questions for E10](../../study/interview/e10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page). Frameworks change quickly: the pages may describe a newer version than this lab's `requirements.txt`.

- [LangChain: runtimes, frameworks and harnesses](https://docs.langchain.com/oss/python/concepts/products)
- [Anthropic: building effective agents (on when a framework helps)](https://www.anthropic.com/research/building-effective-agents)
- [Microsoft AutoGen, with its note for new users](https://github.com/microsoft/autogen)

See also: [AI Odyssey: agent frameworks and MCP](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp) ([being written; read this until then](../../WHILE_YOU_WAIT.md#mcp))

---
Previous: [E10-08 Fine-tune with LoRA and serve it](../08-finetune-with-lora/README.md) · Module: [E10 Frameworks and tools](../README.md) · Next: [Capstone a document Q&A product, from brief to release gate](../../capstone/README.md)
