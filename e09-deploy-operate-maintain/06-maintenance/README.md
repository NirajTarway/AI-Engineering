# E09-06: Maintenance: models retire, documents change

> **Learning objectives.** After this lesson you can:
> - Plan a model change before the provider's retirement date forces it.
> - Keep a search index in step with its documents, including deletions.
> - Keep the golden set and the routine work from going stale.
>
> **Prerequisites:** [E09-02](../02-safe-rollouts/README.md), [E04-03](../../e04-rag-and-agents/03-rag-in-production/README.md), [E02-06](../../e02-evaluation/06-error-analysis/README.md) · **Time:** about 50 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![How old may the index be?](images/picture.png)

The longer the index is not synchronised, the more answers come from outdated documents. How often you must sync depends on how fast your documents change.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/06-maintenance/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

A finished AI product decays even if nobody touches it. The provider retires the model, documents change, users ask new questions, and the golden set slowly describes a product that no longer exists. Building takes weeks; keeping it true takes years. Most of that work is dull, predictable and easy to forget, so it belongs in a calendar.

## Intuition

A garden, not a statue. Nothing dramatic happens in any week: some watering, some weeding. Skip it for a season and you start again.

## Concepts

- **Model retirement:** hosted models have an end date. After it, calls fail. Providers publish the dates; somebody must read them.
- **Lead time:** how long a safe change takes: evaluate, adjust the prompts, roll out in stages. The lab uses 60 days.
- **Paired comparison:** run the old and the new model on the **same** cases and look at each case: *fixed* (was wrong, now right) and *broken* (was right, now wrong). Equal averages can hide many broken cases.
- **Must-pass cases:** the few that may never break, such as safety and legal ones.
- **Index sync:** compare a fingerprint of each document with the one stored in the index. The result is three lists: **add**, **update** and **delete**. The delete list is the one people forget.
- **Golden-set coverage:** topics that users ask about but the golden set hardly contains.
- **Maintenance calendar:** recurring tasks with an interval, a last date and an owner.

## Walkthrough

Today is 2026-12-26.

1. `small-1` retires on 2027-01-31, in 36 days. That is inside the 60 days: **start now**. `embed-1` retired on 2026-12-01: **overdue**. `large-3` has until 2027-09-01: nothing to do yet.
2. On 5 cases the old model passes c1, c2 and c3, the new one c1, c3 and c4. Both score 0.6. But c4 is fixed and **c2 is broken**: verdict `review`. If c2 is a must-pass case: `hold`.
3. The index knows `policy`, `hours` and `old-offer`. The source has a changed `policy`, the same `hours` and a new `warranty`. Plan: add `warranty`, update `policy`, delete `old-offer`.
4. 20% of last week's questions are about `delivery`, and the golden set has one such case: a gap.
5. The task "restore a backup" was never done: it comes first. **You** put a name next to it.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Changes per day | Sync every hour | Every day | Every week | Every month |
| --- | --- | --- | --- | --- |
| 0.2% | 0.00% | 0.10% | 0.70% | 2.94% |
| 2.0% | 0.04% | 1.00% | 6.75% | 25.00% |
| 10.0% | 0.22% | 5.09% | 29.26% | 69.66% |

- Just before the sync is the worst moment, and on average half of that is outdated.
- Slow documents need no hourly sync; prices and opening hours do: use different intervals.
- Deleted documents are the dangerous ones: the product keeps quoting an offer that no longer exists.

**Where this picture is wrong:** All documents are equally popular and change independently. In reality people ask about exactly what has just changed.
<!-- end results -->

## In practice: the offer that would not die

```mermaid
flowchart LR
  C["Calendar"] --> M["Model dates"]
  C --> I["Index sync"]
  C --> G["Golden-set coverage"]
  C --> D["Libraries, keys, backups"]
  M --> E["Paired comparison, old and new"]
  E -->|"must-pass broken"| H["Hold: adjust prompt or choose another model"]
  E -->|"some broken"| P["A person reads the broken cases"]
  E -->|"none broken"| R["Staged rollout"]
  P --> R
```

**A failure worth knowing (illustrative).** A shop ends its spring offer and deletes the page. The nightly job adds new and changed pages to the index. Nobody wrote the part that removes pages. In November, the assistant is still promising the spring discount, with a citation. **The index is a copy, and copies need deletion.** The same gap keeps personal data alive after a user asked you to erase it (E09-07).

**"Better model" is not "same prompt, better answers".** Prompts are tuned to the habits of one model. A newer one may be cleverer and still ignore your output format, refuse more often or write twice as much. Plan prompt work into every model change, and compare cost and latency as well as quality.

**A new embedding model means a new index.** Vectors from two embedding models cannot be compared. Rebuild everything into a second index, evaluate retrieval on it (E04-02), then switch. Never mix.

**The model may change behind its name.** Some names point to "the latest version". Pin a dated version when the provider offers one, and run a small daily check on fixed cases, so that you hear about a change from your chart and not from your users.

**Ordinary software ages too.** Libraries get security fixes, keys should be replaced, certificates expire, backups must be **restored** once in a while to prove that they work. An AI product has all of this *plus* the list above.

**Retiring a feature is maintenance too.** If hardly anyone uses it, switching it off saves the evaluation, the index and the alarms that belong to it.

**Before you ship, ask:** Which retirement date comes first, and who knows it? When a document is deleted, how long until the assistant forgets it? What would break if nobody touched this product for six months?

## Common mistakes

- Learning about a retirement from the first failed call.
- Comparing only the averages of two models.
- A sync that adds and updates but never deletes.
- A golden set from launch week, three years later.
- Tasks that belong to "the team", which means nobody.

<details>
<summary>Optional deep dive</summary>

How many broken cases are too many? Use the sign test of E02-04 on fixed and broken cases: 6 fixed and 5 broken is a coin toss, while 15 fixed and 3 broken is hard to explain by luck. Then read the broken ones anyway: a model can win the count and lose the three cases that matter to your largest customer.

</details>

## Summary and key takeaways

- Know every retirement date; start two months before.
- Compare models case by case, not by average.
- Sync means add, update **and** delete.
- Refresh the golden set from real questions; give every routine task an interval and a name.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/06-maintenance/lab.ipynb)

**Say it aloud:** [interview questions for E09](../../study/interview/e09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/)
- [MLOps: Machine Learning Operations](https://ml-ops.org/)

See also: [E02-04 Golden sets and comparing models](../../e02-evaluation/04-golden-sets-and-comparing-models/README.md) · [Agentic Engineering: M10-05 Maintenance with agents](https://github.com/NirajTarway/agentic-engineering/tree/main/m10-operations/05-maintenance-with-agents)

**With real tools:** [E10-01 real embeddings and a vector database](../../e10-frameworks-and-tools/01-embeddings-and-vector-database/README.md)

---
Previous: [E09-05 AIOps: AI that helps run systems](../05-aiops-and-incidents/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [E09-07 Safety, privacy and records in operation](../07-safety-privacy-and-records/README.md)
