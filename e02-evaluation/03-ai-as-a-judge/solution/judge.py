"""Use a model as a judge, and check the judge."""
import re


def parse_score(text):
    m = re.search(r"\b([1-5])\b", text)
    if not m:
        raise ValueError(f"no score from 1 to 5 in {text!r}")
    return int(m.group(1))


def judge_score(model, question, answer, rubric):
    prompt = f"Rubric: {rubric}\nQuestion: {question}\nAnswer: {answer}\nGive a score from 1 to 5."
    return parse_score(model.complete(prompt).text)


def pairwise(model, question, a, b):
    prompt = f"Question: {question}\nAnswer A: {a}\nAnswer B: {b}\nWhich answer is better? Reply A or B."
    reply = model.complete(prompt).text
    m = re.fullmatch(r"\W*(?:answer\s+)?([AB])\W*", reply, re.I)  # "B", "B." or "Answer B", nothing longer
    if not m:
        raise ValueError(f"unclear verdict {reply!r}")
    return m.group(1).upper()


def pairwise_debiased(model, question, a, b):
    first = pairwise(model, question, a, b)
    second = pairwise(model, question, b, a)
    if first == "A" and second == "B":
        return "a"
    if first == "B" and second == "A":
        return "b"
    return "tie"


def position_bias(model, question, pairs):
    if not pairs:
        return 0.0
    same = sum(pairwise(model, question, a, b) == pairwise(model, question, b, a) for a, b in pairs)
    return same / len(pairs)


def agreement(judge_scores, human_scores, tol=0):
    if not human_scores:
        return 0.0
    return sum(abs(j - h) <= tol for j, h in zip(judge_scores, human_scores)) / len(human_scores)
