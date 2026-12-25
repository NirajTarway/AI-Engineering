# E02-06 exercises: Error analysis and validating a judge

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute TPR and TNR by hand for a judge that flags *everything* on the walkthrough's 100 traces, then check with your code. Evidence: the two numbers and one sentence on why this judge is useless.

### Exercise 2

**Easy.** Write a one-sentence pass-or-fail question for each of the three failure types in the walkthrough. Evidence: three questions that a stranger could answer from a trace.

### Exercise 3

**Medium.** Open-code 15 real traces: use a chatbot you have access to, or the outputs of your capstone. Note only the first thing that went wrong in each. Evidence: the notes, the grouped taxonomy, and whether you reached saturation.

### Exercise 4

**Medium.** Show how fragile TPR is: with 20 labelled failures, what range of TPR do you get if the judge catches two more or two fewer? Evidence: the numbers, and the sample size you would ask for instead.

### Exercise 5

**Hard.** Add a function that resamples the labelled traces 1,000 times (fixed seed) and returns a 95% interval for the corrected rate. Evidence: code, the interval for the walkthrough, and one sentence for a manager.

## Challenge

Plan error analysis for a product you use. Where do the traces come from, how do you make the sample varied, who reads them, when do you stop, and which failure would earn an automated check first?

## Self-check quiz

1. What is the difference between open and axial coding?
2. When can you stop reading traces?
3. Why is 80% agreement not enough?
4. In this lesson, what does TPR measure?
5. When does the correction formula have no meaning?

Answers are in [solutions.md](solutions.md). Try first.
