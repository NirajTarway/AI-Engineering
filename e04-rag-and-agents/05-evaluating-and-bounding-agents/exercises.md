# E04-05 exercises: Evaluating and bounding agents

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Build three trajectories by hand and run `summarize`. Evidence: the dict.

### Exercise 2

**Easy.** Make a run that succeeds but is over budget. Evidence: both functions' results.

### Exercise 3

**Medium.** Add `distinct_tools(traj)` and flag runs that used a tool outside an expected set. Evidence: code and a test.

### Exercise 4

**Medium.** Turn `summarize` output into a release gate with limits. Evidence: the gate and one failing example.

### Exercise 5

**Hard.** Detect a two-step cycle (`a, b, a, b`) as a loop. Evidence: code and tests.

## Challenge

Write the evaluation plan for an agent in your product: 20 tasks, the outcome check for each, the limits on steps and loops, and the numbers a release must meet.

## Self-check quiz

1. What is a trajectory?
2. Define a loop here.
3. Why track steps as well as success?
4. Why not let the agent judge its own success?
5. What feeds a release gate?

Answers are in [solutions.md](solutions.md). Try first.
