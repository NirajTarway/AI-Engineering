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


T = load("team")
import time
from fakechat import FakeChat, call
from langgraph.store.memory import InMemoryStore


def route(*names):
    return call("Route", specialists=list(names))


def team(*replies, **specialists):
    model, store = FakeChat(replies=list(replies)), InMemoryStore()
    T.remember(store, "u1", "size", "M")
    T.remember(store, "u12", "size", "XL")
    known = {n: (lambda q, facts, n=n: f"{n} says yes") for n in T.SPECIALISTS}
    return T.build_team(model, {**known, **specialists}, store), model


def ask(app):
    return app.invoke({"question": "Can I swap my shirt?", "user": "u1"})


def broken(question, facts):
    raise TimeoutError("secret address")


def memory():
    s = InMemoryStore()
    T.remember(s, "u1", "size", "M")
    T.remember(s, "u1", "size", "L")
    T.remember(s, "u1", "language", "German")
    T.remember(s, "u12", "size", "XL")
    return T.recall(s, "u1") == {"size": "L", "language": "German"} and T.recall(s, "nobody") == {} and T.forget(s, "u1") == 2 and T.recall(s, "u1") == {} and T.recall(s, "u12") == {"size": "XL"}


def secrets():
    s = InMemoryStore()
    bad = ["4111 1111 1111 1111", "my card is 4111-1111-1111-1111", "sk-FAKE-for-lab-only"]
    return all(raises(ValueError, lambda v=v: T.remember(s, "u", "x", v)) for v in bad) and T.recall(s, "u") == {} and T.remember(s, "u", "phone", "030 1234567") is None


def routes():
    pick = lambda r: T.route(FakeChat(replies=[r]), "q")
    return pick(route("policy", "orders", "policy")) == ["orders", "policy"] and pick(route()) == ["policy"] and pick("I think orders") == ["policy"] and pick(route("chef")) == ["policy"]


def parallel():
    slow = lambda q, facts: time.sleep(0.5) or "ok"
    app, model = team(route("orders", "products", "policy"), "done", orders=slow, products=slow, policy=slow)
    start = time.time()
    return ask(app)["answer"] == "done" and time.time() - start < 1.2 and len(model.calls) == 2


def order():
    app, model = team(route("orders", "policy"), "done", orders=lambda q, f: time.sleep(0.3) or "slow one")
    ask(app)
    text = model.calls[-1][-1].content
    return text.index("orders: slow one") < text.index("policy: policy says yes")


def one_fails():
    app, model = team(route("orders", "policy"), "done", orders=broken)
    state = ask(app)
    text = model.calls[-1][-1].content
    return {"by": "orders", "error": "TimeoutError"} in state["findings"] and "Not available" in text and "orders" in text.split("Not available")[1] and "secret address" not in str(state)


def all_fail():
    app, model = team(route("orders"), "never", orders=broken)
    return ask(app)["answer"] == "A person will reply." and len(model.calls) == 1


def right_user():
    seen = []
    app, _ = team(route("products"), "done", products=lambda q, facts: seen.append(facts) or "ok")
    ask(app)
    return seen == [{"size": "M"}]


check("memory belongs to one user and can be deleted", memory, 'namespace ("users", user); search, then delete every key')
check("secrets are not remembered", secrets, "12 or more digits, with spaces or dashes between them, or sk-")
check("the router has a fixed order and a safe default", routes, "no repeats, order of SPECIALISTS, ['policy'] when nothing fits")
check("chosen specialists work at the same time", parallel, "return one Send per specialist")
check("the merge does not depend on who finishes first", order, "sort the findings by SPECIALISTS")
check("one failure does not lose the other findings", one_fails, "catch it in work; name the class, never the text of the error")
check("only failures: no model call, a person replies", all_fail, "check the good findings before you call the model")
check("a specialist gets the facts of the right user", right_user, "pass the user in Send and recall inside work")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
