"""Error analysis: from reviewed traces to a judge you can trust. True always means FAILURE."""
from collections import Counter


def taxonomy(reviews):
    counts = Counter(r["failure"] for r in reviews if r["failure"] is not None)
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def saturated(reviews, window=20):
    if len(reviews) <= window:
        return False
    before = {r["failure"] for r in reviews[:-window]} | {None}
    return all(r["failure"] in before for r in reviews[-window:])


def confusion(judge, human):
    pairs = list(zip(judge, human))
    return {"tp": sum(j and h for j, h in pairs), "fn": sum(h and not j for j, h in pairs),
            "tn": sum(not j and not h for j, h in pairs), "fp": sum(j and not h for j, h in pairs)}


def tpr_tnr(judge, human):
    c = confusion(judge, human)
    failures, passes = c["tp"] + c["fn"], c["tn"] + c["fp"]
    return (c["tp"] / failures if failures else None, c["tn"] / passes if passes else None)


def corrected_rate(observed, tpr, tnr):
    if tpr + tnr <= 1:
        return None  # no better than guessing: nothing to correct with
    return min(1.0, max(0.0, (observed + tnr - 1) / (tpr + tnr - 1)))


def trust_judge(judge, human, min_tpr=0.8, min_tnr=0.8, min_failures=20):
    tpr, tnr = tpr_tnr(judge, human)
    reasons = []
    if sum(human) < min_failures:
        reasons.append("too few labelled failures")
    if tpr is None or tpr < min_tpr:
        reasons.append("misses failures")
    if tnr is None or tnr < min_tnr:
        reasons.append("false alarms")
    return not reasons, reasons
