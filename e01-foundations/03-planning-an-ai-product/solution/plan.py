"""Turn measured results into a go/no-go decision."""


def failing_metrics(results, thresholds):
    bad = []
    for name, (direction, limit) in thresholds.items():
        if name not in results:
            bad.append(name)
        elif direction == "min" and results[name] < limit:
            bad.append(name)
        elif direction == "max" and results[name] > limit:
            bad.append(name)
    return sorted(bad)


def go_no_go(results, thresholds):
    return "no-go" if failing_metrics(results, thresholds) else "go"


def explain(results, thresholds):
    lines = []
    for name in failing_metrics(results, thresholds):
        direction, limit = thresholds[name]
        if name not in results:
            lines.append(f"{name}: not measured")
        else:
            sign = "<" if direction == "min" else ">"
            lines.append(f"{name}: {results[name]} {sign} {limit} ({direction})")
    return lines or ["all thresholds met"]
