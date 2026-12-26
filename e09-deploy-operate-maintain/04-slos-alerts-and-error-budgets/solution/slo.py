"""SLO arithmetic and alert rules for an AI product."""


def is_good(request, max_ms=3000):
    return (request["status"] == "ok" and request["ms"] <= max_ms
            and bool(request["abstained"] or request["citations_ok"]))


def sli(requests, max_ms=3000):
    if not requests:
        return None
    return sum(is_good(r, max_ms) for r in requests) / len(requests)


def _allowed(slo):
    if not 0 < slo < 1:
        raise ValueError("an SLO lies between 0 and 1; 1 would leave no budget at all")
    return 1 - slo


def budget_left(slo, bad, total):
    allowed = _allowed(slo) * total
    return round(1 - bad / allowed, 6) if total else 1.0


def burn_rate(slo, bad, total):
    allowed = _allowed(slo)
    return round(bad / total / allowed, 6) if total else 0.0


def alert(burn):
    b = lambda window: burn.get(window, 0)
    if (b("1h") >= 14.4 and b("5m") >= 14.4) or (b("6h") >= 6 and b("30m") >= 6):
        return "page"
    if b("3d") >= 1 and b("6h") >= 1:
        return "ticket"
    return None


def days_left(left, burn, period=30):
    if left <= 0:
        return 0.0
    return round(left * period / burn, 6) if burn > 0 else None


def release_policy(left):
    if left <= 0:
        return "freeze"
    return "careful" if left < 0.25 else "normal"


def abstention_alarm(requests, usual, factor=3.0, min_n=50):
    n = len(requests)
    return n >= min_n and sum(bool(r["abstained"]) for r in requests) >= factor * usual * n
