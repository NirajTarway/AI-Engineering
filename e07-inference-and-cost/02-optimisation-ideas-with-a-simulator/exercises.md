# E07-02 exercises: Optimisation ideas, with a simulator

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Compute weights memory for a 13-billion-parameter model at 16, 8 and 4 bits. Evidence: three numbers.

### Exercise 2

**Easy.** Compute KV cache at 2k, 8k and 32k tokens for the lab's example. Evidence: three numbers.

### Exercise 3

**Medium.** Find the batch size where total KV cache for 4k contexts exceeds 24 GB. Evidence: the arithmetic.

### Exercise 4

**Medium.** Plot or tabulate throughput and latency for batch 1 to 32 and mark the SLO line. Evidence: the table.

### Exercise 5

**Hard.** Explain why speculative decoding gives no gain when `a = 0` and what it costs when the draft is slow. Evidence: a paragraph.

## Challenge

Pick a model size and a latency SLO. Use the simulator to propose a quantisation level, batch size and context limit, then list the three measurements you would take on real hardware to confirm or reject each assumption.

## Self-check quiz

1. What does quantisation change?
2. What makes the KV cache grow?
3. What does batching trade?
4. What is the idealised speculative gain?
5. Why are these formulas not benchmarks?

Answers are in [solutions.md](solutions.md). Try first.
