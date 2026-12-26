# E10-04 exercises: Workflows with LangGraph

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Print `app.get_graph().draw_mermaid()` and paste it into a Markdown file. Evidence: the picture. Does it match the one in this lesson?

### Exercise 2

**Easy.** Count the checkpoints of a thread before and after the approval, for one draft and for two. Evidence: four numbers.

### Exercise 3

**Medium.** Add a line `LOG.append("reminder sent")` above `interrupt()`. Run one approval. Evidence: the log, and where the line belongs.

### Exercise 4

**Medium.** Make the outbox store the mail and then raise a `ConnectionError`, the first time only. Continue with `app.invoke(None, config)`. Evidence: how often `send` ran, how many mails exist, how often the model was asked.

### Exercise 5

**Hard.** Write the same workflow as a plain function with a `while` loop. Evidence: the code, and a list of what the graph gives you that the function does not.

## Challenge

Add a time limit: a reply that waits longer than two working days goes to another person. Nothing may be sent twice, and the test may not wait for two days. (Hint: pass the date in, as in E09.)

## Self-check quiz

1. What does a node return?
2. When do you need a reducer?
3. What runs again after `Command(resume=...)`?
4. Why does `send` have a key although it stands after the pause?
5. When is a plain function the better choice?

Answers are in [solutions.md](solutions.md). Try first.
