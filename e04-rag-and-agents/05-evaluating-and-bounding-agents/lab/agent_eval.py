"""Evaluate agent runs."""


def success(traj, expected):
    raise NotImplementedError("done and expected found in the answer")


def tool_error_rate(traj):
    raise NotImplementedError("share of steps whose observation starts with 'error'")


def has_loop(traj, repeat=3):
    raise NotImplementedError("same (tool, arg) repeat times in a row")


def over_budget(traj, max_steps):
    raise NotImplementedError("more steps than allowed")


def summarize(trajs, expected):
    raise NotImplementedError("success_rate, mean_steps, loop_rate, mean_tool_error_rate")
