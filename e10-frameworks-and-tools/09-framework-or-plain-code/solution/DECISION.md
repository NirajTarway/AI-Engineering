# Which version do we use?

## Decision

We use the plain version for the order-status helper: one model, two tools, one question and one answer, no waiting.

## Evidence

All three versions pass 5 of 5 cases with 10 model calls and stop a stubborn model after 4 calls. The plain version needs the fewest packages and starts fastest; our own loop is 21 lines.

## What we give up

Middleware for approval and limits, ready-made streaming, and state that survives a restart. We would have to write and test those parts ourselves.

## We will change this when

A customer request must wait for a person, or a run must continue after a restart. Then we take the LangGraph version and run the same five cases first.
