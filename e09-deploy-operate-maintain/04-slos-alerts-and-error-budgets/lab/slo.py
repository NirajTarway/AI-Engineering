"""SLO arithmetic and alert rules for an AI product."""


def is_good(request, max_ms=3000):
    raise NotImplementedError("status, speed and the cheap quality check")


def sli(requests, max_ms=3000):
    raise NotImplementedError("share of good requests; None without requests")


def _allowed(slo):
    if not 0 < slo < 1:
        raise ValueError("an SLO lies between 0 and 1; 1 would leave no budget at all")
    return 1 - slo


def budget_left(slo, bad, total):
    raise NotImplementedError("1 - bad / allowed bad requests; may be negative")


def burn_rate(slo, bad, total):
    raise NotImplementedError("bad share / allowed share")


def alert(burn):
    raise NotImplementedError("'page', 'ticket' or None; always a long AND a short window")


def days_left(left, burn, period=30):
    raise NotImplementedError("left * period / burn; 0.0 if empty, None if nothing burns")


def release_policy(left):
    raise NotImplementedError("'freeze', 'careful' or 'normal'")


def abstention_alarm(requests, usual, factor=3.0, min_n=50):
    raise NotImplementedError("enough requests, and the share that abstained is factor times the usual one")
