"""Parameter and memory arithmetic for finetuning (teaching estimates)."""


def full_params(d_in, d_out):
    return d_in * d_out


def lora_params(d_in, d_out, r):
    return r * (d_in + d_out)


def trainable_fraction(d_in, d_out, r):
    return lora_params(d_in, d_out, r) / full_params(d_in, d_out)


def model_lora_params(shapes, r):
    return sum(lora_params(i, o, r) for i, o in shapes)


def weights_gb(params, bytes_per_param):
    return params * bytes_per_param / 1e9


def training_gb(params, trainable, bytes_per_param=2, state_bytes=12):
    return weights_gb(params, bytes_per_param) + trainable * state_bytes / 1e9


def max_rank_for_budget(d_in, d_out, budget_params):
    return budget_params // (d_in + d_out)
