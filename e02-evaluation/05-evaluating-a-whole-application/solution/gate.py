"""Slice scores and a regression gate."""


def overall(results):
    return sum(r["ok"] for r in results) / len(results) if results else 0.0


def slice_scores(results):
    groups = {}
    for r in results:
        groups.setdefault(r["slice"], []).append(r["ok"])
    return {s: sum(v) / len(v) for s, v in groups.items()}


def thin_slices(results, minimum):
    counts = {}
    for r in results:
        counts[r["slice"]] = counts.get(r["slice"], 0) + 1
    return sorted(s for s, n in counts.items() if n < minimum)


def regression_gate(baseline, candidate, max_drop=0.02, max_slice_drop=0.05):
    reasons = []
    drop = round(overall(baseline) - overall(candidate), 6)
    if drop > max_drop:
        reasons.append(f"overall dropped {drop}")
    base, cand = slice_scores(baseline), slice_scores(candidate)
    for s in sorted(base):
        if s not in cand:
            reasons.append(f"slice {s} missing")
            continue
        d = round(base[s] - cand[s], 6)
        if d > max_slice_drop:
            reasons.append(f"slice {s} dropped {d}")
    return (not reasons, reasons)
