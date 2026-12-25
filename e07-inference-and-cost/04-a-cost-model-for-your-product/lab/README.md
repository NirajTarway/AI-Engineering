# Lab: A cost model for your product

**Goal:** Build the cost model and its decision helpers.

## Setup

```bash
cd lab
python check.py        # the scorecard; it starts red on purpose
```

Nothing to install (`requirements.txt` is empty on purpose). `fakellm.py` is the stand-in model; **do not edit it**. 

## Steps

1. **Run** `python check.py` (Score: 0/8).
2. **You** open `cost.py`. All prices are arguments; the checks use made-up numbers.
3. **You** implement `request_cost(in_tok, out_tok, price_in, price_out)` (prices per million tokens).
4. **You** implement `monthly_cost(requests, in_tok, out_tok, price_in, price_out, hit_rate=0.0)`.
5. **You** implement `cost_per_success(cost_per_request, success_rate)`: `None` if the success rate is 0 or less.
6. **You** implement `route_cost(share_small, small_cost, large_cost)` and `savings(before, after)` (fraction; `0.0` if `before` is 0).
7. **You** implement `breakeven_hit_rate(cache_cost, request_cost)`: `cache_cost / request_cost`, or `None` if that is above 1 or the request cost is 0.
8. **Run** `python check.py` until 8/8.

## Starter state

`python check.py` on the untouched starter prints **Score: 0/8**. You are done when it prints **Score: 8/8** and exits with status 0.

## Try it live (optional)

Replace `FakeModel` with a real model client of your choice (a hosted API or a local model) and run your own function on a few real inputs. Compare what you see with the fake. This step is optional, is not checked, and needs a key or a local model you set up yourself. Never paste a real key into a lab file.
