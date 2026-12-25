"""Parameter and memory arithmetic for finetuning (teaching estimates)."""


def full_params(d_in, d_out):
    raise NotImplementedError("d_in * d_out")


def lora_params(d_in, d_out, r):
    raise NotImplementedError("r * (d_in + d_out)")


def trainable_fraction(d_in, d_out, r):
    raise NotImplementedError("lora / full")


def model_lora_params(shapes, r):
    raise NotImplementedError("sum over (d_in, d_out) shapes")


def weights_gb(params, bytes_per_param):
    raise NotImplementedError("params * bytes / 1e9")


def training_gb(params, trainable, bytes_per_param=2, state_bytes=12):
    raise NotImplementedError("weights + trainable * state_bytes / 1e9")


def max_rank_for_budget(d_in, d_out, budget_params):
    raise NotImplementedError("largest r with lora_params <= budget; 0 if none")
