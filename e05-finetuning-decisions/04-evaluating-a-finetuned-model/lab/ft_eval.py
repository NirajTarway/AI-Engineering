"""Judge a finetuned model against its baseline."""
import math


def pass_rate(results):
    raise NotImplementedError("share of True; 0.0 if empty")


def improvement(base, tuned):
    raise NotImplementedError("tuned - base")


def forgetting(base_general, tuned_general):
    raise NotImplementedError("base - tuned on general tasks")


def overfit_gap(train_rate, val_rate):
    raise NotImplementedError("train - validation")


def verdict(base_task, tuned_task, base_general, tuned_general, min_gain=0.05, max_forgetting=0.02):
    raise NotImplementedError("adopt, investigate or reject")


def breakeven_requests(training_cost, saving_per_request):
    raise NotImplementedError("ceil(cost / saving); None if no saving")
