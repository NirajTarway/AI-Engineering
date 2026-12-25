"""Annotator agreement."""
from collections import Counter


def agreement_rate(a, b):
    raise NotImplementedError("share of equal positions")


def cohen_kappa(a, b):
    raise NotImplementedError("(po - pe) / (1 - pe)")


def disagreements(a, b):
    raise NotImplementedError("indices where labels differ")


def majority_label(labels):
    raise NotImplementedError("most common label; None on a tie")


def resolve(annotations):
    raise NotImplementedError("(final labels, indices needing review)")


def kappa_band(k):
    raise NotImplementedError("poor, slight, fair, moderate, substantial, almost perfect")
