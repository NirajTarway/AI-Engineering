<!-- made by tools/build_study.py from study/src/decision-guides.md: do not edit here -->
# Decision guides

Six one-page maps for questions that come up in every AI product. They are starting points, not laws: your own test set has the last word.

- [Prompt, RAG or fine-tuning?](#prompt-rag-or-fine-tuning)
- [How do I evaluate this?](#how-do-i-evaluate-this)
- [Why is my RAG answer wrong?](#why-is-my-rag-answer-wrong)
- [A call, a workflow or an agent?](#a-call-a-workflow-or-an-agent)
- [Too slow or too expensive?](#too-slow-or-too-expensive)
- [Go live, hold or roll back?](#go-live-hold-or-roll-back)

## Prompt, RAG or fine-tuning?

```mermaid
flowchart TD
  A{"Is a good prompt with<br/>examples good enough?"} -- yes --> P["Stop here"]
  A -- no --> B{"What is wrong?"}
  B -- "it lacks facts" --> R["RAG, or a database call"]
  B -- "form or style" --> C{"Do schema and<br/>output checks help?"}
  C -- yes --> P
  C -- no --> F["Fine-tuning, with<br/>hundreds of good examples"]
  B -- "too slow, too costly" --> F
```

| Behind it | Lessons |
|---|---|
| the decision and its costs | [E05-01](../e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md), [E05-02](../e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| better prompts and schemas | [E01-04](../e01-foundations/04-calling-models-well/README.md), [E03-02](../e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| retrieval | [E04-01](../e04-rag-and-agents/01-retrieval-basics/README.md), [E04-03](../e04-rag-and-agents/03-rag-in-production/README.md) |
| a real training run | [E10-08](../e10-frameworks-and-tools/08-finetune-with-lora/README.md) |

**Where this map is wrong:** the branches can be combined. A fine-tuned model with retrieval is quite normal.

## How do I evaluate this?

```mermaid
flowchart TD
  A{"Is there one<br/>right answer?"} -- yes --> E["Compare: exact, number,<br/>format"]
  A -- no --> B{"Can code see<br/>whether it worked?"}
  B -- yes --> F["Test the result: does it run,<br/>did the order change?"]
  B -- no --> C{"Do people agree<br/>with each other?"}
  C -- no --> G["Write a clearer guideline first"]
  C -- yes --> J["AI judge with a rubric,<br/>tested against people"]
```

| Behind it | Lessons |
|---|---|
| cheap checks | [E02-02](../e02-evaluation/02-exact-and-functional-checks/README.md) |
| judges and their faults | [E02-03](../e02-evaluation/03-ai-as-a-judge/README.md), [E02-06](../e02-evaluation/06-error-analysis/README.md) |
| agreement between people | [E06-04](../e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| test sets, chance, slices | [E02-01](../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md), [E02-04](../e02-evaluation/04-golden-sets-and-comparing-models/README.md), [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md) |

**Where this map is wrong:** one answer often needs two checks, for example a rule for the format and a judge for the tone.

## Why is my RAG answer wrong?

```mermaid
flowchart TD
  A{"Is the answer<br/>in the documents?"} -- no --> N["It should say 'I don't know':<br/>repair the abstaining"]
  A -- yes --> B{"Was the right passage<br/>among those found?"}
  B -- no --> C{"Would another wording<br/>find it?"}
  C -- yes --> D["Hybrid search, rewriting"]
  C -- no --> E["Look at the chunks"]
  B -- yes --> F{"Was it sent to the model,<br/>and up to date?"}
  F -- no --> G["Re-rank, filter,<br/>order the context"]
  F -- yes --> H["Prompt or model"]
```

| Behind it | Lessons |
|---|---|
| search and chunks | [E04-01](../e04-rag-and-agents/01-retrieval-basics/README.md), [E04-02](../e04-rag-and-agents/02-evaluating-retrieval/README.md), [E10-01](../e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| rewriting, merging, re-ranking | [E04-06](../e04-rag-and-agents/06-better-retrieval/README.md) |
| context | [E03-04](../e03-prompts-and-context/04-building-context/README.md) |
| abstaining, sources, old documents | [E04-03](../e04-rag-and-agents/03-rag-in-production/README.md), [E09-06](../e09-deploy-operate-maintain/06-maintenance/README.md) |

**Where this map is wrong:** the question itself may be unclear. Then the best answer is a question back.

## A call, a workflow or an agent?

```mermaid
flowchart TD
  A{"Does one call<br/>solve it?"} -- yes --> C["One call, checked"]
  A -- no --> B{"Do you know the steps<br/>in advance?"}
  B -- yes --> W{"Must it wait for people<br/>or survive a restart?"}
  W -- no --> S["A plain function"]
  W -- yes --> L["A workflow with stored state"]
  B -- no --> D{"Can a mistake<br/>be undone?"}
  D -- yes --> G["An agent with limits"]
  D -- no --> H["An agent that asks a person<br/>before it acts"]
```

| Behind it | Lessons |
|---|---|
| patterns | [E04-04](../e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| limits and tests for agents | [E04-05](../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md), [E04-07](../e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| the same with tools | [E10-03](../e10-frameworks-and-tools/03-agents-with-langchain/README.md), [E10-04](../e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| several agents | [E10-05](../e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| do I need a framework? | [E10-09](../e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |

**Where this map is wrong:** real products mix them. A workflow with one step that is an agent is a very good design.

## Too slow or too expensive?

```mermaid
flowchart TD
  A{"Have you measured<br/>where it goes?"} -- no --> M["Measure: time and tokens<br/>per step, p95"]
  A -- yes --> B{"Largest part?"}
  B -- "long input" --> I["Send less: history,<br/>passages, instructions"]
  B -- "long output" --> O["Ask for less, and stream"]
  B -- "repeated questions" --> C["Cache, with rights in the key"]
  B -- "easy requests" --> R["Smaller model for those"]
  B -- "waiting in line" --> Q["Batching, capacity"]
```

| Behind it | Lessons |
|---|---|
| measuring | [E07-01](../e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| batching, smaller weights | [E07-02](../e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| caches | [E07-03](../e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| cost and routing | [E07-04](../e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| capacity | [E09-03](../e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |

**Where this map is wrong:** each saving can cost quality. Run your test set after every step.

## Go live, hold or roll back?

```mermaid
flowchart TD
  A{"Better than the old one<br/>on the same cases?"} -- no --> H["Hold"]
  A -- yes --> B{"Any important slice<br/>worse?"}
  B -- yes --> H
  B -- no --> S["Small share of users"]
  S --> C{"Limits crossed?"}
  C -- yes --> R["Roll back first,<br/>explain later"]
  C -- no --> D{"Enough data?"}
  D -- no --> S
  D -- yes --> G["More users"]
```

| Behind it | Lessons |
|---|---|
| comparing and gates | [E02-04](../e02-evaluation/04-golden-sets-and-comparing-models/README.md), [E02-05](../e02-evaluation/05-evaluating-a-whole-application/README.md) |
| stages and ways back | [E09-02](../e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| what to watch | [E08-02](../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md), [E09-04](../e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |

**Where this map is wrong:** sometimes you must release in spite of a red light, for example to close a security hole. Then a person decides, and writes down why.
