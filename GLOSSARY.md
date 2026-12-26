# Glossary

<!-- made by tools/build_study.py from the "Concepts" of the lessons: do not edit here -->

307 terms, each with the lesson that explains it. A term in two lessons has the words of the first one.

| Term | In short | Lesson |
|---|---|---|
| **A2A** | (Agent2Agent): a second open protocol. | [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **Abstention** | Answering `I don't know based on the documents` when no chunk scores above a minimum. | [E04-03](e04-rag-and-agents/03-rag-in-production/README.md) |
| **Accuracy** | Correct answers divided by all answers. | [E01-01](e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) |
| **Action format** | A rule the model must follow so your code can parse its choice: here `ACTION: tool \| argument` or `FINAL: answer`. | [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| **Aggregation** | Error rate (traces where any span has `error: True`), p95 total time (nearest-rank), mean tokens per trace. | [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) |
| **Agreement rate** | The share of items where two annotators gave the same label. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Agreement with humans** | The share of items where the judge's score is within a tolerance of the human score. | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **AI engineering** | Building, evaluating, optimising and operating products on foundation models. | [E01-01](e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) |
| **Anomaly** | A value far from what is usual. | [E09-05](e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) |
| **Approval gate** | Code that asks a person, or a strict rule, before a side effect runs. | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Attack success per kind** | Report each kind alone. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Attributes** | Small facts, never whole documents. | [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) |
| **Audit log** | Who did what, when, with which release. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Audit report** | Counts and an ordered list of issues. | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Axial coding** | Group the notes into a small set of named failure types, for example `missed the sale-item exception`. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Backoff** | Wait longer between retries (for example 1, 2, 4 seconds) so you do not hammer a struggling service. | [E01-04](e01-foundations/04-calling-models-well/README.md) |
| **Backoff with jitter** | Wait a random time up to a limit that doubles with each attempt. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Bad outcome** | One yes/no signal per request, for example an error, a missing citation or a thumbs-down. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Bands (Landis and Koch, a common convention)** | Below 0 poor, 0 to 0.2 slight, 0.2 to 0.4 fair, 0.4 to 0.6 moderate, 0.6 to 0.8 substantial, above 0.8 almost perfect. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Baseline** | The simplest thing that could work (a rule, a lookup, last year's answer). | [E01-01](e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) |
| **Baseline vs target** | If a good prompt already reaches the target on your golden set, stop. | [E05-01](e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) |
| **Batching (toy model)** | Throughput `= single_tps * (1 + (batch - 1) * efficiency)`; each request slows by `slowdown * (batch - 1)` of its base latency. | [E07-02](e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| **Bias warning** | Voters are few and unrepresentative; treat rates as hints, not truth. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Binary label** | Each trace passes or fails one clear question. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Break-even** | `ceil(training_cost / saving_per_request)` requests; none if there is no saving. | [E05-04](e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) |
| **Break-even hit rate** | A cache that costs `c` per request to run pays for itself when `hit_rate * request_cost >= c`, so `hit_rate = c / request_cost` (not possible if above 1). | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Budget** | The tokens you allow for context (window minus instructions, question and answer reserve). | [E03-04](e03-prompts-and-context/04-building-context/README.md), [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **Budget policy** | What changes when the budget is low: release more carefully, or stop feature releases and repair. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Build, buy or skip** | Build around a hosted model, adopt a ready product, or do not use a model. | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Burn rate** | Bad share now / allowed bad share. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Bytes per parameter** | 2 for 16-bit weights, 1 for 8-bit, 0.5 for 4-bit. | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| **Callback handler** | LangChain calls its methods whenever a model, a tool or a step starts and ends. | [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Canary** | A small share of real users gets the new version. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Candidate case** | A prompt and its bad answer for review, tagged `feedback`, one per distinct prompt. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Cause of low kappa** | Usually unclear guidelines, not careless people. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Ceiling** | A re-ranker can only reorder what it is given. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md) |
| **Chain (decomposition)** | One prompt per step, the output of one feeding the next. | [E03-02](e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| **Chance agreement** | The agreement expected if each annotator labelled at random with their own label frequencies: `pe = sum over labels of (share_a * share_b)`. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Changelog entry** | Version, changes and the metrics at release. | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Chat record** | `{"messages": [{role: system?}, {role: user}, {role: assistant}]}`. | [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Chat template** | The exact text around each message, with special tokens. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Checkpointer** | Stores the state of a conversation under a `thread_id`. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md), [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| **Chunk** | A piece of source text with an id and a relevance score. | [E03-04](e03-prompts-and-context/04-building-context/README.md) |
| **Chunking** | Cutting documents into pieces small enough to fit and focused enough to match. | [E04-01](e04-rag-and-agents/01-retrieval-basics/README.md) |
| **Citation** | The answer names the chunk ids it used, such as `[policy-4]`. | [E04-03](e04-rag-and-agents/03-rag-in-production/README.md) |
| **Citations** | Label each chunk with its id so the answer can cite it. | [E03-04](e03-prompts-and-context/04-building-context/README.md) |
| **Cohen's kappa** | `(po - pe) / (1 - pe)` where `po` is the observed agreement. 1 is perfect, 0 is chance level, below 0 is worse than chance. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Collection** | A named set of ids, vectors, texts and metadata. | [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **Conditional edge** | A function that looks at the state and returns the name of the next node. | [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| **Configuration in the environment** | Settings that differ between your laptop, a test system and production are read from environment variables, not written in code. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Consistent pass** | A case that passes on every run. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **Contamination** | A synthetic example equal to a real evaluation example. | [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) |
| **Context window** | The maximum tokens for input plus output. | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Copies needed** | In progress / (what one copy can hold x a target below 100%), rounded up. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Corrected failure rate** | A judge with known error rates gives a biased count, and you can undo the bias: `(observed + TNR - 1) / (TPR + TNR - 1)`. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Correlation** | Alerts belong to one incident if they are close in time and their services are connected. | [E09-05](e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) |
| **Cosine similarity and distance** | Similarity 1 means the same direction, about 0 means unrelated. | [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **Cost** | Comparing every pair is quadratic; at scale use hashing methods such as MinHash (beyond this lab). | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **Cost per success** | `cost_per_request / success_rate`; undefined (None) at 0% success. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **`create_agent`** | The loop. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md) |
| **Decode speed** | `output_tokens / ((total_ms - ttft_ms) / 1000)` tokens per second. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **Deduplication** | Identical chunks (after normalising) waste budget. | [E03-04](e03-prompts-and-context/04-building-context/README.md), [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Dependency** | Every installed package is code from someone else that can break or be attacked. | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Description** | Name, docstring and arguments of a tool. | [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **Detection heuristics** | Simple pattern checks for known attack phrases. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md) |
| **Diversity (distinct ratio)** | Unique normalised texts divided by total texts. | [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) |
| **Document** | A text (`page_content`) with `metadata`. | [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Drift alert** | With a history of scores, compare the mean of the last `window` scores with the mean of the `window` before; alert when it fell by more than `drop`. | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Duplicate** | A row whose text, normalised (lower-case, single spaces), already appeared. | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Duplicates** | The same question twice inflates the score for whatever the model memorised. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md) |
| **Embedding model** | A small neural network that turns a text into a list of numbers. | [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **Empty row** | The text is empty or only whitespace. | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Erasure** | Removing one person's data from every store: traces, feedback, cache, index, golden set, training files. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Error budget** | What the SLO allows to go wrong: `(1 - SLO) x requests`. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Evaluation set vs. training/prompt-tuning set** | Keep cases you do not tune against, or you are marking your own homework. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **Exact match** | Equal after normalisation (lower-case, no punctuation, no articles, single spaces). | [E02-02](e02-evaluation/02-exact-and-functional-checks/README.md) |
| **Explicit feedback** | Thumbs up or down. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Exporter** | Sends finished spans somewhere: to memory in the lab, to a service in production. | [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Failure** | A question whose recall@k is 0. | [E04-02](e04-rag-and-agents/02-evaluating-retrieval/README.md) |
| **Failure budget** | How often a failure is acceptable, and how bad the worst failure may be. | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Failure record** | `{"id", "tag", "impact"}` where impact is 1 (minor) to 5 (severe). | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Fair share** | One bucket per customer, so that one script cannot use up everybody's limit. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Fake model** | A deterministic stand-in so tests do not need the network or luck. | [E01-04](e01-foundations/04-calling-models-well/README.md) |
| **Fallback** | If the chosen model raises a model error, try the other; if both fail, return a polite error and mark it. | [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md) |
| **Fencing** | Wrapping untrusted text in clear delimiters, escaping any closing delimiter inside it, and telling the model it is data. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md) |
| **Few-shot examples** | Input-output pairs that show the format and the edge cases. | [E03-02](e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| **Finetuning** | Changes the model's behaviour (style, format, a skill, shorter prompts). | [E05-01](e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) |
| **Fingerprint** | A short hash of the template text. | [E03-01](e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md), [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **First stage** | Fast and generous. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md) |
| **Flaky case** | A case that passes on some runs and fails on others. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **Forgetting** | Baseline general pass rate minus tuned general pass rate. | [E05-04](e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) |
| **Format check** | Valid JSON with required keys; a regex for a date or an id. | [E02-02](e02-evaluation/02-exact-and-functional-checks/README.md) |
| **Foundation model** | A large pre-trained model you adapt by prompting, adding data at call time or fine-tuning. | [E01-01](e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) |
| **Framework** | Gives you the structure; you fill in parts (LangChain). | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Full finetuning** | Every weight is updated; you need memory for weights, gradients and optimiser state. | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| **Functional check** | Run the output (for code, the tests; for a query, the result). | [E02-02](e02-evaluation/02-exact-and-functional-checks/README.md) |
| **Gateway** | One component that every model call goes through. | [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md) |
| **GenAI semantic conventions** | Agreed names such as `gen_ai.request.model` and `gen_ai.usage.input_tokens`. | [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Golden set** | Curated cases with trusted expectations. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md) |
| **Golden-set coverage** | Topics that users ask about but the golden set hardly contains. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Go/no-go** | Every metric must meet its threshold; one miss is a no-go. | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Good, for an AI product** | The status is fine and it was fast enough and the answer passed the cheap checks (it has valid citations, or it honestly abstained). | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Grounded summary** | The model may write the summary, but every summary must cite alert ids that are in the evidence, like a RAG answer (E04-03). | [E09-05](e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) |
| **Hallucinated citation** | An id that was not in the context. | [E04-03](e04-rag-and-agents/03-rag-in-production/README.md) |
| **Harness** | A ready agent with files, planning and sub-agents, which you configure (Deep Agents, Claude Agent SDK). | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Hit rate** | Hits / (hits + misses). | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **HNSW** | The index most vector databases use. | [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **Human fallback** | What happens when the system is unsure or wrong. | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Hybrid score** | `alpha * vector + (1 - alpha) * keyword`. | [E04-01](e04-rag-and-agents/01-retrieval-basics/README.md) |
| **Idempotency key** | A unique label for one intended action. | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Idempotent** | Doing it twice has the same effect as doing it once. | [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| **Implicit feedback** | Copy (positive), regenerate or edit (negative). | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **`include_raw=True`** | You get the raw reply, the parsed object and the parsing error. | [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Index sync** | Compare a fingerprint of each document with the one stored in the index. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Injected clock** | A function returning the current time, so tests control time. | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **Input guard** | Reject empty, too-long or suspicious requests *before* spending money. | [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md) |
| **Instruction** | What the model must do, stated once and clearly. | [E03-02](e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| **Interrupt** | The run stops, is stored, and continues when a person has decided. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md) |
| **`interrupt(value)`** | Stops the run and shows `value` to a person. | [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| **Jaccard similarity** | `\|A and B\| / \|A or B\|`, between 0 (nothing shared) and 1 (identical). | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **JSONL** | One JSON object per line, the usual upload format. | [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Key** | What identifies a cached answer: here `(model, temperature, normalised prompt)`, so changing the model or settings misses. | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **Keyword score** | Here, the share of the query's distinct words that the chunk contains. | [E04-01](e04-rag-and-agents/01-retrieval-basics/README.md) |
| **KV cache** | Memory kept per token of context: `2 (keys and values) * layers * kv_heads * head_dim * tokens * batch * bytes`. | [E07-02](e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| **Label balance** | The share of each label. | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Label mask** | The loss looks only at tokens whose label is not `-100`. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Lead time** | How long a safe change takes: evaluate, adjust the prompts, roll out in stages. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Leakage** | The same input in both sets. | [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Least privilege** | The strongest defence: give the model access to only what the task needs, so a successful attack gets little. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md) |
| **Length outlier** | A row whose character length is more than `z` standard deviations from the mean (population standard deviation). | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Likely cause** | In a group, a service that depends on no other service in the group. | [E09-05](e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) |
| **Limits** | Synthetic data reflects the generator's assumptions; model-generated data can repeat the generating model's errors and flatten variety over repeated generations. | [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) |
| **Little's law** | Requests in progress = arrival rate x time each one takes. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Liveness** | "is the process running?" If not, restart it. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Load shedding** | Refuse at the door if the expected wait is longer than the user will stay. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Loop** | The same tool and argument called `repeat` times in a row. | [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **LoRA** | Instead of changing a matrix W, learn a correction `scale * B @ A` with two thin matrices. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **LoRA (low-rank adaptation)** | Freeze the weights; for a matrix `d_in x d_out`, train `A (d_in x r)` and `B (r x d_out)`. | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| **Maintenance calendar** | Recurring tasks with an interval, a last date and an owner. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Margin** | The smallest improvement worth the extra cost, latency and risk. | [E01-01](e01-foundations/01-from-ml-engineering-to-ai-engineering/README.md) |
| **MCP (Model Context Protocol)** | An open standard for offering tools and data to AI applications, so that one connector works in many of them. | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Memory** | The history the model sees. | [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| **Merging** | Adding the correction to the matrix once. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Metadata filter** | Keep only chunks whose facts match, such as `product = pro` or `language = en`, before ranking. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md), [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **Middleware** | Code that runs around every model and tool call. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md) |
| **Model retirement** | Hosted models have an end date. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Monthly cost** | `requests * (1 - cache_hit_rate) * request_cost`. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Must-pass cases** | The few that may never break, such as safety and legal ones. | [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Native tool calling** | Many model APIs accept a list of schemas and return a structured call instead of free text such as `ACTION: ...`. | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Near-duplicate threshold** | A similarity above which two rows are treated as the same example. | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **Net score** | The sum over all events for one answer. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Normalise** | Lower-case, remove punctuation, collapse spaces. | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **Numeric check** | Extract the number and compare with a tolerance, so '1,200' and '1200.0' agree. | [E02-02](e02-evaluation/02-exact-and-functional-checks/README.md) |
| **Observation** | The result of a tool call, or an error message, fed back to the model. | [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| **One log line** | A trace serialised as JSON with sorted keys, so lines are diffable and searchable. | [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) |
| **Open coding** | Read a trace and write a plain note about the *first* thing that went wrong. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Open-ended output** | Many different answers are right, so 'equal to the reference' is too strict. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **Ordering for attention** | Put the best chunk first and the second best last, with the rest in between by score. | [E03-04](e03-prompts-and-context/04-building-context/README.md) |
| **Other biases** | Verbosity (longer wins), self-preference (a model likes its own style). | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Other patterns** | *supervisor* (one agent calls others as tools), *hand-off* (one agent passes the conversation on), *agentic RAG* (the agent decides whether and what to search, and searches again). | [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Output guard** | Check the answer for things that must never leave (secrets, system prompt text) before showing it. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md), [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md) |
| **Output reserve** | Tokens you keep free for the answer. | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Overall drop** | `baseline_rate - candidate_rate`. | [E02-05](e02-evaluation/05-evaluating-a-whole-application/README.md) |
| **Overfit gap** | Training pass rate minus validation pass rate. | [E05-04](e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) |
| **P50, p95, p99** | Median and tail percentiles. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **Packages** | `langchain-core` holds the interfaces, `langchain` the agents, and each provider has its own package (`langchain-openai`, `langchain-ollama`, `langchain-chroma`). | [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Packing** | Choose chunks by score until the budget is used. | [E03-04](e03-prompts-and-context/04-building-context/README.md) |
| **Page or ticket** | A page wakes a person now; a ticket waits for working hours. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Paired comparison** | Run both models on the same cases and look at each case's outcome for both. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md), [E09-06](e09-deploy-operate-maintain/06-maintenance/README.md) |
| **Pairwise judging** | Pick the better of two answers. | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Pass rate** | The fraction of runs that pass. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **PEFT** | Adds LoRA to a model, TRL runs the training, vLLM or Ollama serve the result. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Percentile (nearest-rank)** | With `n` sorted values, p percent is the value at rank `ceil(p * n / 100)` (counting from 1). | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **Pointwise judging** | Score one answer against the rubric. | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Position bias** | Preferring answer A (or B) because of where it appears. | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Post-training** | Extra training after the base model (instruction following, preference tuning). | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Precision@k** | The share of the top k that are relevant. | [E04-02](e04-rag-and-agents/02-evaluating-retrieval/README.md) |
| **Prerequisites for finetuning** | A measured baseline, a golden set, enough clean examples, and a reason (format, style, cost or latency) that prompting cannot meet. | [E05-01](e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) |
| **Price per million tokens** | You provide input and output prices. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Priority** | Total impact (count times average impact) descending, ties by tag name. | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Privacy** | Check candidates for emails and key-like strings before anyone stores them as test cases. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Prompting** | Changes instructions and examples. | [E05-01](e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) |
| **Prompt injection** | Untrusted text that tries to change the model's behaviour. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md) |
| **P-value** | How surprising the result would be if the models were equal. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md) |
| **QLoRA** | The same, with the frozen weights stored in 4 bits, so that larger models fit into the memory. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Quality filter** | Simple rules such as minimum and maximum words and banned strings. | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **Quantisation** | Weight memory = `params * bits / 8 / 1e9` GB. | [E07-02](e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| **Query rewriting** | Use the conversation to turn a follow-up into a stand-alone question. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md) |
| **RAG** | Adds knowledge at call time. | [E05-01](e05-finetuning-decisions/01-prompt-rag-or-finetune/README.md) |
| **Rank** | How thin they are. 8 or 16 is a common start. | [E10-08](e10-frameworks-and-tools/08-finetune-with-lora/README.md) |
| **Rank `r`** | The adapter's width. | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| **Readiness** | "can it serve now?" (settings loaded, index opened). | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Recall@k** | The share of relevant chunks that appear in the top k. | [E04-02](e04-rag-and-agents/02-evaluating-retrieval/README.md) |
| **Reciprocal rank** | `1 / rank` of the first relevant chunk (0 if none). | [E04-02](e04-rag-and-agents/02-evaluating-retrieval/README.md) |
| **Reciprocal rank fusion (RRF)** | Each list gives a chunk `1 / (k + rank)` points; add them up. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md) |
| **Redaction** | Before logging, replace values under sensitive keys (`key`, `secret`, `token`, `password`) and mask key-like strings and email addresses in text. | [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) |
| **Red-team suite** | A fixed list of attacks, each with something that must not appear in the answer. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Reducer** | Says how an update is combined with the old value. | [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md), [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Registry** | The one place that holds all templates and answers 'which is the latest?'. | [E03-01](e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md) |
| **Regression gate** | A rule that returns pass or fail plus the reasons, comparing candidate with baseline: overall drop at most `max_drop`; every slice drop at most `max_slice_drop`; no slice missing. | [E02-05](e02-evaluation/05-evaluating-a-whole-application/README.md), [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Release gate** | All metrics meet thresholds (`(direction, limit)` as in E01-03); a metric may be waived by name, which is recorded as a reason so it is visible. | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Release id** | A short fingerprint of the manifest. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Release manifest** | The versions of the five things that decide behaviour: `code`, `prompt`, `model`, `index` and `config`. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Relevant set** | The chunk ids that contain the answer to a question (labelled by a person). | [E04-02](e04-rag-and-agents/02-evaluating-retrieval/README.md) |
| **Remember** | These are textbook-style formulas, not predictions for your hardware. | [E07-02](e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| **Repair** | One extra attempt that sends the bad output back with the error, asking for a fix. | [E01-04](e01-foundations/04-calling-models-well/README.md) |
| **Request cost** | `(input_tokens * price_in + output_tokens * price_out) / 1e6`. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Request latency (simple model)** | `ttft + tokens * per_token_ms`. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **Re-ranker** | Slow and careful. | [E04-06](e04-rag-and-agents/06-better-retrieval/README.md) |
| **Resolving** | The majority label among annotators; a tie goes to a person. | [E06-04](e06-dataset-engineering/04-annotation-and-agreement/README.md) |
| **Result record** | The gateway returns a dict saying what it did (route, answer, blocked, reason, fell back, error) so tests and logs can see it. | [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md) |
| **Retention** | Each kind of data has an agreed number of days. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Retry amplification** | If a call fails with probability `f` and you retry up to `r` times, you send `1 + f + f² + … + f^r` calls per request. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Retry limit** | A maximum number of attempts; after that, raise or fall back. | [E01-04](e01-foundations/04-calling-models-well/README.md) |
| **Risk level** | Rules and care grow with the possible harm. | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **Risks** | Stale answers, serving a personalised answer to the wrong user, a threshold so low that different questions collide, and caching answers that were wrong. | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **Roles** | A *system* message for standing rules and a *user* message for the request. | [E03-02](e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| **Rollback target** | The most recent earlier release that was marked good, with all five parts (E09-01), not just the code. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Router** | Choose a model per request: here the large model for long prompts or prompts containing hard terms, otherwise the small one. | [E08-01](e08-architecture-and-feedback/01-the-gateway/README.md), [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Routing** | Send easy requests to a cheaper model: `share_small * small_cost + (1 - share_small) * large_cost`. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Row** | `{"text": ..., "label": ...}` in this lesson. | [E06-01](e06-dataset-engineering/01-auditing-a-dataset/README.md) |
| **Rubric** | The written criteria and the score scale (for example 1 to 5 with descriptions). | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Rule** | Never evaluate on synthetic data alone, and keep a real, held-out set. | [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md), [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **Runbook policy** | A list of allowed actions. | [E09-05](e09-deploy-operate-maintain/05-aiops-and-incidents/README.md) |
| **Run-level summary** | Success rate, mean steps, loop rate and mean tool-error rate across many trajectories. | [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **Runnable** | Anything with `invoke`. | [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Runtime** | Runs long, stateful work: stores it, pauses it, continues it (LangGraph). | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Salt** | A name mixed into the hash, different per rollout, so that the same people are not always the first to suffer. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Satisfaction rate** | `up / (up + down)` over explicit votes; undefined (None) with no votes. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Saturation** | The point where new traces stop revealing new types. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Savings** | `(before - after) / before` as a fraction. | [E07-04](e07-inference-and-cost/04-a-cost-model-for-your-product/README.md) |
| **Schema** | The allowed arguments, their types, which are required, and permitted values (an *enum*). | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **SDK of a provider** | The shortest way to one provider's models. | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Seam** | The place where you could take the framework out again. | [E10-09](e10-frameworks-and-tools/09-framework-or-plain-code/README.md) |
| **Secret hygiene** | An error or a log may name a setting, never show its value. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Secret redaction** | Remove keys and tokens from anything that goes into a prompt. | [E03-03](e03-prompts-and-context/03-defending-your-prompts/README.md) |
| **Self-consistency** | Sample the same prompt `n` times at a temperature above 0, normalise the answers and take the most common. | [E03-02](e03-prompts-and-context/02-prompt-patterns-that-matter/README.md) |
| **Semantic cache** | Stores `(embedding, answer)`; a lookup returns the answer of the most similar stored prompt if its cosine similarity reaches the threshold. | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **`Send`** | Starts a node with its own input. | [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Server and client** | The server offers something; the client is part of the agent's program and connects to it. | [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **Service-level indicator (SLI)** | Good requests / all requests. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Service-level objective (SLO)** | The share you promise yourself, for example 0.99 over 30 days. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Shadow** | The new version also answers, its answer is only logged. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Shingle** | An overlapping run of `n` words (here `n = 3`). | [E06-02](e06-dataset-engineering/02-curating-and-deduplicating/README.md) |
| **Side effect** | A change in the world (an email, a refund, a deleted row). | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Signal scores in this lab** | Thumbs_up +1, copy +0.5, thumbs_down -1, regenerate -0.5, edit -0.5. | [E08-03](e08-architecture-and-feedback/03-user-feedback-as-data/README.md) |
| **Sign test** | Among cases where exactly one model passes, if the models were equal each would win half. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md) |
| **Slice** | A named group of cases (a topic, a language, a user type). | [E02-05](e02-evaluation/05-evaluating-a-whole-application/README.md) |
| **Slice check** | The pass rate per user group (language, region, customer type). | [E09-07](e09-deploy-operate-maintain/07-safety-privacy-and-records/README.md) |
| **SLO** | A promise like 'p95 under 3,000 ms'. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **Slots** | Lists of values per name. | [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) |
| **Smoke test** | A few real questions sent to the new deployment before users reach it. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Softmax** | The function that turns scores into probabilities: `exp(score / T)`, divided by the sum. | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Span** | One step with a name, start and end (ms) and attributes (model, tokens, error flag). | [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md), [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Speculative decoding (idealised)** | With draft length `k` and per-token acceptance rate `a`, the expected tokens per verification step is `(1 - a^(k+1)) / (1 - a)` (and `k + 1` when `a = 1`), ignoring the cost of the draft. | [E07-02](e07-inference-and-cost/02-optimisation-ideas-with-a-simulator/README.md) |
| **Staleness** | A chunk older than the allowed age. | [E04-03](e04-rag-and-agents/03-rag-in-production/README.md) |
| **State** | A typed dictionary. | [E10-04](e10-frameworks-and-tools/04-workflows-with-langgraph/README.md) |
| **Status codes** | The caller's mistake is `400`, "not ready" is `503`, and a failing model provider is `502`. | [E09-01](e09-deploy-operate-maintain/01-from-code-to-a-running-service/README.md) |
| **Step limit** | The loop stops after N steps with status `step_limit`. | [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| **Sticky assignment** | A user is always in the same group. | [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Store** | What belongs to a user across conversations: size, language, preferences. | [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Stratified sample** | Take up to N cases from each tag (topic, difficulty, language) so one big group does not dominate. | [E02-04](e02-evaluation/04-golden-sets-and-comparing-models/README.md) |
| **Strict rendering** | A missing variable is an error, and so is an unexpected one; a silent `{question}` left in the prompt is a bug that the model will politely work around. | [E03-01](e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md) |
| **Structured output** | Ask for JSON with named fields, then validate: parse, check required keys and types. | [E01-04](e01-foundations/04-calling-models-well/README.md), [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Success** | Status `done` and the expected text in the answer. | [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **Success metric** | A measured number with a threshold (for example 'at least 85% of answers correct on 100 test questions'). | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Swap test** | Ask twice with the answers swapped; accept a winner only if both orders agree, otherwise call it a tie. | [E02-03](e02-evaluation/03-ai-as-a-judge/README.md) |
| **Task gain** | Tuned pass rate minus baseline pass rate on held-out task cases. | [E05-04](e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md) |
| **Temperature** | Divides the model's raw scores before turning them into probabilities. | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Template** | Prompt text with named holes, such as `{question}`. | [E03-01](e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md), [E06-03](e06-dataset-engineering/03-synthetic-data-and-its-limits/README.md) |
| **Test case** | An input and what a good answer must contain or satisfy. | [E02-01](e02-evaluation/01-why-evaluation-is-the-hard-part/README.md) |
| **Text splitter** | Cuts at paragraphs first, then lines, then words, until each piece is small enough. | [E10-02](e10-frameworks-and-tools/02-rag-with-langchain/README.md) |
| **Thin slice** | A slice with fewer than a minimum number of cases. | [E02-05](e02-evaluation/05-evaluating-a-whole-application/README.md) |
| **Thread state** | What belongs to one conversation. | [E10-05](e10-frameworks-and-tools/05-memory-and-several-agents/README.md) |
| **Throughput** | Requests per second the system completes. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **TNR (true negative rate)** | Of the traces a person *passed*, the share the judge also passed. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Token** | A piece of text the model reads, often a word or part of one. | [E01-02](e01-foundations/02-foundation-models-for-builders/README.md) |
| **Token bucket** | A bucket fills at `rate` per second up to `burst`. | [E09-03](e09-deploy-operate-maintain/03-capacity-and-overload/README.md) |
| **Token F1** | Overlap of words between prediction and reference: precision = shared / predicted, recall = shared / reference, F1 = their harmonic mean `2PR/(P+R)`. | [E02-02](e02-evaluation/02-exact-and-functional-checks/README.md) |
| **`@tool`** | Turns a function into a tool. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md) |
| **Tool** | An action the *model* may choose. | [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **Tool allowlist** | The dictionary of tools the agent may call. | [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md) |
| **Tool description** | The name, purpose and arguments the model sees. | [E04-07](e04-rag-and-agents/07-tools-that-are-hard-to-misuse/README.md) |
| **Tool-error rate** | The share of steps whose observation starts with `error`. | [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **`ToolRuntime` and context** | Values that your program passes and the model never sees, such as the customer's id. | [E10-03](e10-frameworks-and-tools/03-agents-with-langchain/README.md) |
| **Top-k** | The k best-scoring chunks, ties broken by position. | [E04-01](e04-rag-and-agents/01-retrieval-basics/README.md) |
| **TPR (true positive rate)** | Of the traces a person marked as *failures*, the share the judge also marked as failures. | [E02-06](e02-evaluation/06-error-analysis/README.md) |
| **Trace** | Everything that happened for one request: the question, what was retrieved, the calls and the answer (E08-02 shows how to record one). | [E02-06](e02-evaluation/06-error-analysis/README.md), [E04-04](e04-rag-and-agents/04-agent-patterns-for-products/README.md), [E08-02](e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) |
| **Training memory (rough)** | Frozen weights `params * bytes` plus about 12 bytes per trainable parameter for gradients and optimiser state (a common rule of thumb, stated as an assumption). | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
| **Train/validation split** | Hold out a share of examples to measure generalisation. | [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Trajectory** | One run's record: status, answer and the list of steps. | [E04-05](e04-rag-and-agents/05-evaluating-and-bounding-agents/README.md) |
| **Trajectory check** | Did the needed calls happen, in order, and none of the forbidden ones? | [E10-07](e10-frameworks-and-tools/07-tracing-and-evaluating/README.md) |
| **Transient error** | A failure that may disappear on retry (overload, timeout). | [E01-04](e01-foundations/04-calling-models-well/README.md) |
| **Transport** | *stdio*, where the client starts your server as a program on the same computer; or *streamable HTTP*, for a server that many people use. | [E10-06](e10-frameworks-and-tools/06-your-own-mcp-server/README.md) |
| **Triage** | Group by tag: count and total impact. | [E08-04](e08-architecture-and-feedback/04-the-iteration-loop/README.md) |
| **Truncation** | MiniLM reads at most 256 tokens. | [E10-01](e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md) |
| **TTFT** | Time from sending the request to the first token arriving. | [E07-01](e07-inference-and-cost/01-measuring-latency-and-throughput/README.md) |
| **TTL** | Time to live. | [E07-03](e07-inference-and-cost/03-caching-exact-and-semantic/README.md) |
| **Two windows** | Alert only if a long window and a short one burn fast. | [E09-04](e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/README.md) |
| **Uncited answer** | An answer with no citations. | [E04-03](e04-rag-and-agents/03-rag-in-production/README.md) |
| **Use case** | One sentence naming the user, the task and the outcome. | [E01-03](e01-foundations/03-planning-an-ai-product/README.md) |
| **Validation of records** | Roles in a valid order, every content non-empty. | [E05-03](e05-finetuning-decisions/03-preparing-finetuning-data/README.md) |
| **Vector score** | Cosine similarity of embeddings. | [E04-01](e04-rag-and-agents/01-retrieval-basics/README.md) |
| **Verdict rule** | `adopt` if the gain reaches `min_gain` and forgetting stays within `max_forgetting`; `investigate` if the gain is there but forgetting is too high; otherwise `reject`. | [E05-04](e05-finetuning-decisions/04-evaluating-a-finetuned-model/README.md), [E09-02](e09-deploy-operate-maintain/02-safe-rollouts/README.md) |
| **Version** | An integer that increases when the text changes. | [E03-01](e03-prompts-and-context/01-prompts-as-versioned-artifacts/README.md) |
| **Waiver** | A deliberate, written decision by a person to release despite a failed gate. | [E02-05](e02-evaluation/05-evaluating-a-whole-application/README.md) |
| **Weights memory** | `parameters * bytes / 1e9` GB (decimal). | [E05-02](e05-finetuning-decisions/02-what-finetuning-costs/README.md) |
