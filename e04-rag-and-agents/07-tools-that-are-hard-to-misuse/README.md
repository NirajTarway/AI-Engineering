# E04-07: Tools that are hard to misuse

> **Learning objectives.** After this lesson you can:
> - Describe a tool with a schema and check every argument before running it.
> - Require approval for tools that change something, and make retries safe.
> - Explain what MCP standardises and what it leaves to you.
>
> **Prerequisites:** [E04-04](../04-agent-patterns-for-products/README.md), [E04-05](../05-evaluating-and-bounding-agents/README.md) · **Time:** about 65 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How often does a retry pay a refund twice?](images/picture.png)

A lost reply looks like a failure, so the agent tries again. Without a key, every lost reply is a refund paid twice.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/07-tools-that-are-hard-to-misuse/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

In E04-04 a tool took one string. Real tools take several typed arguments, and some of them send money or email. The model fills in those arguments, and now and then it will invent a field, swap two values or call the same tool twice. You cannot prompt this away. You can build tools that refuse bad calls, ask before acting and survive being called twice.

## Intuition

Think of a petrol pump. The diesel nozzle does not fit a petrol car, so the mistake is impossible rather than forbidden. Good tools work the same way: the shape of the interface prevents the error, and what cannot be prevented is stopped at a gate before anything happens.

## Concepts

- **Tool description:** the name, purpose and arguments the model sees. It is a prompt: write it for a new colleague, with units and an example.
- **Schema:** the allowed arguments, their types, which are required, and permitted values (an *enum*).
- **Native tool calling:** many model APIs accept a list of schemas and return a structured call instead of free text such as `ACTION: ...`. The arguments are still written by the model, so you still check them.
- **Side effect:** a change in the world (an email, a refund, a deleted row). Reading is not a side effect.
- **Approval gate:** code that asks a person, or a strict rule, before a side effect runs.
- **Idempotency key:** a unique label for one intended action. If the same key arrives twice, return the first result and do nothing.
- **MCP (Model Context Protocol):** an open standard for offering tools and data to AI applications, so that one connector works in many of them. It standardises the *plug*, not the *trust*: a server you did not write is untrusted code and untrusted text.

## Walkthrough

An agent has two tools: `find_order(order_id)` and `refund(order_id, cents, reason)`, where `reason` must be `late`, `damaged` or `other`.

1. The model proposes `refund(order_id=17, amount="20 euros")`. The check returns `missing: cents`, `missing: reason`, `unknown: amount` and `wrong type: order_id`, because order ids are strings here. **Nothing ran.** The model reads the list and tries again.
2. The next proposal is `refund(order_id="A17", cents=2000, reason="late")`. It is valid. `refund` has a side effect, so the gate shows a person exactly those three values, and they approve.
3. The refund runs. The network drops before the reply arrives, and the agent tries again with the **same key**, `refund-A17-1`. The toolbox finds the key and returns the first result. The customer is refunded once.
4. Look at the name `cents`. An argument called `amount` invites `20`, `20.00` and `20 euros`. `cents`, an integer, allows only one reading.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Replies lost | Extra refunds without a key | With a key | No reply at all after 3 retries |
| --- | --- | --- | --- |
| 0.1% | 10 | 0 | 0.0000 |
| 1.0% | 101 | 0 | 0.0001 |
| 5.0% | 526 | 0 | 0.0625 |

- Without a key, retrying repairs the display and breaks the money.
- With a key the number of double refunds is zero, whatever the network does.
- "At least once" plus a key gives "exactly once" for the customer.

**Where this picture is wrong:** Only replies get lost here, never requests, and the tool keeps the keys for ever. Real systems keep them for some days: retry within that time.
<!-- end results -->

## In practice: the tool that did exactly what it was told

```mermaid
flowchart TD
  C["Model proposes a call"] --> K{"Known tool?"}
  K -->|no| E["Error the model can read"]
  K -->|yes| V{"Arguments fit the schema?"}
  V -->|no| E
  V -->|yes| S{"Side effect?"}
  S -->|no| R["Run"]
  S -->|yes| D{"Key already used?"}
  D -->|yes| P["Return the stored result"]
  D -->|no| A{"Approved?"}
  A -->|no| E
  A -->|yes| R
```

**A failure worth knowing (illustrative).** A tool is called `update_customer(id, data)`, where `data` is free-form. Asked to "remove the old phone number", the model sends `{"phone": ""}` for one customer and, on another day, a full record with six fields blank. Both calls are valid. A general tool gives the model room to be wrong. `clear_phone(customer_id)` cannot blank an address. **Prefer a few narrow tools to one powerful one.**

**Approval must be readable.** "Allow tool call? yes/no" trains people to press yes. Show what will happen in plain words: "Refund 20.00 to order A17, reason: late". Ask rarely: people who approve fifty times an hour are not checking. Set limits in code instead (refunds under 10.00 run by themselves, above 200.00 never do).

**Check permission in the tool, not in the prompt.** The tool runs with the rights of *this user*, never with an administrator's. Then an agent that has been tricked still cannot read someone else's order.

**A third-party tool can talk to your model.** Its description and its results go into the prompt, so they can carry an injection (E03-03). Before you connect an MCP server, read what it offers, enable only what you need, fix the version, and give it the smallest possible access.

**Fewer tools, better choices.** Every description takes up context and adds a chance to pick wrongly. If two tools are often confused, merge or rename them, and measure the change with E04-05.

**Before you ship, ask:** What is the worst single call this agent can make? What happens if it is made twice? Could a colleague use the tool correctly from its description alone?

## Common mistakes

- Trusting arguments because the API returned valid JSON.
- Letting unknown arguments pass silently.
- Treating `True` as the number 1 (in Python, `isinstance(True, int)` is true).
- Asking for approval *after* the action.
- Retrying a side effect without a key.

<details>
<summary>Optional deep dive</summary>

The lab stores results in memory. A real system stores the key in the same database transaction as the action, or a crash between the two loses the record. Keys also need an owner: the application should create one per *intended action*, not the model, which may happily invent a new key for each retry.

</details>

## Summary and key takeaways

- A schema turns silent mistakes into readable errors.
- Narrow tools and clear names prevent more than warnings do.
- Side effects need approval first and a key for retries.
- MCP standardises the connection, not the trust.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e04-rag-and-agents/07-tools-that-are-hard-to-misuse/lab.ipynb)

**Say it aloud:** [interview questions for E04](../../study/interview/e04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-25 (the first and third were read in part; the second was opened only).

- [Building effective agents (Anthropic; see the appendix on tools)](https://www.anthropic.com/engineering/building-effective-agents)
- [Model Context Protocol: introduction](https://modelcontextprotocol.io/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

See also: [AI Odyssey: agent frameworks and MCP](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/04-agent-frameworks-mcp) ([being written; read this until then](../../WHILE_YOU_WAIT.md#mcp)) · [Agentic Engineering: M07-04 tools and MCP in practice](https://github.com/NirajTarway/agentic-engineering/tree/main/m07-orchestration/04-tools-and-mcp-in-practice)

**With real tools:** [E10-06 your own MCP server](../../e10-frameworks-and-tools/06-your-own-mcp-server/README.md)

---
Previous: [E04-06 Better retrieval: rewrite, fuse, re-rank](../06-better-retrieval/README.md) · Module: [E04 RAG and agents as products](../README.md) · Next: [E05-01 Prompt, RAG or finetune?](../../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md)
