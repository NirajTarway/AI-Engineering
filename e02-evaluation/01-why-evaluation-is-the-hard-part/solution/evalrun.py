"""Run cases several times; report pass rate, consistent pass and flaky cases."""


def run_cases(model, cases, temperature=0.0, n=1):
    results = []
    for case in cases:
        answers = [model.complete(case["prompt"], temperature=temperature).text for _ in range(n)]
        passes = [case["expect"].lower() in a.lower() for a in answers]
        results.append({"prompt": case["prompt"], "answers": answers, "passes": passes})
    return results


def pass_rate(results):
    runs = [p for r in results for p in r["passes"]]
    return sum(runs) / len(runs) if runs else 0.0


def consistent_pass(results):
    if not results:
        return 0.0
    return sum(all(r["passes"]) for r in results) / len(results)


def flaky_cases(results):
    return sorted(r["prompt"] for r in results if any(r["passes"]) and not all(r["passes"]))
