# E09-04: SLOs, alerts and error budgets

> **Learning objectives.** After this lesson you can:
> - Define a "good" request for an AI product, including answers that are fast but wrong.
> - Turn an SLO into an error budget and a burn rate.
> - Write alerts that wake someone only when a person must act now.
>
> **Prerequisites:** [E09-02](../02-safe-rollouts/README.md), [E08-02](../../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How long until the error budget is gone?](images/picture.png)

Four error rates, one budget of 1% for 30 days. The slope is the burn rate: 1 lasts the month, 20 is gone in a day and a half.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Traces tell you what happened. Somebody still has to decide when it is bad enough to act, at three in the morning or on Monday. Teams that skip that decision get one of two results: silence during an outage, or so many alarms that everyone mutes them. An SLO is that decision, written down while everyone is calm.

## Intuition

An error budget is like a monthly allowance for mistakes. Spend a little every day and nobody worries. Spend half of it in one evening and somebody should look **now**, although there is money left. How fast you spend matters more than the last coin.

## Concepts

- **Service-level indicator (SLI):** good requests / all requests.
- **Good, for an AI product:** the status is fine **and** it was fast enough **and** the answer passed the cheap checks (it has valid citations, or it honestly abstained).
- **Service-level objective (SLO):** the share you promise yourself, for example 0.99 over 30 days. (An SLA is a contract with a customer; keep it looser than your SLO.)
- **Error budget:** what the SLO allows to go wrong: `(1 - SLO) x requests`.
- **Burn rate:** bad share now / allowed bad share. At 1 the budget lasts exactly 30 days; at 10 it lasts three.
- **Two windows:** alert only if a long window **and** a short one burn fast. The long one proves that it matters, the short one that it is still happening.
- **Page or ticket:** a page wakes a person now; a ticket waits for working hours. The numbers in this lab follow the example in Google's SRE Workbook: page at 14.4 (1 hour and 5 minutes) or 6 (6 hours and 30 minutes), ticket at 1 (3 days and 6 hours).
- **Budget policy:** what changes when the budget is low: release more carefully, or stop feature releases and repair.

## Walkthrough

The SLO is 0.99 over 30 days, with 100,000 requests in that time.

1. The budget is `0.01 x 100,000 = 1,000` bad requests.
2. So far 650 were bad: 35% of the budget is left.
3. Today 2% of the requests are bad. Burn rate `0.02 / 0.01 = 2`: at this speed a full budget lasts 15 days, and the remaining 35% lasts `0.35 x 30 / 2 = 5.25` days. A ticket, not a page.
4. Tonight a bad release makes 20% fail. Burn rate 20 in the last hour and in the last 5 minutes: **page**.
5. Ten minutes after the rollback the 5-minute window is clean. The hour still looks terrible, but the page stops by itself. **You** write the incident report (E09-05) in the morning.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Bad requests | Burn rate (SLO 99%) | Full budget lasts | Two hours of it cost |
| --- | --- | --- | --- |
| 0.5% | 0.5 | 60.0 days | 0.1% |
| 1.0% | 1 | 30.0 days | 0.3% |
| 2.0% | 2 | 15.0 days | 0.6% |
| 20.0% | 20 | 1.5 days | 5.6% |

- The alarm should not ask "are there errors?" but "how fast do we use up what we may use?"
- A short, violent incident can cost less than a small error nobody looks at for weeks.
- A stricter SLO makes every line steeper: 99.9% leaves ten times less.

**Where this picture is wrong:** The same traffic all day. A night incident costs less of a budget that counts requests.
<!-- end results -->

## In practice: everything green, every answer wrong

```mermaid
flowchart LR
  T["Traces"] --> G{"Good? status, speed, cheap quality checks"}
  G --> S["SLI: good / all"]
  S --> B["Burn rate per window"]
  B -->|"fast in a long AND a short window"| P["Page a person now"]
  B -->|"slow but steady"| K["Ticket for working hours"]
  S --> L["Budget left"]
  L --> R["Release policy"]
```

**A failure worth knowing (illustrative).** A document loader breaks and the index is empty. The assistant answers every question with "I could not find that in our documents". Each reply is quick, polite, and has status 200. All charts are green for two days. **An honest refusal is good once and terrible a thousand times.** Therefore watch the abstention *rate* as its own signal, next to the SLI: a jump from 8% to 60% is an incident even if every single request counts as good.

**Alert on symptoms, not on causes.** "Users get bad answers" deserves a page. "Memory is at 85%" does not: perhaps nobody is hurt. Keep causes on the dashboard, where you look after the page.

**Every page needs three things:** what the user feels, where to look first, and what may be done at once (roll back? switch the model?). That text is a *runbook*. A page without one tells a tired person only that something is wrong.

**Count your alarms.** If a page did not need action, change it or delete it the same week. People who are woken for nothing stop believing the pager, and that is the most expensive failure of all.

**Low traffic breaks percentages.** With 20 requests an hour, one failure is 5% and a burn rate of 5. Use longer windows, count failures instead of shares, or send artificial test questions around the clock.

**Before you ship, ask:** Which failure of our product would leave every chart green? Who gets the page, and is that person allowed to roll back? When did an alarm last lead to an action?

## Common mistakes

- Promising 100%: then every change is forbidden.
- Counting only errors as bad, never wrong or slow answers.
- Paging on a single short spike, or on a cause that hurts nobody.
- A budget with no consequence when it is empty.
- Choosing the SLO that you happen to meet today without asking what users need.

<details>
<summary>Optional deep dive</summary>

Why 14.4? A 30-day budget is spread over 720 hours. Burning 2% of it in one hour means `0.02 x 720 = 14.4` times the normal speed. In the same way 5% in 6 hours gives 6, and 10% in 3 days gives 1. Choose the share you are willing to lose before you wake somebody, and the threshold follows.

</details>

## Summary and key takeaways

- Good means working, fast **and** passing the cheap quality checks.
- Budget = what the SLO allows to fail; burn rate = how fast you spend it.
- Page for fast burn in two windows; ticket for slow burn.
- Watch the abstention rate separately.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/04-slos-alerts-and-error-budgets/lab.ipynb)

**Say it aloud:** [interview questions for E09](../../study/interview/e09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [Google SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/)
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)

See also: [AI Odyssey: monitoring, data drift and retraining](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/05-monitoring-data-drift-retraining) ([being written; read this until then](../../WHILE_YOU_WAIT.md#monitoring-and-drift)) · [E08-04 The iteration loop](../../e08-architecture-and-feedback/04-the-iteration-loop/README.md)

---
Previous: [E09-03 Capacity, rate limits and overload](../03-capacity-and-overload/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [E09-05 AIOps: AI that helps run systems](../05-aiops-and-incidents/README.md)
