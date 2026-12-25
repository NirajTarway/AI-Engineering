"""Run cases several times; report pass rate, consistent pass and flaky cases."""


def run_cases(model, cases, temperature=0.0, n=1):
    raise NotImplementedError("call the model n times per case; record answers and passes")


def pass_rate(results):
    raise NotImplementedError("passing runs / all runs")


def consistent_pass(results):
    raise NotImplementedError("fraction of cases that pass on every run")


def flaky_cases(results):
    raise NotImplementedError("sorted prompts with mixed passes")
