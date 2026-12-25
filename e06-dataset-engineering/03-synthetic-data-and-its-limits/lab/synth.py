"""Template-based synthetic data, with diversity and contamination checks."""
import itertools
import re


def _norm(text):
    return " ".join(re.sub(r"[^\w\s]", "", text.lower()).split())


def fill_template(template, values):
    raise NotImplementedError("replace {name} from values; KeyError if missing")


def generate(templates, slots, limit=None):
    raise NotImplementedError("every slot combination per template; sorted, unique")


def distinct_ratio(texts):
    raise NotImplementedError("unique normalised texts / total")


def contaminated(synthetic, real_eval):
    raise NotImplementedError("synthetic texts equal to a real evaluation text")


def check_synthetic(synthetic, real_eval, min_distinct=0.9):
    raise NotImplementedError("dict: ok, reasons")
