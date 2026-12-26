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
