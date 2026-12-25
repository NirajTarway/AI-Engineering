# Product brief

## Use case
A support agent asks a question about refund rules and gets the policy paragraph with its source in under 3 seconds.

## Success metrics
- correct: share of 100 test questions answered correctly, at least 0.85
- cites_source: share of answers that name a policy section, at least 0.95
- p95_latency_ms: 95th percentile response time, at most 3000

## Failure budget
Answers go to staff, not customers, so up to about 1 wrong answer in 7 (the 0.85 threshold) is tolerable at launch. A wrong refund amount must never be shown without a source.

## Human fallback
If no policy section is found, the tool says so and the agent asks a teammate.

## Build, buy or skip
Build around a hosted model: the policy changes monthly, and no ready product cites our own documents.
