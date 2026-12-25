# Live labs: the same code, a real model

The course labs use `fakellm`, a stand-in that never surprises you. These four optional labs run the same code against a **real** model. Do them after the lesson named in the table. Nothing here is scored, because a real model gives different answers on different days and that is the lesson.

| Lab | After | The question it answers | Calls |
|---|---|---|---|
| `live_1_flaky.py` | [E02-01](../e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) | How steady is this model when I ask the same thing again? | about 48 |
| `live_2_judge.py` | [E02-03](../e02-evaluation/03-ai-as-a-judge/README.md), [E02-06](../e02-evaluation/06-error-analysis/README.md) | Is it a fair judge, or does it prefer a position? | about 24 |
| `live_3_rag.py` | [E04-03](../e04-rag-and-agents/03-rag-in-production/README.md), [capstone](../capstone/README.md) | Does the document assistant survive questions in customers' own words? | about 9 |
| `live_4_agent.py` | [E04-05](../e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) | Can it drive the bounded agent, and do the limits hold? | up to 54 |

## Set up

You need something that accepts the OpenAI-compatible chat API. Pick one:

- **A model on your own computer (no account, no key).** Install a local runner. [Ollama](https://ollama.com) is one example; its API address is the default here. Download a small model that fits in your free memory, and use the name the runner lists.
- **A hosted service.** Use its base address (usually ending in `/v1`), a model name and your key. **This may cost money:** check the service's pricing and set a spending limit first.

Then tell the labs about it.

```bash
# macOS, Linux, Git Bash
export LLM_MODEL="the-name-your-runner-shows"
# only for a hosted service:
export LLM_BASE_URL="https://the-service.example/v1"
read -rs LLM_API_KEY && export LLM_API_KEY     # typed, not saved in your history
```

```powershell
# Windows PowerShell
$env:LLM_MODEL = "the-name-your-runner-shows"
# only for a hosted service:
$env:LLM_BASE_URL = "https://the-service.example/v1"
$env:LLM_API_KEY = [Net.NetworkCredential]::new("", (Read-Host "Key" -AsSecureString)).Password
```

Run one from the course folder:

```bash
python live/live_1_flaky.py
```

By default the labs use the reference solutions. To run **your own** lab files, set `LIVE_USE=lab` as well.

## What to do with the output

1. **Predict first.** Write down the pass rate you expect.
2. **Read the answers, not only the score.** Sort the failures into groups, as in E02-06.
3. **Change one thing** (the prompt, the temperature or the model), run again and compare. With this few cases a small difference proves nothing (E02-04).
4. **Write three lines:** what surprised you, what you would test next, and what you still do not know.

## Keep your key safe

- Never write a key in a file in this folder, and never paste one into a prompt or an issue.
- The texts in these labs are made up. If you replace them with real ones, a hosted service receives them.

## Honest limits

- The author tested these scripts against a **stand-in server** (`python live/test_live.py`, no network needed), **not against a real model**. The plumbing works; what your model will answer is unknown.
- The questions and labels are few and written by the author. They show a method. They do not rank models.

## If it does not work

| You see | Try |
|---|---|
| `Set LLM_MODEL first` | set the variable in the same terminal window |
| `cannot reach ...` | start the local runner; check the address and port |
| `HTTP 401` or `403` | check the key and that it belongs to this service |
| `HTTP 404` | check that the model name is exact and the address ends in `/v1` |
| very slow | use a smaller model, or run lab 3 first (fewest calls) |
