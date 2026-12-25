# AI Engineering: Building AI Products

A free, self-paced, hands-on course on building, evaluating, optimising and operating **products on top of foundation models**. It is the third course in a family:

| Course | Question it answers |
|---|---|
| [AI Odyssey](https://github.com/NirajTarway/ai-odyssey) | How do ML, deep learning, LLMs, RAG, fine-tuning and agents *work*? |
| [Agentic Engineering](https://github.com/NirajTarway/agentic-engineering) | How do I build *software* with coding agents, safely and with evidence? |
| **AI Engineering (this course)** | How do I build, evaluate, optimise and run an *AI product*? |

**Reading companion:** Chip Huyen, *AI Engineering* (O'Reilly, 2025). This course is original: it covers the same broad topic areas with its own lessons and labs and does not copy the book. See [REFERENCES.md](REFERENCES.md).

## Who it is for

You have programmed in Python. You know roughly what an LLM, a token, an embedding and a prompt are (AI Odyssey modules 15 and 16 cover them). You do not need to have trained a model.

## How a lesson works

Each lesson has a `README.md` (the idea), a `lab/` (a small Python project with a `check.py` scorecard that starts red on purpose), `exercises.md`, `solutions.md` and a `solution/` folder with the reference solution of the lab. **The labs run offline**: `lab/fakellm.py` is a deterministic stand-in for a model. It shows engineering behaviour (retries, scoring, caching, cost), **not real model quality**. Each lab ends with an optional, unchecked "try it live" step.

```bash
cd e01-foundations/01-from-ml-engineering-to-ai-engineering/lab
python check.py
```

Python 3.11 or newer; no packages to install.

## Modules

| Module | Status |
|---|---|
| [E01 Foundations of AI products](e01-foundations/README.md) | done, awaiting review (4 lessons) |
| [E02 Evaluation](e02-evaluation/README.md) | done, awaiting review (5 lessons) |
| [E03 Prompts and context](e03-prompts-and-context/README.md) | done, awaiting review (4 lessons) |
| [E04 RAG and agents as products](e04-rag-and-agents/README.md) | done, awaiting review (5 lessons) |
| [E05 Finetuning decisions](e05-finetuning-decisions/README.md) | done, awaiting review (4 lessons) |
| [E06 Dataset engineering](e06-dataset-engineering/README.md) | done, awaiting review (4 lessons) |
| [E07 Inference and cost](e07-inference-and-cost/README.md) | done, awaiting review (4 lessons) |
| [E08 Architecture and feedback](e08-architecture-and-feedback/README.md) | done, awaiting review (4 lessons) |
| [Capstone: a document Q&A product, from brief to release gate](capstone/README.md) | done, awaiting review |

Planning and generation prompts live in the sibling `Agentic_Engineering` workspace (`Docs/ai-engineering/`).

## Status and honest limits

All 8 modules (34 lessons) and the capstone are written and pass the validator ("done, awaiting review"). What that does and does not mean:

- **Tested on Windows only** (Python 3.14). Not yet run on Linux or macOS, and the standard-library-only labs have not been tried by a learner.
- **The model is a fake.** `fakellm` shows engineering behaviour (retries, scoring, caching, cost) and says nothing about real model quality. The finetuning and inference-optimisation labs are arithmetic and data-preparation exercises with simplified formulas, not training runs or benchmarks.
- **Time estimates** are the author's guesses.
- **Further-reading links** returned a page on 2026-12-25; their contents were not re-read in full. No vendor documentation was used, and no prices are quoted.
- **The reading companion** (Chip Huyen's book) was described from the author's page; its table of contents was not verified, so lessons are not mapped to its chapters.
- Walkthrough numbers were recomputed against the lab checks, but the walkthroughs themselves are illustrative.

## Maintainers

`python tools/validate_course.py` checks every lab: the starter must fail with the documented score, the reference solution must pass, relative links must resolve and no key-like string may be committed.

## Licence

Code: [MIT](LICENSE). Text: [CC BY 4.0](LICENSE-CONTENT.md).
