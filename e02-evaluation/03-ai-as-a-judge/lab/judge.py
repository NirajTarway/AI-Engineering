"""Use a model as a judge, and check the judge."""
import re


def parse_score(text):
    raise NotImplementedError("first integer 1-5 in text, else ValueError")


def judge_score(model, question, answer, rubric):
    raise NotImplementedError("prompt with rubric, question, answer -> parse_score")


def pairwise(model, question, a, b):
    raise NotImplementedError("prompt has 'Answer A: ...' and 'Answer B: ...'; return 'A' or 'B'")


def pairwise_debiased(model, question, a, b):
    raise NotImplementedError("ask both orders; 'a', 'b' or 'tie'")


def position_bias(model, question, pairs):
    raise NotImplementedError("fraction of pairs where the same slot won in both orders")


def agreement(judge_scores, human_scores, tol=0):
    raise NotImplementedError("fraction of items within tol")
