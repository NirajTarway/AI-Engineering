# E04-07 exercises: Tools that are hard to misuse

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Rewrite `send(to, data)` as one or two narrow tools for a support agent. Evidence: the schemas and one sentence on which mistake each prevents.

### Exercise 2

**Easy.** Write the approval message a person should see for the walkthrough's refund. Evidence: one line that a non-programmer understands.

### Exercise 3

**Medium.** Add a `max` rule for numbers (refunds up to 20000 cents), with the problem `too large: x`. Evidence: code and two test calls.

### Exercise 4

**Medium.** Connect your `ToolBox` to `run_agent` from E04-04, so that tool errors become observations. Script a fake model that corrects itself after one error. Evidence: the printed trace.

### Exercise 5

**Hard.** The same key arrives with *different* arguments. Decide what should happen, and build it. Evidence: code and your reasoning.

## Challenge

Choose an MCP server or plugin that you might connect to an assistant. Without installing it, list from its documentation what it can read, what it can change, whose permissions it uses and what text it puts in front of the model. Would you connect it, and with which limits?

## Self-check quiz

1. Why validate arguments if the API guarantees valid JSON?
2. What is an idempotency key for?
3. Why check the arguments before asking for approval?
4. Which tools need approval?
5. What does MCP not give you?

Answers are in [solutions.md](solutions.md). Try first.
