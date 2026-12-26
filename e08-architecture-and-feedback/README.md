# E08: Architecture and feedback

A model call is one box in a larger system. You will build the gateway around it (guards, routing, fallback), make it observable with traces that do not leak secrets, turn user feedback into evaluation cases, and close the loop from failures to the next release.

| Lesson | Title | Time |
|---|---|---|
| [E08-01](01-the-gateway/README.md) | The gateway: guards, routing and fallback | 55 min |
| [E08-02](02-observability-for-llm-apps/README.md) | Observability for LLM apps | 50 min |
| [E08-03](03-user-feedback-as-data/README.md) | User feedback as data | 45 min |
| [E08-04](04-the-iteration-loop/README.md) | The iteration loop | 50 min |

**AI Odyssey overlap (linked, not repeated):** AI Odyssey is the place for [monitoring and drift](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) ([being written; read this until then](../WHILE_YOU_WAIT.md#monitoring-and-drift)) and [AI safety and guardrails](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/07-ai-safety-guardrails-responsible) ([being written; read this until then](../WHILE_YOU_WAIT.md#ai-safety-and-guardrails)). Here you build the product-side pieces.

**The same with real tools:** here you build the parts yourself; in module E10 you use the ones that teams use: [E10-07 tracing with OpenTelemetry](../e10-frameworks-and-tools/07-tracing-and-evaluating/README.md).

**Book companion:** [Chip Huyen, *AI Engineering*](https://huyenchip.com/books/) (reading companion; this course does not copy it). See also [REFERENCES.md](../REFERENCES.md).

Next: [E09 Deploy, operate, maintain](../e09-deploy-operate-maintain/README.md)
