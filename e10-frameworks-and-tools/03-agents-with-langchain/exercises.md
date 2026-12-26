# E10-03 exercises: Agents with LangChain

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Print `refund.args` and `refund.description`. Evidence: what the model sees, and one thing it does not see.

### Exercise 2

**Easy.** Run a stubborn model (it always asks for A100) with `max_tool_calls` 1, 2 and 3. Evidence: the number of model calls.

### Exercise 3

**Medium.** Remove the checkpointer and try a refund. Evidence: what happens before and after the decision.

### Exercise 4

**Medium.** Allow the decision `edit` and let the person change 90 to 50. Evidence: what is paid, and the message the model reads.

### Exercise 5

**Hard.** Use the same `thread_id` for customer c1 ("My address is 5 Main Street") and then for c2 ("What is my address?"). Evidence: the messages of the second model call, and a fix.

## Challenge

Add a tool that changes a delivery address. Decide and defend: which arguments, which checks, approval or not, which limit, and which text for each error. Then write the three messages with which you would attack it.

## Self-check quiz

1. What does the model know about `runtime`?
2. Why is a tool limit alone not enough?
3. Why the same text for a missing and for a foreign order?
4. What does the checkpointer have to do with approval?
5. Name an error that should *not* become a message for the model.

Answers are in [solutions.md](solutions.md). Try first.
