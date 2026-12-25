"""A first audit of a labelled text dataset."""
import statistics


def _norm(text):
    return " ".join(text.lower().split())


def empty_rows(rows):
    raise NotImplementedError("indices of empty or whitespace-only texts")


def duplicates(rows):
    raise NotImplementedError("number of extra copies by normalised text")


def label_balance(rows):
    raise NotImplementedError("label -> share")


def length_outliers(rows, z=2.0):
    raise NotImplementedError("indices more than z std devs from the mean length")


def audit(rows):
    raise NotImplementedError("dict: n, empty, duplicates, balance, outliers, issues")
