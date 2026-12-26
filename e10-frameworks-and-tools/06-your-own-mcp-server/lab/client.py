"""The client side: which tools of a server may an agent use?"""
import hashlib
import json


def fingerprint(tool):
    """A short hash of what the model is told about a LangChain tool: name, description and
    arguments (tool.name, tool.description, tool.args), as sorted JSON."""
    raise NotImplementedError


def approve(tools, names):
    """What a person writes down after reading the tools: {name: fingerprint} for the names they
    allow. Raise ValueError if the server does not offer one of the names."""
    raise NotImplementedError


def allowed_tools(tools, approved):
    """Return (usable, changed): the tools that are approved and still the same, and the sorted
    names of approved tools whose description or arguments changed. Leave out everything else."""
    raise NotImplementedError
