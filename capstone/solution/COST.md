# Docsy cost model

## Assumptions
Made-up example numbers, dated 2026-12-25 and to be replaced with the provider's current prices: 800 input tokens and 120 output tokens per request, price 3 per million input tokens and 15 per million output tokens, traffic 50,000 requests a month at launch.

Measured on the golden set with the fake model: 30 to 39 input tokens and 12 to 20 output tokens per answered question, and no tokens at all for the 2 of 8 that abstain. The estimate assumes far more because real notes are longer and real models say more; measure again with both.

## Monthly estimate
Per request: (800 x 3 + 120 x 15) / 1e6 = 0.0042. At 50,000 requests a month: 210. At 10,000: 42. At 200,000: 840. A 30% cache hit rate would lower the 50,000 case to 147.

## First optimisation
An exact cache. If it costs 0.0005 per request to run, it pays for itself at a hit rate of 0.0005 / 0.0042 = 12%; we assume 30% from repeated questions (check it in the logs), so it is worth trying first.
