# E10-05 exercises: Memory and several agents

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Let every specialist ask the model once. Count the model calls for 1, 2 and 3 chosen specialists. Evidence: three numbers and a formula.

### Exercise 2

**Easy.** Replace the type of `findings` by a plain `list[dict]`, without the reducer, and choose two specialists. Evidence: the error message.

### Exercise 3

**Medium.** Add `known_facts(store, user)`: a text a person can read, with everything stored about them. Evidence: the text before and after `forget`.

### Exercise 4

**Medium.** Search the store with the namespace `("users",)`. Evidence: the result, and a test that would catch this mistake in a program.

### Exercise 5

**Hard.** Give each specialist a time limit of 0.5 seconds, without changing `build_team`. Evidence: a run in which one specialist needs 2 seconds, with the total time.

## Challenge

Take ten real questions of your product. Answer them once with a single agent that has all tools, and once with a team. Compare quality, model calls and seconds, and write down which one you would run, and at which number you would change your mind.

## Self-check quiz

1. Where does "the customer wrote two messages ago ..." belong: state or store?
2. Why does `findings` need a reducer?
3. Four steps in a row, each right in 95% of cases. How often is the whole right?
4. Why does the merge sort the findings?
5. What is wrong with a default that nobody counts?

Answers are in [solutions.md](solutions.md). Try first.
