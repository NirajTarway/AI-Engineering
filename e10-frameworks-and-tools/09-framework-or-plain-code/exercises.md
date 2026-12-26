# E10-09 exercises: Framework or plain code?

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Which lines of each version name a framework? Evidence: the list. How many would change if you left it?

### Exercise 2

**Easy.** Count the packages behind `pydantic` and `openai`. Evidence: two numbers, and one package you had never heard of.

### Exercise 3

**Medium.** Add a sixth case in which the right answer needs *two* tool calls. Evidence: the result of all three versions with the scripted model, and what you had to change.

### Exercise 4

**Medium.** Make the model fail once with a `TimeoutError` and then work. Add one retry to each version. Evidence: where it goes in each, and how many lines it takes.

### Exercise 5

**Hard.** Write a fourth version with a framework from the table that you have not used. Evidence: the same five cases, the same table, and one thing its documentation did not tell you.

## Challenge

Find a decision about a framework in your company or in an open project. Write the DECISION.md that should have existed: evidence, what was given up, and what should have triggered a change.

## Self-check quiz

1. What does the comparison with a real model show?
2. Which need points to a runtime such as LangGraph?
3. Why are the tools in a file of their own?
4. `choose` returns `None`. What now?
5. Name a cost of a framework that does not appear on the first day.

Answers are in [solutions.md](solutions.md). Try first.
