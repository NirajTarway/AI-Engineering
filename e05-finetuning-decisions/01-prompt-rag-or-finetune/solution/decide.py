"""Prompt, RAG or finetune: ordered rules (a teaching heuristic)."""
MIN_EXAMPLES = 500
NEXT = {
    "prompt": "Improve instructions and examples; re-run the golden set.",
    "rag": "Build retrieval, then evaluate it (E04-02).",
    "finetune": "Prepare and validate training data (E05-03), then compare with the baseline (E05-04).",
}


def recommend(s):
    if s["baseline"] is not None and s["baseline"] >= s["target"]:
        return "prompt", "baseline already meets the target"
    if s["knowledge_changes"]:
        return "rag", "knowledge changes or is private: retrieve it, do not train it in"
    if s["examples"] < MIN_EXAMPLES:
        return "prompt", f"only {s['examples']} examples: too few to finetune"
    if s["needs_format_or_style"] or s["cost_pressure"]:
        return "finetune", "behaviour, format or cost need changing and data is enough"
    return "prompt", "no reason prompting cannot meet the need"


def finetune_prerequisites(s):
    missing = []
    if s["baseline"] is None:
        missing.append("baseline measured")
    if s["examples"] < MIN_EXAMPLES:
        missing.append("enough examples")
    if not (s["needs_format_or_style"] or s["cost_pressure"]):
        missing.append("a reason prompting cannot meet")
    return missing


def next_step(choice):
    return NEXT[choice]
