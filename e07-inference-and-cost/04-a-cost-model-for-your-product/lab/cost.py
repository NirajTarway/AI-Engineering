"""A small cost model. Prices are always arguments (this course quotes none)."""


def request_cost(in_tok, out_tok, price_in, price_out):
    raise NotImplementedError("(in * price_in + out * price_out) / 1e6")


def monthly_cost(requests, in_tok, out_tok, price_in, price_out, hit_rate=0.0):
    raise NotImplementedError("requests * (1 - hit_rate) * request_cost")


def cost_per_success(cost_per_request, success_rate):
    raise NotImplementedError("cost / success rate; None if no success")


def route_cost(share_small, small_cost, large_cost):
    raise NotImplementedError("weighted average cost")


def savings(before, after):
    raise NotImplementedError("(before - after) / before")


def breakeven_hit_rate(cache_cost, request_cost):
    raise NotImplementedError("cache_cost / request_cost; None if above 1 or request_cost is 0")
