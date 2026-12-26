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
| the decision and its costs | E05-01, E05-02 |
| better prompts and schemas | E01-04, E03-02 |
| retrieval | E04-01, E04-03 |
| a real training run | E10-08 |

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
| cheap checks | E02-02 |
| judges and their faults | E02-03, E02-06 |
| agreement between people | E06-04 |
| test sets, chance, slices | E02-01, E02-04, E02-05 |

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
| search and chunks | E04-01, E04-02, E10-01 |
| rewriting, merging, re-ranking | E04-06 |
| context | E03-04 |
| abstaining, sources, old documents | E04-03, E09-06 |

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
| patterns | E04-04 |
| limits and tests for agents | E04-05, E04-07 |
| the same with tools | E10-03, E10-04 |
| several agents | E10-05 |
| do I need a framework? | E10-09 |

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
| measuring | E07-01 |
| batching, smaller weights | E07-02 |
| caches | E07-03 |
| cost and routing | E07-04 |
| capacity | E09-03 |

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
| comparing and gates | E02-04, E02-05 |
| stages and ways back | E09-02 |
| what to watch | E08-02, E09-04 |

**Where this map is wrong:** sometimes you must release in spite of a red light, for example to close a security hole. Then a person decides, and writes down why.
