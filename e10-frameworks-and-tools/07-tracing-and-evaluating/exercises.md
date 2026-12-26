# E10-07 exercises: Tracing and evaluating with standard tools

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Print the tokens of each span and their sum for one question. Evidence: the numbers, and which call reads the most.

### Exercise 2

**Easy.** Replace the exporter by `ConsoleSpanExporter` and run once. Evidence: one span as JSON. Which fields would you show on a dashboard?

### Exercise 3

**Medium.** Count `len(handler.parents)` and `len(handler.spans)` after one run. Evidence: both numbers, and what happens to the tree if you do not remember the parents of inner steps.

### Exercise 4

**Medium.** Add a check `"no_repeats": true` to `problems`: the same tool with the same arguments twice is a problem. Evidence: a passing and a failing case.

### Exercise 5

**Hard.** A case passes in 8 of 10 runs. Design a gate for results that vary: how many runs, which limit, and how often will it stop a good version by accident? Evidence: a calculation (E02-04).

## Challenge

Connect the lab's agent to a tracing tool that you host yourself (for example Phoenix or Langfuse) by exchanging the exporter. Find out which personal data it received, and write the setting that prevents it.

## Self-check quiz

1. What is the difference between a span and a trace?
2. Why does the handler remember runs that get no span?
3. The answer is right. Why check the path?
4. What is risky about `record_exception`?
5. The pass rate rises from 80% to 85%. When does the gate still stop the release?

Answers are in [solutions.md](solutions.md). Try first.
