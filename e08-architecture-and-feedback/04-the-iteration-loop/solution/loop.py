"""The iteration loop: triage, gate, changelog, drift."""


def triage(failures):
    out = {}
    for f in failures:
        row = out.setdefault(f["tag"], {"count": 0, "impact": 0})
        row["count"] += 1
        row["impact"] += f["impact"]
    return out


def prioritise(failures):
    t = triage(failures)
    return sorted(t, key=lambda tag: (-t[tag]["impact"], tag))


def release_gate(metrics, thresholds, waivers=()):
    reasons, ok = [], True
    for name in sorted(thresholds):
        direction, limit = thresholds[name]
        if name not in metrics:
            failed, text = True, f"{name}: not measured"
        else:
            v = metrics[name]
            failed = v < limit if direction == "min" else v > limit
            text = f"{name}: failed"
        if failed:
            if name in waivers:
                reasons.append(f"waived: {name}")
            else:
                reasons.append(text)
                ok = False
    return ok, reasons


def changelog_entry(version, changes, metrics):
    lines = [f"## {version}"] + [f"- {c}" for c in changes]
    lines.append("metrics: " + ", ".join(f"{k}={metrics[k]}" for k in sorted(metrics)))
    return "\n".join(lines)


def drift_alert(history, window=3, drop=0.05):
    if len(history) < 2 * window:
        return False
    recent = sum(history[-window:]) / window
    before = sum(history[-2 * window:-window]) / window
    return round(before - recent, 6) > drop
