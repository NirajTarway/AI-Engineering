# E09-01: From code to a running service

> **Learning objectives.** After this lesson you can:
> - Read configuration from the environment, fail early when it is wrong, and never print a secret.
> - Give every release one id that covers code, prompt, model, index and configuration.
> - Tell "the process is alive" apart from "the service is ready", and test a deployment with a smoke test.
>
> **Prerequisites:** [E08-04](../../e08-architecture-and-feedback/04-the-iteration-loop/README.md), [E08-02](../../e08-architecture-and-feedback/02-observability-for-llm-apps/README.md) · **Time:** about 60 minutes · **Tools:** Python 3.11+ and a terminal. No API key, no GPU, no money: the lab runs offline.

<!-- picture: made by tools/build_playgrounds.py -->
## The picture

![What does a readiness check save?](images/picture.png)

Four copies are replaced one by one, and each new copy needs 20 seconds to load its index. Without a readiness check, users pay for the loading time.

**Play with it:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/01-from-code-to-a-running-service/playground.ipynb) or open [playground.ipynb](playground.ipynb) in your editor. Answer its "Predict first" questions, then move the sliders. *(Calculated, not measured on a real model.)*
<!-- end picture -->

## Why it matters

Everything so far ran when you typed a command. Users need something that is always on, starts by itself after a crash, can be replaced without them noticing, and says clearly when it is not well. Most first deployments of AI products fail on ordinary things: a missing setting, a key in a log, or nobody knowing which prompt is live.

## Intuition

Think of opening a restaurant kitchen instead of cooking at home. The recipe is the same, but now there is a checklist before opening (configuration), a sign on the door that says open or closed (readiness), a label on every dish with its batch number (release id), and one test meal before the first guest (smoke test).

## Concepts

- **Configuration in the environment:** settings that differ between your laptop, a test system and production are read from environment variables, not written in code. Check them all at start and stop with a clear message if one is missing.
- **Secret hygiene:** an error or a log may name a setting, never show its value.
- **Release manifest:** the versions of the five things that decide behaviour: `code`, `prompt`, `model`, `index` and `config`. A normal service has one or two of these; an AI product has five, and changing any one is a release.
- **Release id:** a short fingerprint of the manifest. Put it on every trace (E08-02), so that a bad answer leads to the exact combination that produced it.
- **Liveness:** "is the process running?" If not, restart it. Keep this check trivial: it must not call the model.
- **Readiness:** "can it serve now?" (settings loaded, index opened). If not, send no traffic, but do not restart.
- **Smoke test:** a few real questions sent to the new deployment before users reach it.
- **Status codes:** the caller's mistake is `400`, "not ready" is `503`, and a failing model provider is `502`. Different causes need different alarms.

## Walkthrough

You start the service without `LLM_API_KEY`.

1. `load_config` raises `missing settings: LLM_API_KEY`. The process stops at once, before any user is affected.
2. You set the key. `public_config` prints `api_key: [set]`, which is enough to debug and safe to log.
3. The manifest says code `a1b2c3`, prompt `v7`, model `small-2`, index `2026-12-20`, config `prod`. Its release id has 8 characters. You change only the prompt to `v8`: the id changes, and `changed_parts` answers `["prompt"]`.
4. The index is still loading, so `/readyz` answers 503 while `/livez` answers 200: no traffic, and no restart.
5. The smoke test asks two known questions and returns an empty list of failures. **You** decide to send users.

<!-- results: made by tools/build_playgrounds.py -->
## Results from the playground

| Loading time | Failed requests without the check | With the check |
| --- | --- | --- |
| 1 s | 50 | 0 |
| 5 s | 250 | 0 |
| 20 s | 1,000 | 0 |
| 60 s | 3,000 | 0 |

- Without the check a quarter of all requests fails during every loading phase, in every release.
- With the check there is no error, but one copy less to carry the load: replace copies one at a time.
- "The process runs" and "it can answer" are different questions.

**Where this picture is wrong:** Even load and exact times. If the remaining copies are already busy, taking one away makes everything slow (E09-03).
<!-- end results -->

## In practice: the health check that made the outage worse

```mermaid
flowchart LR
  S["Process starts"] --> C{"Settings complete?"}
  C -->|no| X["Stop with a clear message"]
  C -->|yes| L["Alive: /livez is 200"]
  L --> R{"Index and model client ready?"}
  R -->|no| W["/readyz is 503: no traffic yet"]
  W --> R
  R -->|yes| T["Smoke test on the new release"]
  T -->|fails| B["Keep the old release"]
  T -->|passes| U["Send users"]
```

**A failure worth knowing (illustrative).** A team's liveness check asks the model a short question, "to be thorough". One evening the provider is slow. The checks time out, the platform decides that every copy of the service is dead and restarts them all, again and again. A slow provider has become a total outage, and the checks themselves were a noticeable share of the bill. **Liveness looks only at your own process.** Watch the provider with traces and alerts instead.

**A container is a box, not a strategy.** The lab has a `Dockerfile` that packs the service with a fixed Python version and runs it as a user without administrator rights. It makes "works on my machine" travel. It does not choose settings, roll back or watch anything. To learn Docker itself, follow the links below.

**Stopping matters as much as starting.** Every release stops the old copy. On a stop signal, a service should refuse new requests, finish the ones in progress and then exit. Model calls are long, so allow more time than for an ordinary web service. In the lab, `serve.py` does this.

**Put the parts together, do not fetch them live.** If production reads "the latest prompt" from a shared page, somebody can change the product without a release, without an evaluation and without a trace. Pin a version, and let changing it go through the gate (E02-05).

**Before you ship, ask:** Can we say which prompt, model and index answered a question last Tuesday? What happens if the provider is down when the service starts? Who can change behaviour without a release?

## Common mistakes

- A key in the code, in the container image or in an error message.
- Calling the model from a health check.
- One "version" that covers the code only.
- Finding a missing setting at the first user request.
- Declaring success because the process started.

<details>
<summary>Optional deep dive</summary>

A key passed as an environment variable is better than one in the code, but it can still leak through a crash report or a debug page. Platforms offer secret stores that hand the value to the process at start and allow you to replace it on a schedule. Whatever you use, practise replacing a key before you need to do it in a hurry.

</details>

## Summary and key takeaways

- Check configuration at start; never print values of secrets.
- Five parts decide behaviour: code, prompt, model, index, config. One id covers them.
- Alive is not the same as ready, and neither one calls the model.
- A smoke test comes before users.

## Try it

- Lab: [lab/README.md](lab/README.md) (starter scores 0/8; your goal is 8/8)
- Exercises: [exercises.md](exercises.md) · Answers: [solutions.md](solutions.md)

<!-- practise: made by tools/build_study.py -->
**Lab in the browser, nothing to install:** [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/e09-deploy-operate-maintain/01-from-code-to-a-running-service/lab.ipynb)

**Say it aloud:** [interview questions for E09](../../study/interview/e09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

## Further reading

Checked on 2026-12-26 (links opened and returned a page; contents not re-read in full).

- [The Twelve-Factor App: Config](https://12factor.net/config)
- [Kubernetes: Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- [Docker: Building best practices](https://docs.docker.com/build/building/best-practices/)

See also: [AI Odyssey: Docker basics](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/04-docker-basics) ([being written; read this until then](../../WHILE_YOU_WAIT.md#docker)) · [AI Odyssey: deploying an LLM application](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/06-deploying-llm-application) ([being written; read this until then](../../WHILE_YOU_WAIT.md#deploying-an-application))

---
Previous: [E08-04 The iteration loop](../../e08-architecture-and-feedback/04-the-iteration-loop/README.md) · Module: [E09 Deploy, operate, maintain](../README.md) · Next: [E09-02 Safe rollouts: shadow, canary, rollback](../02-safe-rollouts/README.md)
