# Capstone solutions: Capstone: a document Q&A product, from brief to release gate

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 16/16). Compare with your own: yours may differ and still pass.

**`docsy.py`** (also in [solution/docsy.py](solution/docsy.py))

```python
"""Docsy: answer questions from a few notes, cite the source, or abstain."""
import re

from fakellm import FakeModel

NOTES = {
    "policy": "Refunds are available within 30 days of delivery for unused items.",
    "shipping": "Standard shipping takes 3 to 5 working days. Express takes 1 to 2 working days.",
    "password": "To reset your password use the reset link on the sign in page.",
    "hours": "Support is open from 9am to 5pm on weekdays.",
    "warranty": "Electronics carry a two year warranty against defects.",
}
CASES = [
    {"q": "What is the refund window?", "expect": "30 days", "answerable": True},
    {"q": "How long does express shipping take?", "expect": "1 to 2", "answerable": True},
    {"q": "How do I reset my password?", "expect": "reset link", "answerable": True},
    {"q": "When is support open?", "expect": "9am", "answerable": True},
    {"q": "How long is the warranty on electronics?", "expect": "two year", "answerable": True},
    {"q": "Can I get a refund on a used item?", "expect": "unused", "answerable": True},
    {"q": "Do you sell gift cards?", "expect": "", "answerable": False},
    {"q": "What is the CEO's favourite colour?", "expect": "", "answerable": False},
]
STOP = {"the", "a", "an", "is", "are", "what", "how", "do", "does", "i", "my", "to", "of", "for", "on", "in", "can", "your", "you", "s"}


def tokens(text):
    """Lower-case words, with a trailing 's' removed from words longer than 3 letters."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words]


def demo_model():
    """A fake model that repeats the first source line it was given, with its id."""
    def reply(prompt):
        m = re.search(r"\[(\w+)\] (.*)", prompt)
        return f"{m.group(2)} [{m.group(1)}]" if m else "I don't know."
    return FakeModel(default=reply)


def score(question, note):
    q = {w for w in tokens(question) if w not in STOP}
    if not q:
        return 0.0
    return len(q & set(tokens(note))) / len(q)


def retrieve(question, notes, k=2):
    scored = [(nid, score(question, text)) for nid, text in notes.items()]
    scored.sort(key=lambda x: (-x[1], x[0]))
    return scored[:k]


def answer(question, notes, model, k=2, min_score=0.5):
    hits = [(nid, s) for nid, s in retrieve(question, notes, k) if s >= min_score]
    if not hits:
        return {"answer": "I don't know based on the notes.", "ids": [], "abstained": True}
    lines = [f"[{nid}] {notes[nid]}" for nid, _ in hits]
    prompt = "Answer only from these notes and cite the id.\n" + "\n".join(lines) + f"\nQuestion: {question}"
    return {"answer": model.complete(prompt).text, "ids": [nid for nid, _ in hits], "abstained": False}


def run_eval(model, notes, cases):
    passed, ans_ok, ans_n, abs_ok, abs_n, failures = 0, 0, 0, 0, 0, []
    for c in cases:
        r = answer(c["q"], notes, model)
        if c["answerable"]:
            ans_n += 1
            ok = (not r["abstained"]) and c["expect"].lower() in r["answer"].lower()
            ans_ok += ok
        else:
            abs_n += 1
            ok = r["abstained"]
            abs_ok += ok
        passed += ok
        if not ok:
            failures.append(c["q"])
    n = len(cases)
    return {"pass_rate": passed / n if n else 0.0, "answerable_rate": ans_ok / ans_n if ans_n else 0.0,
            "abstain_rate": abs_ok / abs_n if abs_n else 0.0, "failures": sorted(failures)}


def release_decision(metrics, thresholds):
    reasons = []
    for name in sorted(thresholds):
        direction, limit = thresholds[name]
        if name not in metrics:
            reasons.append(f"{name}: not measured")
        elif (direction == "min" and metrics[name] < limit) or (direction == "max" and metrics[name] > limit):
            reasons.append(f"{name}: {metrics[name]} misses {direction} {limit}")
    return ("no-go" if reasons else "go"), reasons


def monthly_cost(requests, in_tok, out_tok, price_in, price_out):
    return requests * (in_tok * price_in + out_tok * price_out) / 1e6
```

**`BRIEF.md`** (also in [solution/BRIEF.md](solution/BRIEF.md))

```markdown
# Docsy product brief

## Use case
A support agent asks Docsy a question about policies, shipping, accounts or opening hours and gets the answer from our notes with the note id, or a clear "I don't know".

## Success metrics
- pass_rate: share of the 8 golden cases handled correctly, at least 0.85
- abstain_rate: share of unanswerable questions refused, at least 0.9 (a made-up answer is worse than none)
- p95 latency: 95th percentile response time, at most 3000 ms

## Failure budget
Answers are shown to staff, not customers, so about 1 wrong answer in 7 (the 0.85 threshold) is tolerable at launch. Inventing an answer to an unanswerable question is not tolerable; that is why the abstain threshold is stricter.

## Fallback
When Docsy abstains, the tool says so and the agent asks a teammate. When the model fails twice, Docsy shows a polite error and the question is logged.

## Build, buy or skip
Build: the notes are ours and change often, and no ready product cites our own note ids.
```

**`ARCH.md`** (also in [solution/ARCH.md](solution/ARCH.md))

```markdown
# Docsy architecture note

Built in docsy.py: retrieval, the abstain check, the prompt with sources and the model call. The guards, the retry, the trace and the feedback steps below are the design around it (E08-01 to E08-03) and are not built yet.

## Request flow
Question, input guard (empty, too long, suspicious), retrieval (score and top 2 notes), abstain check, prompt with sourced lines, model call, output guard, answer with note ids, trace.

## Guards and fallback
Empty or oversized questions never reach the model. If no note scores at least 0.5 Docsy abstains without calling the model. If the model fails, one retry with backoff, then a polite error. Answers containing key-like strings are blocked.

## Observability
Each request records its spans (retrieve, model, guard), the prompt version, token counts and an error flag. Secrets and emails are redacted before logging; full question text is kept only for 30 days.

## Feedback loop
Thumbs-down and regenerate clicks are scored per answer. Answers at or below -1.0 become candidate cases, are redacted, reviewed by a person and added to the golden set; the held-out set is never tuned on.
```

**`COST.md`** (also in [solution/COST.md](solution/COST.md))

```markdown
# Docsy cost model

## Assumptions
Made-up example numbers, dated 2026-12-25 and to be replaced with the provider's current prices: 800 input tokens and 120 output tokens per request, price 3 per million input tokens and 15 per million output tokens, traffic 50,000 requests a month at launch.

Measured on the golden set with the fake model: 30 to 39 input tokens and 12 to 20 output tokens per answered question, and no tokens at all for the 2 of 8 that abstain. The estimate assumes far more because real notes are longer and real models say more; measure again with both.

## Monthly estimate
Per request: (800 x 3 + 120 x 15) / 1e6 = 0.0042. At 50,000 requests a month: 210. At 10,000: 42. At 200,000: 840. A 30% cache hit rate would lower the 50,000 case to 147.

## First optimisation
An exact cache. If it costs 0.0005 per request to run, it pays for itself at a hit rate of 0.0005 / 0.0042 = 12%; we assume 30% from repeated questions (check it in the logs), so it is worth trying first.
```

**`EVAL.md`** (also in [solution/EVAL.md](solution/EVAL.md))

```markdown
# Docsy evaluation plan

## Golden set
Eight cases written from real support questions: six answerable, two not. New cases come from reviewed feedback (redacted). Duplicates are removed and the held-out set is never used for tuning.

## Metrics and gate
pass_rate at least 0.85 and abstain_rate at least 0.9; any miss is a no-go unless the product owner waives it in writing in the change record. The brief's p95 latency limit (3000 ms) cannot be measured with the fake model: it joins the gate in the first run with a real one, and until then it counts as not measured.

## Slices
Score the answerable and unanswerable cases separately (answerable_rate and abstain_rate), because an average would hide a product that never abstains.

## Release decision
Current version: pass_rate 1.0 and abstain_rate 1.0 on the fake model, so the gate says go for a trial with the real model, not for launch. This proves the engineering, not model quality: the same suite must be re-run with the real model before launch.
```

**`OPS.md`** (also in [solution/OPS.md](solution/OPS.md))

```markdown
# Docsy operations plan

This is a plan for the first deployment. None of it has run in production.

## Release and health
A release is code (git commit), prompt version, model name, index date and config; the id is the first 8 characters of their fingerprint and is written on every trace. `/livez` only says that the process runs. `/readyz` needs complete settings and an index that opens. Neither calls the model. Smoke test before users: "What is the refund window?" must contain "30 days", and "Do you sell gift cards?" must be refused.

## Rollout and way back
Shadow for two days, then 5%, 25% and 100% of the staff, assigned by hashed user id. Each stage needs at least 200 requests. Roll back if the share of bad outcomes (error, no valid note id, thumbs-down) is more than 2 points above the old release. Rolling back means switching all five parts to the last good release; the target is under 5 minutes, and we practise it before the first rollout. With 200 requests this rule can miss smaller harms, so a person also reads 30 random answers per stage.

## Alerts
A good request answers within 3000 ms with a valid note id, or abstains honestly. The objective is 0.95 over 30 days (staff tool). An alert wakes nobody at night: Docsy is used in office hours, so a fast burn calls the support lead by phone between 9 and 5, and a slow burn opens a ticket. A separate alert fires if more than 3 times the usual share of questions is refused, because an empty index looks healthy otherwise.

## Maintenance
- Weekly: compare the index with the notes, including deletions. Owner: support lead. Evidence: the sync report.
- Monthly: read 30 answers and add missing topics to the golden set. Owner: product owner. Evidence: the new cases.
- Monthly: check the retirement date of the model. Owner: developer. Evidence: a dated line in this file.
- Twice a year: practise a rollback and restore the notes from the backup. Owner: developer. Evidence: how long it took.
```

## Exercise notes

- **Exercise 1.** Keep the new case wording close to the note's words, or it will not retrieve.
- **Exercise 2.** At 0.6 both refund questions are refused (each scores exactly 0.5) and `pass_rate` falls to 0.75. In the other direction, "Is the warranty transferable?" also scores 0.5, because one of its two content words is in the warranty note, so Docsy answers a question the notes do not cover. No single threshold fixes both: that is the limit of matching words.
- **Exercise 3.** Call the gateway's `handle` with a lambda adapter; blocked requests make no model call.
- **Exercise 4.** Redact before dumping: see E08-02.
- **Exercise 5.** Compare per-question outcomes for both retrievers and apply `sign_test_p`.

**Challenge.** A good revision usually adds a failure case (stale note, injected sentence, model outage) to EVAL.md and names the person who may waive a gate.

## Quiz answers

1. The gate's thresholds must be chosen before you see results.
2. It abstains without calling the model.
3. An average can hide a product that never abstains.
4. Whether your reasoning and assumptions are sound.
5. The fake model proves the engineering, not the model's quality.

## Review rubric (self-assessment or a reviewer)

The checker cannot judge sense. Score each row 0 (missing), 1 (present but weak) or 2 (a reviewer would sign off). Fewer than 14 of 18, or any 0 in the first three rows, means revise before calling it done.

| # | Criterion | A reviewer signs off when |
|---|---|---|
| 1 | Thresholds set before results | BRIEF.md thresholds are numbers you could defend without having seen the scores, and EVAL.md uses the same ones |
| 2 | Failure budget is honest | It says which failure is intolerable (inventing an answer) and why abstention is judged more strictly |
| 3 | Abstention is real | `answer` does not call the model when evidence is weak, and a test or run shows it |
| 4 | Retrieval is inspected | You looked at the scores for at least three questions and can say why the right note won |
| 5 | Cost assumptions are labelled | COST.md states each number as an assumption with a date, shows the arithmetic and uses prices you supplied |
| 6 | Architecture names mechanisms | ARCH.md says what is guarded, what falls back, what is redacted and what is never logged |
| 7 | Feedback is handled safely | Candidate cases are reviewed and redacted, and the held-out set is not tuned on |
| 8 | Honest limits | EVAL.md or the brief says the fake model proves engineering, not model quality, and what you would re-run with a real model |
| 9 | It can be operated | OPS.md says how to go back and how long that takes, who is called, and gives every routine task an owner and evidence |
