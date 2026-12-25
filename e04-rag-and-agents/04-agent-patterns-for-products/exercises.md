# E04-04 exercises: Agent patterns for products

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Add a tool `upper` and run a task that uses it. Evidence: the trace.

### Exercise 2

**Easy.** Lower `max_steps` to 1 and show the status. Evidence: the result.

### Exercise 3

**Medium.** Add a per-run tool-call budget (for example 3 calls to `calc`). Evidence: code and a test.

### Exercise 4

**Medium.** Log the full trace as JSON lines. Evidence: three lines.

### Exercise 5

**Hard.** Add a human-approval hook: tools marked `needs_approval` pause and ask a callback before running. Evidence: code and a test where approval is refused.

## Challenge

Choose a real task for an agent in your product. List the minimum tools it needs, the ones it must never have, the step limit, and which actions need a human to approve.

## Self-check quiz

1. Why an allowlist?
2. Why a step limit?
3. Why return errors as observations?
4. What is a trace for?
5. Why bound memory?

Answers are in [solutions.md](solutions.md). Try first.
