"""The iteration loop: triage, gate, changelog, drift."""


def triage(failures):
    raise NotImplementedError("tag -> {'count', 'impact'} (impact is the total)")


def prioritise(failures):
    raise NotImplementedError("tags by total impact, highest first; ties by name")


def release_gate(metrics, thresholds, waivers=()):
    raise NotImplementedError("(ok, reasons) with recorded waivers")


def changelog_entry(version, changes, metrics):
    raise NotImplementedError("'## v', bullet per change, sorted metrics line")


def drift_alert(history, window=3, drop=0.05):
    raise NotImplementedError("last window mean fell by more than drop")
