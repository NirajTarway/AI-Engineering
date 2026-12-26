<!-- made by tools/build_study.py from study/src/map.md and the lessons: do not edit here -->
# Learning map and study guide

Where to begin, in which order, and how to keep what you learned. In a hurry? Go to [your route](#pick-a-route). Interview next week? Go to [the interview route](#the-interview-route).

## How to study: prove it

Reading feels like learning, and is mostly recognising. In this course you prove each lesson to yourself, in four steps:

1. **Predict.** Look at the picture and the playground's question. Write your guess down *before* you move a slider.
2. **Build.** Do the lab until `check.py` is green: [in the browser](../SETUP.md#1-in-the-browser) or on your computer. Being stuck for twenty minutes is part of it. Then read the line that failed again, then the lesson, and only then the solution.
3. **Say it aloud.** Explain in two minutes what you built, and what surprised you. Then answer one [interview question](#all-lessons) of the module, with a number from your own lab.
4. **Repeat** after a day, a week and a month. The [flashcards](cards.html) count the days for you: download the file and open it in a browser.

If you cannot say it, you are not finished. If you can, go on, even if a detail is missing.

## A weekly rhythm

A lesson takes about an hour to read and build, and about half an hour for the exercises. Our guess, not a measurement:

| Day | 45 to 60 minutes |
|---|---|
| 1 | Lesson A: predict, read, start the lab |
| 2 | Lesson A: lab green, say it aloud |
| 3 | Flashcards (10 minutes), then lesson B: predict, read, start the lab |
| 4 | Lesson B: lab green, say it aloud |
| 5 | One exercise of each lesson, or the "In practice" question for a product you know |

Two lessons a week: 53 lessons take about half a year. Four a week: about three months.

## What builds on what

An arrow means "you will use this there".

```mermaid
flowchart TD
  E01["E01 Foundations"] --> E02["E02 Evaluation"]
  E01 --> E03["E03 Prompts and context"]
  E02 --> E04["E04 RAG and agents"]
  E03 --> E04
  E02 --> E05["E05 Fine-tuning decisions"]
  E02 --> E06["E06 Data sets"]
  E05 --> E06
  E04 --> E07["E07 Speed and cost"]
  E04 --> E08["E08 Architecture, feedback"]
  E07 --> E09["E09 Deploy and operate"]
  E08 --> E09
  E04 --> E10["E10 LangChain, LangGraph<br/>and other tools"]
  E09 --> CAP["Capstone"]
  E10 --> CAP
```

**E02 is the heart.** If you do only one module, do this one.

## Pick a route

| You want to ... | Route |
|---|---|
| **learn it all** | E01 to E10 in order, then the [capstone](../capstone/README.md) |
| **build a document assistant soon** | [E01-03](../e01-foundations/03-planning-an-ai-product/README.md), [E01-04](../e01-foundations/04-calling-models-well/README.md), [E02-01](../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md), [E03-04](../e03-prompts-and-context/04-building-context/README.md), [E04-01](../e04-rag-and-agents/01-retrieval-basics/README.md), [E04-02](../e04-rag-and-agents/02-evaluating-retrieval/README.md), [E04-03](../e04-rag-and-agents/03-rag-in-production/README.md), [E04-06](../e04-rag-and-agents/06-better-retrieval/README.md), [E10-01](../e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md), [E10-02](../e10-frameworks-and-tools/02-rag-with-langchain/README.md), then the [capstone](../capstone/README.md) |
| **build agents** | [E01-04](../e01-foundations/04-calling-models-well/README.md), [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md), [E03-03](../e03-prompts-and-context/03-defending-your-prompts/README.md), [E04-04](../e04-rag-and-agents/04-agent-patterns-for-products/README.md), [E04-05](../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md), [E04-07](../e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md), [E10-03](../e10-frameworks-and-tools/03-agents-with-langchain/README.md), [E10-04](../e10-frameworks-and-tools/04-workflows-with-langgraph/README.md), [E10-05](../e10-frameworks-and-tools/05-memory-and-several-agents/README.md), [E10-06](../e10-frameworks-and-tools/06-your-own-mcp-server/README.md), [E10-07](../e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **run AI in production** | [E01-04](../e01-foundations/04-calling-models-well/README.md), [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md), [E07-01](../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md), [E07-03](../e07-inference-and-cost/03-caching-exact-and-semantic/README.md), [E08-01](../e08-architecture-and-feedback/01-the-gateway/README.md), [E08-02](../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md), and all of E09 from [E09-01](../e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) to [E09-07](../e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **decide as a lead or product manager** | [E01-01](../e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md), [E01-03](../e01-foundations/03-planning-an-ai-product/README.md), [E02-01](../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md), [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md), [E05-01](../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md), [E05-02](../e05-finetuning-decisions/02-what-finetuning-costs/README.md), [E07-04](../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md), [E08-03](../e08-architecture-and-feedback/03-user-feedback-as-data/README.md), [E10-09](../e10-frameworks-and-tools/09-framework-or-plain-code/README.md): read, play, and skip the labs if you must |
| **train a small model** | [E02-04](../e02-evaluation/04-golden-sets-and-comparing-models/README.md), [E05-01](../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md), [E05-03](../e05-finetuning-decisions/03-preparing-finetuning-data/README.md), [E05-04](../e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md), [E06-01](../e06-dataset-engineering/01-auditing-a-dataset/README.md), [E06-02](../e06-dataset-engineering/02-curating-and-deduplicating/README.md), [E06-04](../e06-dataset-engineering/04-annotation-and-agreement/README.md), [E10-08](../e10-frameworks-and-tools/08-finetune-with-lora/README.md) |

Never used an LLM in code? Read the [free lessons](../WHILE_YOU_WAIT.md) on how they work first.

### The interview route

Two weeks, about an hour a day.

1. **Days 1 to 3:** read the [decision guides](decision-guides.md). For each, tell yourself a story in which you took one of the branches.
2. **Days 4 to 9:** one or two modules a day: the revision sheet, then the situations, aloud, with a clock (two minutes each). Mark the ones that went badly.
3. **Days 10 to 12:** do the labs behind your bad answers. "I built this, and it failed first because ..." is stronger than any definition.
4. **Days 13 and 14:** the capstone's documents: product brief, evaluation plan, cost, operation. Bring them: they are a project you can talk about.

No list of questions can promise you a job. These train the thing that such talks look for: a decision, with reasons, and a way to check it.

## Three courses, one path

```mermaid
flowchart LR
  AO["AI Odyssey<br/>how models work"] --> AE["AI Engineering<br/>products built on models"]
  AG["Agentic Engineering<br/>software built with agents"] --> AE
  AE --> J["Your product"]
  AG --> J
```

- [AI Odyssey](https://github.com/NirajTarway/ai-odyssey): statistics, machine learning, deep learning. Its lessons on LLMs, RAG, agents and MLOps are still being written.
- [Agentic Engineering](https://github.com/NirajTarway/agentic-engineering): working with coding agents. Its [learning map](https://github.com/NirajTarway/agentic-engineering/blob/main/study/README.md) works like this one.
- They can be done in any order. If you have the time: E01 to E04 here together with M03 to M06 there.

## All lessons

Every module has interview questions with answers and a revision sheet of one or two pages. The [glossary](../GLOSSARY.md) finds a term.

### E01 Foundations of AI products

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E01-01](../e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) | From ML engineering to AI engineering | 40 minutes | Explain how building on a foundation model changes the order of work compared with training your own model |
| [E01-02](../e01-foundations/02-foundation-models-for-builders/README.md) | Foundation models for builders | 45 minutes | Count tokens and keep a prompt inside a context window with room for the answer |
| [E01-03](../e01-foundations/03-planning-an-ai-product/README.md) | Planning an AI product | 45 minutes | Write a one-page product brief with a use case, a success metric and a failure budget |
| [E01-04](../e01-foundations/04-calling-models-well/README.md) | Calling models well | 50 minutes | Retry transient failures with backoff and stop after a limit |

Revise: [interview questions](interview/e01.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e01.pdf)

### E02 Evaluation

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E02-01](../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) | Why evaluation is the hard part | 45 minutes | Explain why scoring model output is harder than testing ordinary code |
| [E02-02](../e02-evaluation/02-exact-and-functional-checks/README.md) | Exact and functional checks | 50 minutes | Choose between exact match, token overlap, pattern and format checks |
| [E02-03](../e02-evaluation/03-ai-as-a-judge/README.md) | AI as a judge | 55 minutes | Use a model to score open-ended answers against a rubric |
| [E02-04](../e02-evaluation/04-golden-sets-and-comparing-models/README.md) | Golden sets and comparing models | 50 minutes | Build a clean, balanced golden set from raw cases |
| [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md) | Evaluating a whole application | 50 minutes | Score results by slice, not only overall |
| [E02-06](../e02-evaluation/06-error-analysis/README.md) | Error analysis and validating a judge | 70 minutes | Read traces and turn what you see into a short list of named failure types |

Revise: [interview questions](interview/e02.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e02.pdf)

### E03 Prompts and context

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E03-01](../e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md) | Prompts as versioned artifacts | 40 minutes | Store prompts as named, versioned templates instead of strings scattered through code |
| [E03-02](../e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) | Prompt patterns that matter | 50 minutes | Build few-shot prompts and role-separated messages in a consistent format |
| [E03-03](../e03-prompts-and-context/03-defending-your-prompts/README.md) | Defending your prompts | 50 minutes | Explain prompt injection and the difference between instructions and data |
| [E03-04](../e03-prompts-and-context/04-building-context/README.md) | Building context | 50 minutes | Choose and pack retrieved text into a prompt under a token budget |

Revise: [interview questions](interview/e03.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e03.pdf)

### E04 RAG and agents as products

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E04-01](../e04-rag-and-agents/01-retrieval-basics/README.md) | Retrieval basics | 50 minutes | Split documents into overlapping chunks |
| [E04-02](../e04-rag-and-agents/02-evaluating-retrieval/README.md) | Evaluating retrieval | 45 minutes | Compute recall@k, precision@k and reciprocal rank for ranked results |
| [E04-03](../e04-rag-and-agents/03-rag-in-production/README.md) | RAG in production | 50 minutes | Answer with citations, and abstain when the evidence is weak |
| [E04-04](../e04-rag-and-agents/04-agent-patterns-for-products/README.md) | Agent patterns for products | 55 minutes | Run a model-driven loop with an action format, a tool allowlist and a step limit |
| [E04-05](../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) | Evaluating and bounding agents | 45 minutes | Score agent runs on success, steps, tool errors and loops |
| [E04-06](../e04-rag-and-agents/06-better-retrieval/README.md) | Better retrieval: rewrite, fuse, re-rank | 60 minutes | Turn a follow-up question into one that can be searched on its own |
| [E04-07](../e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) | Tools that are hard to misuse | 65 minutes | Describe a tool with a schema and check every argument before running it |

Revise: [interview questions](interview/e04.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e04.pdf)

### E05 Finetuning decisions

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E05-01](../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) | Prompt, RAG or finetune? | 45 minutes | State what each approach changes: instructions, knowledge or behaviour |
| [E05-02](../e05-finetuning-decisions/02-what-finetuning-costs/README.md) | What parameter-efficient finetuning costs and saves | 45 minutes | Count trainable parameters for full finetuning and for a low-rank adapter |
| [E05-03](../e05-finetuning-decisions/03-preparing-finetuning-data/README.md) | Preparing finetuning data | 50 minutes | Convert raw examples into the chat-style records most finetuning services expect |
| [E05-04](../e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) | Evaluating a finetuned model | 45 minutes | Compare a finetuned model with its baseline on the task and on general ability |

Revise: [interview questions](interview/e05.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e05.pdf)

### E06 Dataset engineering

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E06-01](../e06-dataset-engineering/01-auditing-a-dataset/README.md) | Auditing a dataset | 45 minutes | Run a first audit that finds empty rows, duplicates, label imbalance and length outliers |
| [E06-02](../e06-dataset-engineering/02-curating-and-deduplicating/README.md) | Curating and deduplicating | 50 minutes | Remove exact and near duplicates using word shingles and Jaccard similarity |
| [E06-03](../e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) | Synthetic data and its limits | 45 minutes | Generate varied test or training examples from templates |
| [E06-04](../e06-dataset-engineering/04-annotation-and-agreement/README.md) | Annotation and agreement | 50 minutes | Measure how much two annotators agree, beyond chance |

Revise: [interview questions](interview/e06.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e06.pdf)

### E07 Inference and cost

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E07-01](../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) | Measuring latency and throughput | 45 minutes | Report latency as percentiles, not averages |
| [E07-02](../e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) | Optimisation ideas, with a simulator | 50 minutes | Estimate how quantisation changes memory |
| [E07-03](../e07-inference-and-cost/03-caching-exact-and-semantic/README.md) | Caching: exact and semantic | 50 minutes | Build an exact-match cache with time-to-live (TTL) and a hit rate |
| [E07-04](../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) | A cost model for your product | 45 minutes | Compute the cost of a request from token counts and per-million-token prices you supply |

Revise: [interview questions](interview/e07.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e07.pdf)

### E08 Architecture and feedback

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E08-01](../e08-architecture-and-feedback/01-the-gateway/README.md) | The gateway: guards, routing and fallback | 55 minutes | Place input and output guards around a model call |
| [E08-02](../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) | Observability for LLM apps | 50 minutes | Record each request as a trace of timed spans with attributes |
| [E08-03](../e08-architecture-and-feedback/03-user-feedback-as-data/README.md) | User feedback as data | 45 minutes | Turn explicit and implicit feedback into a score per answer |
| [E08-04](../e08-architecture-and-feedback/04-the-iteration-loop/README.md) | The iteration loop | 50 minutes | Group failures into themes and rank what to fix first |

Revise: [interview questions](interview/e08.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e08.pdf)

### E09 Deploy, operate, maintain

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E09-01](../e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) | From code to a running service | 60 minutes | Read configuration from the environment, fail early when it is wrong, and never print a secret |
| [E09-02](../e09-deploy-operate-maintain/02-safe-rollouts/README.md) | Safe rollouts: shadow, canary, rollback | 55 minutes | Send a stable share of users to a new release, and widen it in stages |
| [E09-03](../e09-deploy-operate-maintain/03-capacity-and-overload/README.md) | Capacity, rate limits and overload | 55 minutes | Estimate how many requests are in progress at once and how many copies you need |
| [E09-04](../e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) | SLOs, alerts and error budgets | 50 minutes | Define a "good" request for an AI product, including answers that are fast but wrong |
| [E09-05](../e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) | AIOps: AI that helps run systems | 60 minutes | Tell AIOps, MLOps and LLMOps apart |
| [E09-06](../e09-deploy-operate-maintain/06-maintenance/README.md) | Maintenance: models retire, documents change | 50 minutes | Plan a model change before the provider's retirement date forces it |
| [E09-07](../e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) | Safety, privacy and records in operation | 55 minutes | Run a red-team suite on every release and report success per kind of attack |

Revise: [interview questions](interview/e09.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e09.pdf)

### E10 Frameworks and tools

| Lesson | | Time | After it you can |
|---|---|---|---|
| [E10-01](../e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) | Real embeddings and a vector database | 60 minutes | Store texts with real embeddings in a vector database and search them by meaning |
| [E10-02](../e10-frameworks-and-tools/02-rag-with-langchain/README.md) | RAG with LangChain | 70 minutes | Build a RAG pipeline from LangChain's parts: documents, splitter, vector store, prompt, model |
| [E10-03](../e10-frameworks-and-tools/03-agents-with-langchain/README.md) | Agents with LangChain | 70 minutes | Give a model tools with clear schemas, and run the loop with `create_agent` |
| [E10-04](../e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) | Workflows with LangGraph | 75 minutes | Describe a workflow as a graph with typed state, nodes and edges |
| [E10-05](../e10-frameworks-and-tools/05-memory-and-several-agents/README.md) | Memory and several agents | 70 minutes | Tell the memory of one conversation apart from the memory of one user |
| [E10-06](../e10-frameworks-and-tools/06-your-own-mcp-server/README.md) | Your own MCP server | 75 minutes | Offer tools and data to any agent through an MCP server that you write |
| [E10-07](../e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) | Tracing and evaluating with standard tools | 70 minutes | Record every model and tool call of an agent as OpenTelemetry spans |
| [E10-08](../e10-frameworks-and-tools/08-finetune-with-lora/README.md) | Fine-tune with LoRA and serve it | 90 minutes | Fine-tune a small open model with LoRA on your own examples, for real |
| [E10-09](../e10-frameworks-and-tools/09-framework-or-plain-code/README.md) | Framework or plain code? | 60 minutes | Compare a plain, a LangChain and a LangGraph version of the same agent with one test suite |

Revise: [interview questions](interview/e10.md) · [revision sheet (PDF)](https://github.com/NirajTarway/ai-engineering/releases/latest/download/e10.pdf)

### Capstone

[A document Q&A product, from brief to release gate](../capstone/README.md): everything together.
