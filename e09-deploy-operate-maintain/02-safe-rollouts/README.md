# E09-02: Safe rollouts: shadow, canary, rollback

> **Learning objectives.** After this lesson you can:
> - Send a stable share of users to a new release, and widen it in stages.
> - Decide "go", "wait" or "roll back" with a rule written before the rollout.
> - Run a new version in the shadow without any user seeing it.
>
> **Prerequisites:** [E09-01](../01-from-code-to-a-running-service/README.md), [E02-04](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · **Time:** about 55 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How bad may a release be before the canary sees it?](images/picture.png)

The old version is bad in 4% of requests, and the rule allows 6%. With 200 canary requests a release at 8% still passes about one time in five.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/02-safe-rollouts/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

The golden set says the new prompt is better. The golden set has 200 cases; tomorrow brings 20,000 questions nobody imagined. A staged rollout limits how many people meet a mistake, and a rehearsed way back limits for how long.

## Intuition

A cook tries a new sauce first alone in the kitchen (shadow), then on one table (canary), then on the whole room. The old pot stays warm until the evening is over. Nobody throws it away because the first table smiled.

## Concepts

- **Shadow:** the new version also answers, its answer is only logged. The user always gets the old one, even when the new one crashes. Costs double, risks nothing.
- **Canary:** a small share of real users gets the new version. Here that is `5%`, then `25%`, then `100%`.
- **Sticky assignment:** a user is always in the same group. Hash the user id into a bucket from 0 to 99; the first `percent` buckets get the new version. Widening only adds users, it never moves one back.
- **Salt:** a name mixed into the hash, different per rollout, so that the same people are not always the first to suffer.
- **Bad outcome:** one yes/no signal per request, for example an error, a missing citation or a thumbs-down.
- **Verdict rule:** `wait` until the canary has `min_n` requests; `rollback` if its bad rate is above the old rate plus `max_extra`; otherwise `go`. If the canary already has more bad outcomes than a full sample may have, roll back **now**.
- **Rollback target:** the most recent earlier release that was marked good, with all five parts (E09-01), not just the code.

## Walkthrough

The old version is bad in 40 of 1,000 requests (0.04). You allow 0.02 extra, so the limit is 0.06, and `min_n` is 200.

1. After 100 canary requests, 5 are bad. Rate 0.05, but the sample is too small: `wait`.
2. After 200 requests, 12 are bad: 0.06, exactly the limit: `go` to the next stage.
3. With 13 bad of 200 the verdict is `rollback`.
4. With 13 bad after only 50 requests it is `rollback` at once: even 150 perfect answers could not bring it to 12.
5. Stages 5, 25, 100: `go` moves 5 to 25; `rollback` moves any stage to 0. **You** wrote these numbers down before the rollout.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| True bad rate | 200 requests | 1,000 requests | 5,000 requests |
| --- | --- | --- | --- |
| 4% | 6% | 0% | 0% |
| 5% | 20% | 7% | 0% |
| 6% | 42% | 47% | 48% |
| 7% | 65% | 88% | 100% |
| 8% | 82% | 99% | 100% |
| 12% | 100% | 100% | 100% |

- Clear disasters are caught by any canary; the size matters for small damage.
- A release at 5% is within the rule, and still a canary of 200 stops it one time in five. Close to the limit, the verdict is mostly luck.
- Decide the size before the rollout. Looking again and again until it says "go" is cheating.

**Where this picture is wrong:** One look at the end of the stage. The lab's rule can also stop early, when the allowed number of bad requests is used up.
<!-- end results -->

## In practice: the canary that was too small to sing

```mermaid
flowchart LR
  G["Offline gate passed"] --> S["Shadow: log only"]
  S --> C["Canary 5%"]
  C --> V{"Verdict"}
  V -->|wait| C
  V -->|go| W["Next stage: 25%, then 100%"]
  W --> V
  V -->|rollback| R["Last good release, all five parts"]
  R --> E["Failures become test cases"]
```

**A failure worth knowing (calculated, not told).** Take the walkthrough's rule. If the new version is truly twice as bad (8% instead of 4%), a canary of 200 requests catches it about 82% of the time, so nearly one time in five you widen a bad release. If the new version is exactly as good as the old one, the rule still rolls it back about 6% of the time. With 1,000 requests those numbers become 99% and 0.1%. **The size of the canary decides what it can see.** Small harms need large samples; a canary is for catching big ones quickly.

**Watch the right signal.** Errors and latency show up at once. Wrong answers do not: they look perfect to the server. Put at least one quality signal in "bad outcome", such as answers without a valid citation (E04-03), even if it is imperfect.

**Some things do not roll back.** You can restore a prompt in seconds. You cannot unsend an email the agent sent, and a new index format may be unreadable to the old code. Before a release, ask which effects stay. For stored data, first deploy code that reads **both** formats, then write the new one.

**Shadow has side effects too.** If the shadow version can call tools, it will really send the refund, twice. Give it read-only tools (E04-07). And user text now goes to a second model: check that you are allowed to send it there.

**Before you ship, ask:** How long does a rollback take, and when did we last practise it? Which harm is too small for our canary to see? Who may press the button at night without asking?

## Common mistakes

- Choosing the verdict rule after looking at the numbers.
- Random assignment per request, so one user gets both versions.
- Rolling back the code and forgetting the prompt or the index.
- Widening because "nobody complained" after an hour.
- A shadow version with tools that act on the world.

<details>
<summary>Optional deep dive</summary>

Looking at the results after every request and stopping at the first good or bad moment inflates false alarms, because you give luck many chances. The lab's early stop avoids this trap in one direction only: it fires when the final verdict can no longer change. Proper sequential tests exist; if a rollout decision is worth a lot, ask a statistician before, not after.

</details>

## Summary and key takeaways

- Shadow, canary, everyone: each stage has a rule and a way back.
- Assign users by hash, so groups are stable and only grow.
- Small canaries catch big harms only.
- Roll back all five parts together, and practise it.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/02-safe-rollouts/lab.ipynb)

**Say it aloud:** [interview questions for E09](../../study/interview/e09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/)
- [Martin Fowler: Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)
- [Pete Hodgson: Feature Toggles](https://martinfowler.com/articles/feature-toggles.html)

See also: [Agentic Engineering: M10-02 Releases you can undo](https://github.com/NirajTarway/agentic-engineering/tree/main/m10-operations/02-releases-you-can-undo)

---
Previous: [E09-01 From code to a running service](../01-from-code-to-a-running-service/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [E09-03 Capacity, rate limits and overload](../03-capacity-and-overload/README.md)
