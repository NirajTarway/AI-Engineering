"""Slice scores and a regression gate."""


def overall(results):
    raise NotImplementedError("pass rate of all results")


def slice_scores(results):
    raise NotImplementedError("dict: slice -> pass rate")


def thin_slices(results, minimum):
    raise NotImplementedError("sorted slices with fewer than minimum results")


def regression_gate(baseline, candidate, max_drop=0.02, max_slice_drop=0.05):
    raise NotImplementedError("(ok, reasons) comparing candidate with baseline")
