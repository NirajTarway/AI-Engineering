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
| **build a document assistant soon** | E01-03, E01-04, E02-01, E03-04, E04-01, E04-02, E04-03, E04-06, E10-01, E10-02, then the [capstone](../capstone/README.md) |
| **build agents** | E01-04, E02-05, E03-03, E04-04, E04-05, E04-07, E10-03, E10-04, E10-05, E10-06, E10-07 |
| **run AI in production** | E01-04, E02-05, E07-01, E07-03, E08-01, E08-02, and all of E09 from E09-01 to E09-07 |
| **decide as a lead or product manager** | E01-01, E01-03, E02-01, E02-05, E05-01, E05-02, E07-04, E08-03, E10-09: read, play, and skip the labs if you must |
| **train a small model** | E02-04, E05-01, E05-03, E05-04, E06-01, E06-02, E06-04, E10-08 |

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

@@LESSONS@@

### Capstone

[A document Q&A product, from brief to release gate](../capstone/README.md): everything together.
