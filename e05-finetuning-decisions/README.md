# E05: Finetuning decisions

Finetuning is one tool among prompting, retrieval and training. This module is about the decision, the cost, the data and the evidence, not about running a GPU job: you will build the decision rules, estimate what parameter-efficient finetuning saves, prepare clean training data, and judge a tuned model against its baseline.

| Lesson | Title | Time |
|---|---|---|
| [E05-01](01-prompt-rag-or-finetune/README.md) | Prompt, RAG or finetune? | 45 min |
| [E05-02](02-what-finetuning-costs/README.md) | What parameter-efficient finetuning costs and saves | 45 min |
| [E05-03](03-preparing-finetuning-data/README.md) | Preparing finetuning data | 50 min |
| [E05-04](04-evaluating-a-finetuned-model/README.md) | Evaluating a finetuned model | 45 min |

**AI Odyssey overlap (linked, not repeated):** AI Odyssey [18-fine-tuning](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/18-fine-tuning) ([being written; read this until then](../WHILE_YOU_WAIT.md#fine-tuning)) is about how finetuning, LoRA and RLHF work, with a small model to tune. Here you decide whether to, prepare the data, and evaluate the result. These labs are calculations and data exercises: **they do not train anything**.

**The same with real tools:** here you build the parts yourself; in module E10 you use the ones that teams use: [E10-08 fine-tune with LoRA and serve it](../e10-frameworks-and-tools/08-finetune-with-lora/README.md).

**Book companion:** [Chip Huyen, *AI Engineering*](https://huyenchip.com/books/) (reading companion; this course does not copy it). See also [REFERENCES.md](../REFERENCES.md).

Next: [next module](../e06-dataset-engineering/README.md)
