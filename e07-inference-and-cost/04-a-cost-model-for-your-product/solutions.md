# E07-04 solutions: A cost model for your product

## Reference solution for the lab

Run it by copying the `solution/` files over a fresh copy of `lab/`, then `python check.py` (it scores 8/8). Compare with your own: yours may differ and still pass.

**`cost.py`** (also in [solution/cost.py](solution/cost.py))

```python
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
```

## Exercise notes

- **Exercise 1.** Use prices from your provider's current page, noted with the date.
- **Exercise 2.** Doubling the prompt doubles the input cost only, not the output cost.
- **Exercise 3.** Retried requests cost the request twice: extra = 5% of the monthly cost.
- **Exercise 4.** Cost per success rises steeply as the success rate falls.
- **Exercise 5.** Compute `monthly_cost` with the cache then apply the routed average; compare the two fractional savings.

**Challenge.** Good models state every assumption and date it, and show a range, not a single number.

## Quiz answers

1. They change; you supply current ones.
2. Cost per request divided by the success rate.
3. It weights cheap and expensive models by traffic share.
4. When hit rate times request cost covers the cache's own cost.
5. They multiply cost.
