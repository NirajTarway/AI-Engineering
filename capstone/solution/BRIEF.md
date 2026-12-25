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
