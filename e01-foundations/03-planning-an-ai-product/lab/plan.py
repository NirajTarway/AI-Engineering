"""Turn measured results into a go/no-go decision."""


def failing_metrics(results, thresholds):
    raise NotImplementedError("names of metrics that miss their threshold, sorted")


def go_no_go(results, thresholds):
    raise NotImplementedError("'go' only if no metric fails")


def explain(results, thresholds):
    raise NotImplementedError("one line per failing metric")
