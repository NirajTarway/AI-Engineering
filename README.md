# AI Engineering: Building AI Products

A free, self-paced, hands-on course on building, evaluating, optimising and operating **products on top of foundation models**. It is the third course in a family:

| Course | Question it answers |
|---|---|
| [AI Odyssey](https://github.com/NirajTarway/ai-odyssey) | How do ML, deep learning, LLMs, RAG, fine-tuning and agents *work*? (The lessons on LLMs, RAG, fine-tuning, agents and MLOps are still being written.) |
| [Agentic Engineering](https://github.com/NirajTarway/agentic-engineering) | How do I build *software* with coding agents, safely and with evidence? |
| **AI Engineering (this course)** | How do I build, evaluate, optimise and run an *AI product*? |

**Reading companion:** Chip Huyen, *AI Engineering* (O'Reilly, 2025). This course is original: it covers the same broad topic areas with its own lessons and labs and does not copy the book. See [REFERENCES.md](REFERENCES.md).

## Who it is for

You have programmed in Python. You know roughly what an LLM, a token, an embedding and a prompt are (if not, start with the [free lessons](WHILE_YOU_WAIT.md) we collected). You do not need to have trained a model, and no framework: module E10 introduces LangChain, LangGraph and the other tools.

## How a lesson works

Every lesson has the same rhythm:

1. **Look and play.** One picture opens the lesson. Its `playground.ipynb` asks you to predict something, then lets you move the sliders (eight of them end with a 3D view that you can turn): in your editor, or in the browser with the *Open in Colab* badge.
2. **Read.** The idea, a worked example with numbers, and what goes wrong in real products.
3. **Build.** A lab that starts red and that you turn green.
4. **Practise.** Exercises with worked solutions.

Four lessons also have a `real_data.ipynb`, where you repeat the idea on public data made by real people: [an AI judge against 65 people](e02-evaluation/03-ai-as-a-judge/README.md), [keyword search on real questions](e04-rag-and-agents/02-evaluating-retrieval/README.md), [copies in a well-known dataset](e06-dataset-engineering/02-curating-and-deduplicating/README.md) and [how often people agree](e06-dataset-engineering/04-annotation-and-agreement/README.md).

In files: each lesson has a `README.md` (the idea, a picture, a diagram, a worked example and an "In practice" story about what goes wrong in real products), a `lab/` (a small Python project with a `check.py` scorecard that starts red on purpose), `exercises.md`, `solutions.md` and a `solution/` folder with the reference solution of the lab. **The labs of E01 to E09 run offline**: `lab/fakellm.py` is a deterministic stand-in for a model. It shows engineering behaviour (retries, scoring, caching, cost), **not real model quality**. When you want a real model, do the four optional [live labs](live/README.md): the same code against a model on your own computer or an API.

Teaching or revising? Every module has a [slide deck](slides/README.md) with speaker notes, built from the lessons.

```bash
cd e01-foundations/01-from-ml-engineering-to-ai-engineering/lab
python check.py
```

Python 3.11 or newer; the labs of E01 to E09 need no packages. Module [E10](e10-frameworks-and-tools/README.md) is different on purpose: it uses the real tools (Chroma, LangChain, LangGraph, MCP, OpenTelemetry, PEFT and TRL), with pinned versions in each lab, still without a key. To run the playgrounds on your own computer: `pip install notebook -r tools/playgrounds/requirements.txt`, then `jupyter notebook`. In Colab there is nothing to install.

## Modules

| Module | Status |
|---|---|
| [E01 Foundations of AI products](e01-foundations/README.md) | done, awaiting review (4 lessons) |
| [E02 Evaluation](e02-evaluation/README.md) | done, awaiting review (6 lessons) |
| [E03 Prompts and context](e03-prompts-and-context/README.md) | done, awaiting review (4 lessons) |
| [E04 RAG and agents as products](e04-rag-and-agents/README.md) | done, awaiting review (7 lessons) |
| [E05 Finetuning decisions](e05-finetuning-decisions/README.md) | done, awaiting review (4 lessons) |
| [E06 Dataset engineering](e06-dataset-engineering/README.md) | done, awaiting review (4 lessons) |
| [E07 Inference and cost](e07-inference-and-cost/README.md) | done, awaiting review (4 lessons) |
| [E08 Architecture and feedback](e08-architecture-and-feedback/README.md) | done, awaiting review (4 lessons) |
| [E09 Deploy, operate, maintain](e09-deploy-operate-maintain/README.md) (LLMOps and AIOps) | done, awaiting review (7 lessons) |
| [E10 Frameworks and tools](e10-frameworks-and-tools/README.md) (vector database, LangChain, LangGraph, MCP, tracing, LoRA) | done, awaiting review (9 lessons) |
| [Capstone: a document Q&A product, from brief to release gate](capstone/README.md) | done, awaiting review |

Planning and generation prompts live in the sibling `Agentic_Engineering` workspace (`Docs/ai-engineering/`).

## Status and honest limits

All 10 modules (53 lessons) and the capstone are written and pass the validator ("done, awaiting review"). What that does and does not mean:

- **Tested by machine, not by learners.** Every push runs all labs on Linux and Windows with Python 3.11 and 3.14 (E10-08 on Linux with 3.11 only; see the Actions tab). Not run on macOS. No learner has tried the course yet.
- **In E01 to E09 the model is a fake.** `fakellm` shows engineering behaviour (retries, scoring, caching, cost) and says nothing about real model quality. The finetuning and inference-optimisation labs are arithmetic and data-preparation exercises with simplified formulas, not training runs or benchmarks. The real training run is in [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md).
- **E10 was also run with a real model**, a small one (Qwen3-1.7B) on one laptop, and each lesson reports what happened, including the failures. Larger models will do better. E10-08 was trained once, on that laptop's graphics card; its notebook was not opened in Colab, and we did not run vLLM.
- **E10 will age.** Its versions are pinned; a weekly workflow tries the newest ones, so that we see when something breaks.
- **The playgrounds are calculations and simulations**, and each one says so and names what it leaves out. These 48 notebooks were run in Jupyter, and the workflow moves every slider to both ends on every push. They also ran with the versions that Colab had on 2026-12-26, but were not opened in Colab itself. The four real-data notebooks show what happened in *that* data, not in your product.
- **Links to AI Odyssey:** its lessons on LLMs, prompting, RAG, fine-tuning, agents and MLOps are still being written. Such links are marked, and lead to [free lessons by others](WHILE_YOU_WAIT.md) for now.
- **The live labs were tested against a stand-in server**, not against a real model.
- **Operations are taught as decisions, not as a platform.** E09 runs on your computer: no Kubernetes, no infrastructure as code, no cloud account. The container in E09-01 is built and run by the course workflow on Linux. It gives no legal advice.
- **Stories and labels are teaching examples.** The "In practice" stories are invented to show a kind of failure; they are not reports of real incidents.
- **Time estimates** are the author's guesses.
- **Further-reading links** all returned a page on 2026-12-26; their contents were not re-read in full. Outside E10 no vendor documentation was used; no prices are quoted anywhere.
- **The reading companion** (Chip Huyen's book) is matched to modules by its public table of contents; its text was not read for this course. See [REFERENCES.md](REFERENCES.md).
- Walkthrough numbers were recomputed against the lab checks, but the walkthroughs themselves are illustrative.

## Maintainers

`python tools/validate_course.py` checks every lab: the starter must fail with the documented score, the reference solution must pass, relative links must resolve and no key-like string may be committed. The labs of E10 need their packages and run with `--e10` (see the top of that file). Add `--links` to open the external links too. `python live/test_live.py` tests the live labs without a model. After changing a lesson, run `python tools/build_slides.py`; CI fails if a deck is out of date.

Pictures, playgrounds and real-data notebooks are built from `tools/playgrounds/*.txt` by `python tools/build_playgrounds.py` (first `pip install -r tools/playgrounds/requirements.txt`; lessons with a 3D view also need `pip install kaleido` and Chrome or Edge for the still image). Edit the sources, never the notebooks or the marked sections of a lesson; `--check` compares them. `python tools/odyssey_links.py` marks links to AI Odyssey lessons that are not written yet; when one is finished, delete its line from `tools/odyssey_in_progress.json` and run it again.

## Licence

Code: [MIT](LICENSE). Text: [CC BY 4.0](LICENSE-CONTENT.md).
