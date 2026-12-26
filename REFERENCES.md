# References

## Reading companion

- Chip Huyen, *AI Engineering: Building Applications with Foundation Models* (O'Reilly, 2025). Book page: <https://huyenchip.com/books/>. This course covers broadly the same topic areas with original lessons and labs and does **not** copy or paraphrase the book. The map below uses the [public table of contents](https://github.com/chiphuyen/aie-book/blob/main/ToC.md) in the book's repository (read on 2026-12-25); the book's text was not read for this course.

  | Book chapter | Closest module here |
  |---|---|
  | 1 Introduction, 2 Understanding foundation models | E01 |
  | 3 Evaluation methodology, 4 Evaluate AI systems | E02 |
  | 5 Prompt engineering | E03 |
  | 6 RAG and agents | E04 |
  | 7 Finetuning | E05 |
  | 8 Dataset engineering | E06 |
  | 9 Inference optimization | E07 |
  | 10 Architecture and user feedback | E08 |

  E09 (deploying, operating, maintaining) has no chapter of its own there; it draws on the operations sources below.

  The book goes much deeper on how models are trained, on language-modelling metrics, on public benchmarks and on inference hardware. Read it for those.
- Chip Huyen, *Designing Machine Learning Systems* (O'Reilly, 2022), same page: the classic-ML side of production systems.

## Sister courses

- [AI Odyssey](https://github.com/NirajTarway/ai-odyssey): how the techniques work.
- [Agentic Engineering](https://github.com/NirajTarway/agentic-engineering): building software with coding agents. See its [COVERAGE.md](https://github.com/NirajTarway/agentic-engineering/blob/main/COVERAGE.md) for the overlap audit that led to this course.

## Data used in the real-data notebooks

| Data | Made by | Licence | Used in |
|---|---|---|---|
| [MT-Bench human judgments](https://huggingface.co/datasets/lmsys/mt_bench_human_judgments): votes only, stored in [data/](data/README.md) | Zheng and others, [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023 | CC BY 4.0 | E02-03, E06-04 |
| [SQuAD 1.1](https://rajpurkar.github.io/SQuAD-explorer/), development set, downloaded by the notebook | Rajpurkar and others, [SQuAD: 100,000+ Questions for Machine Comprehension of Text](https://arxiv.org/abs/1606.05250), 2016 | CC BY-SA 4.0 | E04-02 |
| [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), downloaded by the notebook | Almeida and Hidalgo, UCI Machine Learning Repository, 2011 | CC BY 4.0 | E06-02 |

## Operations sources (module E09)

- Google's [SRE books](https://sre.google/books/), free to read online: canarying, overload, alerting on SLOs, error budgets, postmortems.
- [The Twelve-Factor App](https://12factor.net/): configuration and logs of services.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and [OWASP GenAI Security Project](https://genai.owasp.org/): risk and attacks.
- [A Survey of AIOps for Failure Management in the Era of Large Language Models](https://arxiv.org/abs/2406.11213).

## Tools used in module E10

| Tool | Version in the labs | Documentation |
|---|---|---|
| Chroma | 1.5.9 | <https://docs.trychroma.com> |
| LangChain, LangGraph | 1.7.1, 1.3.6 | <https://docs.langchain.com> |
| Model Context Protocol, Python SDK | 2.4.1 | <https://modelcontextprotocol.io> |
| OpenTelemetry for Python | 1.46.2 | <https://opentelemetry.io/docs/languages/python/> |
| PyTorch, Transformers, PEFT, TRL | 2.16.0, 5.27.1, 0.22.0, 1.20.0 | <https://huggingface.co/docs> |

Models: [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) and [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) (all Apache 2.0). Data: [BANKING77](https://huggingface.co/datasets/mteb/banking77), Casanueva and others, [Efficient Intent Detection with Dual Sentence Encoders](https://arxiv.org/abs/2003.04807), 2020 (CC BY 4.0), downloaded by E10-08.

## How this course compares with others

Looked at on 2026-12-25 (contents pages and selected lessons, not every page), to find gaps:

| Course | Strong at | Use it for |
|---|---|---|
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) (Microsoft) | breadth; building apps with real services | a first tour, with many kinds of app |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) (Microsoft) | agent design patterns and frameworks | going further with agents after E04 |
| [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) (Hugging Face) | agent frameworks, a certificate, a community | hands-on work with real frameworks |
| [LLM Evals FAQ](https://hamel.dev/blog/posts/evals-faq/) (Hamel Husain and Shreya Shankar) | how practitioners evaluate | going further after E02 |

**What this course does differently:** every lab is checked by a script and runs offline without an account, and evaluation, cost, failure and release decisions get more room than frameworks. **What it does not have:** videos, a certificate, a community, images and audio, or the training of large models. The comparison led to three added lessons: error analysis (E02-06), better retrieval (E04-06) and tool design (E04-07). Framework lessons were missing, too; module E10 closed that gap on 2026-12-26.

## Papers and articles used in lessons

Each lesson lists its own further reading with the date the links were opened.
