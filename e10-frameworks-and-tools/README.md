# E10: Frameworks and tools

In E01 to E09 you built every part yourself, so that you know what is inside. Now you build with the tools that job adverts and teams name: a vector database, LangChain, LangGraph, the Model Context Protocol (MCP), OpenTelemetry, and LoRA with PEFT and TRL. Each lesson also says what the tool hides, and what happened when we ran the code with a real model.

| Lesson | Title | Time |
|---|---|---|
| [E10-01](01-embeddings-and-vector-database/README.md) | Real embeddings and a vector database | 60 min |
| [E10-02](02-rag-with-langchain/README.md) | RAG with LangChain | 70 min |
| [E10-03](03-agents-with-langchain/README.md) | Agents with LangChain | 70 min |
| [E10-04](04-workflows-with-langgraph/README.md) | Workflows with LangGraph | 75 min |
| [E10-05](05-memory-and-several-agents/README.md) | Memory and several agents | 70 min |
| [E10-06](06-your-own-mcp-server/README.md) | Your own MCP server | 75 min |
| [E10-07](07-tracing-and-evaluating/README.md) | Tracing and evaluating with standard tools | 70 min |
| [E10-08](08-finetune-with-lora/README.md) | Fine-tune with LoRA and serve it | 90 min |
| [E10-09](09-framework-or-plain-code/README.md) | Framework or plain code? | 60 min |

**This module is different.** Its labs install real packages (E01 to E09 need none). The versions are pinned in each `requirements.txt` and were tested on 2026-12-26 with Python 3.11 and 3.14 (E10-08 with 3.11). The checks need no key, no money and no graphics card: a scripted model answers. `live.py` runs the same code with a real model.

**If you already know E01 to E09:** take the lessons in order; E10-02 to E10-07 build on each other. E10-08 can be read alone after module E05.

**Things here will age.** While we built the module, three tools we knew had moved or no longer worked together (E10-09 names them). If a newer version breaks a lab, the pinned one still works; the ideas last longer than the names.

**Which tool for what:**

| Question | Lesson |
|---|---|
| How do I find texts by meaning? | E10-01 |
| How do I answer from documents with a framework? | E10-02 |
| How do I let a model use tools, with limits and approval? | E10-03 |
| How do I run work that waits for people and survives a restart? | E10-04 |
| When do several agents or a memory help? | E10-05 |
| How do I offer my own data to any AI application? | E10-06 |
| Why did my agent do that, and is it getting better? | E10-07 |
| How do I train a small model on my examples? | E10-08 |
| Do I need a framework at all? | E10-09 |

**Agentic Engineering overlap (linked, not repeated):** [M07 Orchestration](https://github.com/NirajTarway/agentic-engineering/tree/main/m07-orchestration) uses the same tools to run *coding* agents. Here they are parts of a product.

**Book companion:** [Chip Huyen, *AI Engineering*](https://huyenchip.com/books/) (reading companion; this course does not copy it). See also [REFERENCES.md](../REFERENCES.md).

Next: [the capstone](../capstone/README.md)
