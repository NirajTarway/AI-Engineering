"""Prompt, RAG or finetune: ordered rules (a teaching heuristic)."""
MIN_EXAMPLES = 500
NEXT = {
    "prompt": "Improve instructions and examples; re-run the golden set.",
    "rag": "Build retrieval, then evaluate it (E04-02).",
    "finetune": "Prepare and validate training data (E05-03), then compare with the baseline (E05-04).",
}


def recommend(s):
    raise NotImplementedError("ordered rules -> (choice, reason)")


def finetune_prerequisites(s):
    raise NotImplementedError("list of missing prerequisites")


def next_step(choice):
    raise NotImplementedError("text from NEXT; KeyError if unknown")
