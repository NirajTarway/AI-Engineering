"""A small cost model. Prices are always arguments (this course quotes none)."""


def request_cost(in_tok, out_tok, price_in, price_out):
    return (in_tok * price_in + out_tok * price_out) / 1e6


def monthly_cost(requests, in_tok, out_tok, price_in, price_out, hit_rate=0.0):
    return requests * (1 - hit_rate) * request_cost(in_tok, out_tok, price_in, price_out)


def cost_per_success(cost_per_request, success_rate):
    if success_rate <= 0:
        return None
    return cost_per_request / success_rate


def route_cost(share_small, small_cost, large_cost):
    return share_small * small_cost + (1 - share_small) * large_cost


def savings(before, after):
    return (before - after) / before if before else 0.0


def breakeven_hit_rate(cache_cost, request_cost):
    if request_cost == 0:
        return None
    rate = cache_cost / request_cost
    return rate if rate <= 1 else None
