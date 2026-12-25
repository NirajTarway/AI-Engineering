"""Judge a finetuned model against its baseline."""
import math


def pass_rate(results):
    return sum(results) / len(results) if results else 0.0


def improvement(base, tuned):
    return tuned - base


def forgetting(base_general, tuned_general):
    return base_general - tuned_general


def overfit_gap(train_rate, val_rate):
    return train_rate - val_rate


def verdict(base_task, tuned_task, base_general, tuned_general, min_gain=0.05, max_forgetting=0.02):
    gain = round(improvement(base_task, tuned_task), 6)
    lost = round(forgetting(base_general, tuned_general), 6)
    if gain < min_gain:
        return "reject"
    return "adopt" if lost <= max_forgetting else "investigate"


def breakeven_requests(training_cost, saving_per_request):
    if saving_per_request <= 0:
        return None
    return math.ceil(training_cost / saving_per_request)
