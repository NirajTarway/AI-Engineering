"""Error analysis: from reviewed traces to a judge you can trust. True always means FAILURE."""


def taxonomy(reviews):
    raise NotImplementedError("[(failure, count)] most frequent first, ties by name")


def saturated(reviews, window=20):
    raise NotImplementedError("no new failure type in the last `window` reviews")


def confusion(judge, human):
    raise NotImplementedError("dict with tp, fn, tn, fp; True means failure")


def tpr_tnr(judge, human):
    raise NotImplementedError("(tp / (tp + fn), tn / (tn + fp)); None if undefined")


def corrected_rate(observed, tpr, tnr):
    raise NotImplementedError("(observed + tnr - 1) / (tpr + tnr - 1), limited to 0..1")


def trust_judge(judge, human, min_tpr=0.8, min_tnr=0.8, min_failures=20):
    raise NotImplementedError("(ok, reasons)")
