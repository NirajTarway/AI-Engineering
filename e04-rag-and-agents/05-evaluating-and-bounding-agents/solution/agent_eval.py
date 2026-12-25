"""Evaluate agent runs."""


def success(traj, expected):
    return traj["status"] == "done" and traj["answer"] is not None and expected.lower() in traj["answer"].lower()


def tool_error_rate(traj):
    steps = traj["trace"]
    if not steps:
        return 0.0
    return sum(s["observation"].startswith("error") for s in steps) / len(steps)


def has_loop(traj, repeat=3):
    run, prev = 0, None
    for s in traj["trace"]:
        key = (s["tool"], s["arg"])
        run = run + 1 if key == prev else 1
        prev = key
        if run >= repeat:
            return True
    return False


def over_budget(traj, max_steps):
    return len(traj["trace"]) > max_steps


def summarize(trajs, expected):
    n = len(trajs)
    if n == 0:
        return {"success_rate": 0.0, "mean_steps": 0.0, "loop_rate": 0.0, "mean_tool_error_rate": 0.0}
    return {
        "success_rate": sum(success(t, expected) for t in trajs) / n,
        "mean_steps": sum(len(t["trace"]) for t in trajs) / n,
        "loop_rate": sum(has_loop(t) for t in trajs) / n,
        "mean_tool_error_rate": sum(tool_error_rate(t) for t in trajs) / n,
    }
