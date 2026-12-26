"""The client side: which tools of a server may an agent use?"""
import hashlib
import json


def fingerprint(tool):
    """A short hash of what the model is told about a LangChain tool: name, description and
    arguments (tool.name, tool.description, tool.args), as sorted JSON."""
    told = json.dumps([tool.name, tool.description, tool.args], sort_keys=True)
    return hashlib.sha256(told.encode("utf-8")).hexdigest()[:16]


def approve(tools, names):
    """What a person writes down after reading the tools: {name: fingerprint} for the names they
    allow. Raise ValueError if the server does not offer one of the names."""
    offered = {t.name: fingerprint(t) for t in tools}
    missing = sorted(set(names) - offered.keys())
    if missing:
        raise ValueError(f"the server does not offer: {', '.join(missing)}")
    return {n: offered[n] for n in names}


def allowed_tools(tools, approved):
    """Return (usable, changed): the tools that are approved and still the same, and the sorted
    names of approved tools whose description or arguments changed. Leave out everything else."""
    usable = [t for t in tools if approved.get(t.name) == fingerprint(t)]
    changed = sorted(t.name for t in tools if t.name in approved and approved[t.name] != fingerprint(t))
    return usable, changed
