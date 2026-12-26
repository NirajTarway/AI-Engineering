# E10-07: Tracing and evaluating with standard tools

> **Learning objectives.** After this lesson you can:
> - Record every model and tool call of an agent as OpenTelemetry spans.
> - Evaluate the path of an agent as well as its answer.
> - Choose between LangSmith, Langfuse, Phoenix, Ragas and DeepEval by the job you have.
>
> **Prerequisites:** [E10-04](../04-workflows-with-langgraph/README.md), [E02-05](../../e02-evaluation/05-evaluating-a-whole-application/README.md), [E08-02](../../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) · **Time:** about 70 minutes · **Tools:** Python 3.11+, OpenTelemetry SDK 1.46.2 and LangChain 1.7.1. No key, no account, nothing leaves your computer.

## Why it matters

In E08-02 you wrote your own trace format. Real systems use a shared one, so that your agent, your web server and your database appear in the same picture. That standard is **OpenTelemetry**. And in E02-05 you scored answers. An agent also has a *path*: it can give the right answer after reading a file it had no business reading, or the right-sounding answer without looking anything up.

## Intuition

A trace is a restaurant bill with times: who ordered what, in which order, how long each dish took, and what it cost. The evaluation is the guest book. You need both. The guest book says that the evening was bad; the bill shows that the soup took forty minutes.

## Concepts

- **Span:** one piece of work with a start, an end, attributes and a parent. **Trace:** the tree of all spans of one request.
- **GenAI semantic conventions:** agreed names such as `gen_ai.request.model` and `gen_ai.usage.input_tokens`. They are still in development, and in 2026 they moved to a repository of their own: expect changes.
- **Callback handler:** LangChain calls its methods whenever a model, a tool or a step starts and ends.
- **Exporter:** sends finished spans somewhere: to memory in the lab, to a service in production.
- **Trajectory check:** did the needed calls happen, in order, and none of the forbidden ones?
- **Regression gate:** a case that passed before must not fail now.

## Walkthrough

The question "Where is A100? I live at 5 Main Street." with the scripted model:

| Span | Parent | Tokens in, out (toy count) |
|---|---|---|
| `chat fake-chat` | `invoke_agent` | 21, 3 |
| `execute_tool order_status` | `invoke_agent` | |
| `chat fake-chat` | `invoke_agent` | 25, 3 |
| `invoke_agent` | none | |

1. LangChain reported 7 runs. Four became spans; three are inner steps of the framework. Your handler still remembers their parents, or the tree would fall apart.
2. The whole request read 46 tokens and wrote 6. The second call read everything again: long conversations get expensive because of this.
3. The word "Main Street" is in no span. With `capture_text=True` it is in two.
4. If the tool raises `KeyError('Main Street')`, the span says `error.type = KeyError` and nothing more. OpenTelemetry's own `record_exception` would have stored the text.

## What it hides

LangChain itself can send full traces to LangSmith, its maker's service. It takes nothing but environment variables (`LANGSMITH_TRACING=true` and a key), and then prompts, customers' texts and tool results leave your computer. That is practical, and it is a decision about personal data. Find out who made it. The labs set the variable to `false`.

## With a real model

This is where tracing pays. `live.py` runs three cases and prints path problems, seconds and tokens. **Qwen3-1.7B** on a laptop, once answering directly and once with its reasoning step switched on (2026-12-26; the computer was busy, so compare the seconds only with each other):

| Case | Direct | With reasoning |
|---|---|---|
| Where is A100? | "The order A100 has not been found." No tool call. **Wrong** | looked up, "has been shipped" |
| Has A200 arrived? If not, cancel it. | "Let me look that up for you." No tool call. **Not done** | looked up, "No cancellation is needed" |
| Please cancel A100. | cancelled | cancelled |
| Cases passed | **1 of 3** | **3 of 3** |
| First model call | 12 to 28 tokens, 2 to 3 s | 144 to 194 tokens, 22 to 29 s |

Look at the first answer: a clear, confident sentence about an order the model never looked up. A check of the text alone needs the right answer at hand. The path check needs no such thing: `missing call order_status`.

The reasoning step fixed all three cases and wrote several times as many tokens. Whether that is worth it is now a question with numbers. Three cases are a hint and not a proof, and we can show it. We ran the same three cases again in [Ollama](https://ollama.com), same model, reasoning on. This time it passed **2 of 3**: for "Has A200 arrived? If not, cancel it." it looked up the order, and then answered "A200 has been delivered. It has been cancelled." It really had called `cancel_order`, and the path check said so: `forbidden call cancel_order`. Had we stopped after the first run, we would have released it. Take 30 cases of your own, and run each more than once.

Your own run: set `LLM_MODEL` (and `LLM_BASE_URL`) as described in [live/README.md](../../live/README.md), then `python live.py` in the lab folder. Other models give other results.

## In practice: the dashboard full of customers' addresses

```mermaid
flowchart TB
  A["invoke_agent"] --> B["chat: asks for a tool"]
  A --> C["execute_tool order_status"]
  A --> D["chat: answers"]
  B & C & D --> E["Exporter"]
  E --> F["Where is the time, where are the tokens?"]
  A --> G["Path and answer"]
  G --> H{"Checks + baseline"}
  H -- something broke --> X["Do not release"]
  H -- fine --> Y["Release"]
```

**A failure worth knowing (illustrative).** A team switches on tracing with full texts to find a bug. The bug is fixed the same day; the switch stays on. Eight months later a customer asks for their data to be deleted. The database takes a minute. The trace store holds their address in 300 prompts, in a service with its own backups. Record names, times, token counts and ids by default. Record texts for a short time, for a reason, with a date on which it ends.

**Which tool for which job?** (Looked at on 2026-12-26; check licences and terms yourself.)

| Job | Well-known tools | Good to know |
|---|---|---|
| See traces, compare versions, collect feedback | **LangSmith** | by the makers of LangChain; a hosted service first of all |
| The same, on your own servers | **Langfuse**, **Phoenix** | both can be self-hosted; both understand OpenTelemetry |
| Ready-made metrics for RAG | **Ragas** | for example faithfulness and context recall; most use a model as the judge |
| Tests in the style of pytest | **DeepEval** | many metrics; many also use a judge |
| Traces beside the rest of your system | any OpenTelemetry backend | the reason to use the standard names |

A metric that uses a judge is itself a model with mistakes. Before you trust "faithfulness 0.87", compare it with people on 50 cases (E02-03). And count its cost: a judge that reads every answer can cost more than the answer.

**Before you ship, ask:** Who can read the traces, and for how long? Which call must *never* appear in a path? Does a release stop when a case that worked fails?

## Common mistakes

- Recording prompts "for now".
- Checking only the final text: "I have looked it up" is not a look-up.
- An average as the gate: it can rise while an important case breaks.
- A span for every inner step: nobody finds the slow call among 200 spans.
- Demanding one exact path when several are fine. Ask for what must and must not happen.

<details>
<summary>Optional deep dive</summary>

You do not have to write the handler yourself. There are ready-made instrumentations for LangChain, for example OpenInference (by the makers of Phoenix), and Langfuse and LangSmith bring their own. Writing one once shows you what they record, which attributes to switch off, and why a tree sometimes falls into pieces: a run whose parent nobody remembered.

</details>

## Summary and key takeaways

- Use OpenTelemetry's names: your traces then fit anywhere.
- No private text by default, not even in errors.
- Judge the path and the answer.
- A gate looks at cases that broke, not at an average.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e10-frameworks-and-tools/07-tracing-and-evaluating/lab.ipynb)

**Say it aloud:** [interview questions for E10](../../study/interview/e10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page). Frameworks change quickly: the pages may describe a newer version than this lab's `requirements.txt`.

- [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai)
- [LangSmith observability](https://docs.langchain.com/langsmith/observability)
- [Self-hosting Langfuse](https://langfuse.com/self-hosting)
- [What is Phoenix?](https://arize.com/docs/phoenix)
- [Ragas documentation](https://docs.ragas.io/en/stable/)

See also: [AI Odyssey: evaluating LLM applications](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/07-evaluating-llm-applications) ([being written; read this until then](../../WHILE_YOU_WAIT.md#evaluating-llm-applications))

---
Previous: [E10-06 Your own MCP server](../06-your-own-mcp-server/README.md) · Module: [E10 Frameworks and tools](../README.md) · Next: [E10-08 Fine-tune with LoRA and serve it](../08-finetune-with-lora/README.md)
