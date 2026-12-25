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
