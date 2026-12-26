"""Scorecard for this lab. Run: python check.py   (first: pip install -r requirements.txt)"""
import importlib, os, sys, tempfile, warnings
sys.path.insert(0, ".")
sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
os.environ["LANGSMITH_TRACING"] = "false"  # nothing leaves this computer
os.environ["ANONYMIZED_TELEMETRY"] = "False"
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    try:
        ok = bool(fn())
        why = ""
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok = False
        why = f" [{type(e).__name__}: {str(e)[:80]}]"
    RESULTS.append(ok)
    print(("  \u2714 " if ok else "  \u2718 ") + name + ("" if ok else f"\n      hint: {hint}{why}"))


def raises(kind, fn):
    try:
        fn()
    except kind as e:
        return str(e) or True
    return False


def load(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        sys.exit(f"Missing package: {e.name}. Run: pip install -r requirements.txt")


A = load("agent")
from fakechat import FakeChat, call
from shop import Shop


def setup(*replies, customer="c1", **settings):
    model = FakeChat(replies=replies[0] if callable(replies[0]) else list(replies))
    return A.build_agent(model, **settings), A.Context(customer, Shop()), model


def tool_text(model, n=-1):
    return model.calls[n][-1].content


def looks_up():
    agent, ctx, model = setup(call("order_status", order_id="A100"), "It is on its way.")
    done = A.ask(agent, ctx, "t", "Where is A100?")
    return done == {"status": "done", "answer": "It is on its way."} and tool_text(model) == "A100: shipped, total 40" and len(model.calls) == 2


def stranger():
    texts = []
    for order in ("B300", "Z999"):
        agent, ctx, model = setup(call("order_status", order_id=order), "I cannot find it.")
        A.ask(agent, ctx, "t", "Where is it?")
        texts.append(tool_text(model).replace(order, "X"))
    return texts[0] == texts[1] and texts[0].startswith("error: no order")


def bug_is_loud():
    agent, ctx, _ = setup(call("order_status", order_id="A100"), "fine")
    ctx.shop.find = lambda order_id: 1 / 0
    return raises(ZeroDivisionError, lambda: A.ask(agent, ctx, "t", "Where is A100?"))


def refund_waits():
    agent, ctx, _ = setup(call("refund", order_id="A200", amount=90), "Your money is on its way.")
    first = A.ask(agent, ctx, "t", "I want my money back for A200")
    if first != {"status": "waiting", "asks": [("refund", {"order_id": "A200", "amount": 90})]} or ctx.shop.refunds:
        return False
    return A.decide(agent, ctx, "t", True) == {"status": "done", "answer": "Your money is on its way."} and ctx.shop.refunds == [("A200", 90)]


def refund_rejected():
    agent, ctx, model = setup(call("refund", order_id="A200", amount=90), "Sorry, that is too late.")
    A.ask(agent, ctx, "t", "refund A200")
    done = A.decide(agent, ctx, "t", False, "older than 30 days")
    return done["status"] == "done" and ctx.shop.refunds == [] and "older than 30 days" in tool_text(model)


def foreign_refund():
    agent, ctx, model = setup(call("refund", order_id="B300", amount=70), "Not possible.")
    A.ask(agent, ctx, "t", "refund B300")
    A.decide(agent, ctx, "t", True)
    return ctx.shop.refunds == [] and tool_text(model).startswith("error: no order B300")


def limits():
    agent, ctx, model = setup(lambda m: call("order_status", f"c{len(m)}", order_id="A100"), max_tool_calls=2)
    looked = []
    find = ctx.shop.find
    ctx.shop.find = lambda order_id: looked.append(order_id) or find(order_id)
    return A.ask(agent, ctx, "t", "loop")["status"] == "done" and len(looked) == 2 and len(model.calls) == 4


def hidden():
    schema = {**A.order_status.args, **A.refund.args}
    agent, _, model = setup("hi")
    A.ask(agent, A.Context("c1", Shop()), "t", "hello")
    return set(schema) == {"order_id", "amount"} and sorted(model.tools) == ["order_status", "refund"]


check("the agent looks an order up and answers", looks_up, "2 model calls: ask for the tool, then answer")
check("a foreign order and a missing order give the same message", stranger, "own_order raises the same ValueError; on_tool_error returns its text")
check("a real bug is not hidden from you", bug_is_loud, "on_tool_error returns None for everything but ValueError")
check("a refund waits, and is paid once after approval", refund_waits, "HumanInTheLoopMiddleware and a checkpointer; report reads state['__interrupt__']")
check("a rejected refund is not paid, and the model reads the reason", refund_rejected, 'decision {"type": "reject", "message": reason}')
check("even an approved refund checks the owner", foreign_refund, "call own_order inside refund, too")
check("a stubborn model is stopped", limits, "2 tool calls allowed: 2 look-ups and 4 model calls, then the end")
check("the model never sees the customer id", hidden, "runtime is filled in by LangChain and is not an argument for the model")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
