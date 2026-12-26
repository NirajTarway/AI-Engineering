# E09: Deploy, operate, maintain

Passing the release gate is the beginning of a product's life, not the end. You will turn code into a running service, release it in stages with a way back, plan for load, decide when to wake someone, let AI help with operations inside firm limits (AIOps), and keep models, documents, data and records in order for years. Together this is often called LLMOps.

| Lesson | Title | Time |
|---|---|---|
| [E09-01](01-from-code-to-a-running-service/README.md) | From code to a running service | 60 min |
| [E09-02](02-safe-rollouts/README.md) | Safe rollouts: shadow, canary, rollback | 55 min |
| [E09-03](03-capacity-and-overload/README.md) | Capacity, rate limits and overload | 55 min |
| [E09-04](04-slos-alerts-and-error-budgets/README.md) | SLOs, alerts and error budgets | 50 min |
| [E09-05](05-aiops-and-incidents/README.md) | AIOps: AI that helps run systems | 60 min |
| [E09-06](06-maintenance/README.md) | Maintenance: models retire, documents change | 50 min |
| [E09-07](07-safety-privacy-and-records/README.md) | Safety, privacy and records in operation | 55 min |

**AI Odyssey overlap (linked, not repeated):** AI Odyssey [20-mlops](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops) ([being written; read this until then](../WHILE_YOU_WAIT.md#deploying-an-application)) is about Docker, serving a model, monitoring drift and deploying an LLM application. Here you build the decisions around them: ready or not, go or roll back, wake someone or not, run or ask.

**No cloud account needed.** The labs run on your computer, so nothing here is tied to one provider. They do not cover infrastructure as code, Kubernetes or a cloud's own tools: learn those from your platform's documentation once you know which platform you will use.

**Book companion:** [Chip Huyen, *AI Engineering*](https://huyenchip.com/books/) (reading companion; this course does not copy it). See also [REFERENCES.md](../REFERENCES.md).

Next: [E10 Frameworks and tools](../e10-frameworks-and-tools/README.md)
