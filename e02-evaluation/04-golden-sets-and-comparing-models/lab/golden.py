"""Golden sets and paired model comparison."""
import hashlib
import math


def dedupe_cases(cases):
    raise NotImplementedError("drop duplicate prompts (case and spacing ignored), keep the first")


def stratified_sample(cases, per_tag, seed=0):
    raise NotImplementedError("at most per_tag cases per tag, chosen by md5 of seed|prompt")


def paired_results(model_a, model_b, cases):
    raise NotImplementedError("(a_ok, b_ok) for every case")


def sign_test_p(wins_a, wins_b):
    raise NotImplementedError("two-sided exact binomial p-value, p=0.5")


def compare_models(model_a, model_b, cases, alpha=0.05):
    raise NotImplementedError("dict: a_only, b_only, p, verdict")
