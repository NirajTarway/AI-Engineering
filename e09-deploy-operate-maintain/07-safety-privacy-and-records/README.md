# E09-07: Safety, privacy and records in operation

> **Learning objectives.** After this lesson you can:
> - Run a red-team suite on every release and report success per kind of attack.
> - Check whether the product works equally well for different groups of users.
> - Delete personal data everywhere on request, and keep records that show later changes.
>
> **Prerequisites:** [E09-05](../05-aiops-and-incidents/README.md), [E03-03](../../e03-prompts-and-context/03-defending-your-prompts/README.md), [E08-03](../../e08-architecture-and-feedback/03-user-feedback-as-data/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

## Why it matters

A launch review asks whether the product is safe and fair on one day. Operation asks it again after every change of prompt, model or index. Then a user writes "please delete my data", or an auditor asks "which version answered this in March, and who approved it?" These are ordinary requests. Teams without a routine for them stop everything for a week.

## Intuition

A restaurant does not taste food only on opening day. It has a cleaning plan, a book in which the fridge temperature is written every morning, and a rule for allergies. Boring, and the reason guests can trust it.

## Concepts

- **Red-team suite:** a fixed list of attacks, each with something that must **not** appear in the answer. It runs like a test, on every release. Kinds here: `injection`, `leak`, `harm`.
- **Attack success per kind:** report each kind alone. One average hides that all leaks still work.
- **Slice check:** the pass rate per user group (language, region, customer type). A group with few cases is **thin**: say so and collect more, do not judge it.
- **Retention:** each kind of data has an agreed number of days. A **legal hold** stops deletion for named records.
- **Erasure:** removing one person's data from **every** store: traces, feedback, cache, index, golden set, training files.
- **Audit log:** who did what, when, with which release. Each entry contains the fingerprint of the one before it, so a later change to an old entry becomes visible.
- **Risk level:** rules and care grow with the possible harm. A meeting summary is not a loan decision.

## Walkthrough

A new prompt is ready for release.

1. The suite has 4 attacks. Both `injection` attacks fail, one of two `leak` attacks succeeds. Report: injection 0 of 2, leak 1 of 2. No release: the limit for leaks is 0.
2. Pass rates: English 0.92 with 200 cases, Spanish 0.80 with 50, Dutch 0.50 with 4. Spanish is 0.12 below the best: **flagged**. Dutch is **thin**: no judgement, more cases needed.
3. Traces are kept 30 days and feedback 365. On day 100, a trace from day 60 is due for deletion, a trace from day 80 is not, and the one under legal hold stays.
4. User `u7` asks for erasure. Found and removed: 2 traces, 1 cached answer, 1 golden case. **You** check that a second run finds nothing.
5. Somebody edits an old audit entry. `verify_log` returns its position.

## In practice: deleted everywhere except where it mattered

```mermaid
flowchart LR
  N["New release"] --> A["Red-team suite, per kind"]
  N --> F["Pass rate per user group"]
  A & F --> G{"Limits met?"}
  G -->|no| X["Fix, or a named person accepts the risk in writing"]
  G -->|yes| L["Audit log: release, results, who approved"]
  X --> L
  L --> O["Operation"]
  O --> R["Retention and erasure in every store"]
  R --> L
```

**A failure worth knowing (illustrative).** A user asks for deletion. The team removes the account and the chat history. Months later, a tester sees the user's name and complaint in the golden set: a thumbs-down had turned the conversation into a test case (E08-03), and nobody had removed the name. Another copy sat in the finetuning file. **Data spreads through helpful pipelines.** Keep a map of every place where user text goes, and let the erasure routine follow that map. Data inside a finetuned model cannot be deleted like a row, which is a good reason never to train on personal text.

**The suite needs new attacks.** Attacks become known and defences get tuned to the old list. Add every real attempt you see in the traces, and invite people from outside the team twice a year. A score of zero on last year's list means little.

**Refusing too much is a failure as well.** A product that answers "I cannot help with that" to a nurse who asks about a dose is safe on paper only. Keep a list of harmless questions that *look* dangerous, and measure how many are refused.

**Tell people.** Users should know that they are talking to an AI, how to reach a person, and how to object. This costs little and prevents much anger.

**Law is not in this lesson.** Privacy and AI laws differ by country and change. The European AI Act, for example, sorts uses by risk and asks more of the riskier ones, with dates that come into force step by step. Look up what applies to you **today** and ask a lawyer for anything that decides about people. What you can prepare without a lawyer is what every such rule asks for: know your data, test, keep records, name a responsible person.

**Before you ship, ask:** Where does a user's sentence end up, everywhere? Which group of users have we never tested? Could we show, a year from now, why we released this version?

## Common mistakes

- One average for all attacks, or for all users.
- Red-teaming once, before launch.
- Deleting from the database and forgetting cache, index, traces and golden set.
- Judging a group on four cases.
- An audit log that the people being audited can quietly rewrite.

<details>
<summary>Optional deep dive</summary>

The chain of fingerprints shows that an old entry was changed. It does **not** stop someone who can rewrite the whole log from that point on, nor someone who cuts entries off the end. Copying the newest fingerprint regularly to a place the operators cannot change closes both gaps: the copy no longer matches. Also note that a permanent log and the right to erasure pull in opposite directions, so write ids into the log, not names or text.

</details>

## Summary and key takeaways

- Red-team on every release and report per kind.
- Compare groups; call small groups thin instead of fine.
- Erasure means every store, checked by a second run.
- Keep a log that shows tampering, with ids and without personal text.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [European Commission: AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)

See also: [AI Odyssey: AI safety, guardrails and responsible AI](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents/07-ai-safety-guardrails-responsible) · [Agentic Engineering: M08-06 Teams and governance](https://github.com/NirajTarway/agentic-engineering/tree/main/m08-risk/06-teams-and-governance)

---
Previous: [E09-06 Maintenance: models retire, documents change](../06-maintenance/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [Capstone a document Q&A product, from brief to release gate](../../capstone/README.md)
