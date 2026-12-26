# E09-01 exercises: From code to a running service

Each exercise says what **evidence** to produce. Work in your own copy of the lab.

### Exercise 1

**Easy.** Start `serve.py` without a key and with one. Evidence: both outputs, and a sentence about why neither shows the key.

### Exercise 2

**Easy.** Write the release manifest of something you built in this course. Evidence: the five parts and the id.

### Exercise 3

**Medium.** Add `release` to every successful answer, so that a user's screenshot tells you what was running. Evidence: code and one response.

### Exercise 4

**Medium.** Add a readiness check that fails when the index is older than 30 days. Evidence: code and both reports. Then say whether an old index should really stop traffic.

### Exercise 5

**Hard.** Build and run the container, stop it with `docker stop` while a slow request is running, and show what happens to that request. Evidence: the commands and what you saw. (Without Docker: explain what `daemon_threads = False` and the signal handler do.)

## Challenge

Write the deployment checklist for a product of yours: settings and who holds each secret, the five versions, the readiness checks, three smoke-test questions, and who says "go".

## Self-check quiz

1. Which five things make up a release of an AI product?
2. What is the difference between alive and ready?
3. Why must a liveness check not call the model?
4. What may an error about a missing key contain?
5. When do you run a smoke test?

Answers are in [solutions.md](solutions.md). Try first.
