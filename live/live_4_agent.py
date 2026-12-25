"""Live lab 4 (E04-04, E04-05): can a real model drive the bounded agent? Up to 54 calls."""
import ast
import operator

import livellm

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
PRICES = {"pen": 2, "notebook": 5, "lamp": 30}


def calc(expression):
    """Arithmetic only. Never use eval() on text that a model wrote."""
    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](value(node.left), value(node.right))
        raise ValueError("only numbers and + - * / are allowed, for example 6*7")
    try:
        return value(ast.parse(expression.strip(), mode="eval").body)
    except SyntaxError:
        raise ValueError("not an expression, for example 6*7") from None


def price(item):
    if item.strip().lower() not in PRICES:
        raise ValueError(f"no such item; choose one of {sorted(PRICES)}")
    return PRICES[item.strip().lower()]


TOOLS = {"calc": calc, "price": price}
RULES = """You solve a task step by step with tools. Reply with exactly ONE line, in one of these two forms:
ACTION: tool | argument
FINAL: answer
Tools: calc (arithmetic such as 6*7) and price (the price of one item: pen, notebook or lamp).
Earlier tool results appear after the task. When you know the answer, use FINAL.
Task: """
TASKS = [("What is 17*23?", "391"), ("What do 3 lamps cost in total?", "90"), ("What do 2 pens and 4 notebooks cost in total?", "24")]


def run(model, runs=3):
    a = livellm.load("e04-rag-and-agents/04", "agent")
    v = livellm.load("e04-rag-and-agents/05", "agent_eval")
    for task, expected in TASKS:
        trajectories = [a.run_agent(model, TOOLS, RULES + task, max_steps=6) for _ in range(runs)]
        s = v.summarize(trajectories, expected)
        print(f"{task}\n  success {s['success_rate']:.2f}, steps {s['mean_steps']:.1f}, loops {s['loop_rate']:.2f}, tool errors {s['mean_tool_error_rate']:.2f}")
        for step in trajectories[0]["trace"]:
            print(f"    {step['tool']} | {' '.join(str(step['arg']).split())[:50]} -> {step['observation'][:60]}")
        print(f"    {trajectories[0]['status']}: {trajectories[0]['answer']}")
    print("\nAt temperature 0 the three runs may be identical, so this says little about variety (E02-01).")


if __name__ == "__main__":
    raise SystemExit(livellm.main(run))
