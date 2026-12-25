# Docsy evaluation plan

## Golden set
Eight cases written from real support questions: six answerable, two not. New cases come from reviewed feedback (redacted). Duplicates are removed and the held-out set is never used for tuning.

## Metrics and gate
pass_rate at least 0.85 and abstain_rate at least 0.9; any miss is a no-go unless the product owner waives it in writing in the change record. The brief's p95 latency limit (3000 ms) cannot be measured with the fake model: it joins the gate in the first run with a real one, and until then it counts as not measured.

## Slices
Score the answerable and unanswerable cases separately (answerable_rate and abstain_rate), because an average would hide a product that never abstains.

## Release decision
Current version: pass_rate 1.0 and abstain_rate 1.0 on the fake model, so the gate says go for a trial with the real model, not for launch. This proves the engineering, not model quality: the same suite must be re-run with the real model before launch.
