# Lab: Annotation and agreement

**Goal:** Compute agreement, kappa, disagreements and resolved labels.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `annot.py`.
3. **You** implement `agreement_rate(a, b)`: the share of equal positions (`0.0` if empty).
4. **You** implement `cohen_kappa(a, b)` as defined in the lesson, including the case where chance agreement is 1.
5. **You** implement `disagreements(a, b)`: the indices where the labels differ.
6. **You** implement `majority_label(labels)`: the most common label, or `None` on a tie for first place.
7. **You** implement `resolve(annotations)`: `annotations` is a list of label lists, one per annotator; return `(final, review)` where `final` has the majority label per item (`None` for a tie) and `review` the indices of ties.
8. **You** implement `kappa_band(k)`: the band name from the lesson (`poor`, `slight`, `fair`, `moderate`, `substantial`, `almost perfect`); a value exactly on a boundary belongs to the higher band, except that exactly 0 is `slight`.
9. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
