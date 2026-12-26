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


G = load("graph")
import contextlib
from fakechat import FakeChat
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from outbox import Outbox

FOLDER = tempfile.mkdtemp(prefix="e10_04_")
GOOD, BAD = "Hello, we are looking into it.", "It arrives tomorrow."


def fresh(name, *replies):
    box, model = Outbox(os.path.join(FOLDER, name + ".json")), FakeChat(replies=list(replies))
    return G.build(model, box, InMemorySaver()), box, model


def waits():
    app, box, _ = fresh("waits", GOOD)
    state = G.start(app, "t", "Where is it?")
    return state["path"] == ["draft", "check"] and G.waiting(app, "t") == {"question": "Where is it?", "draft": GOOD} and box.mails() == []


def revises():
    app, _, model = fresh("revises", BAD, GOOD)
    state = G.start(app, "t", "Where is it?")
    second = model.calls[1][-1].content
    return state["path"] == ["draft", "check"] * 2 and "promises a date" in second and "no greeting" in second and BAD in second


def gives_up():
    app, box, model = fresh("gives_up", BAD, BAD, BAD, GOOD)
    state = G.start(app, "t", "Where is it?")
    return state["result"] == "needs a person" and len(model.calls) == 3 and box.mails() == [] and G.waiting(app, "t") is None


def sends():
    app, box, _ = fresh("sends", GOOD)
    G.start(app, "t", "Where is it?")
    state = G.answer(app, "t", True, edited="Hello, it is on its way.")
    return state["result"] == "sent" and state["path"][-2:] == ["approve", "send"] and box.mails() == [{"key": "t", "text": "Hello, it is on its way."}]


def rejects():
    app, box, _ = fresh("rejects", GOOD)
    G.start(app, "t", "Where is it?")
    return G.answer(app, "t", False)["result"] == "rejected" and box.mails() == []


def restarts():
    path, box = os.path.join(FOLDER, "state.db"), Outbox(os.path.join(FOLDER, "restarts.json"))
    with SqliteSaver.from_conn_string(path) as saver:
        G.start(G.build(FakeChat(replies=[GOOD]), box, saver), "t", "Where is it?")
    with SqliteSaver.from_conn_string(path) as saver:  # a new process, a model that must not be asked again
        app = G.build(FakeChat(replies=[]), box, saver)
        return G.answer(app, "t", True)["result"] == "sent" and len(box.mails()) == 1


def second_click():
    app, box, _ = fresh("second", GOOD, GOOD)
    G.start(app, "a", "one")
    G.start(app, "b", "two")
    G.answer(app, "a", True)
    return raises(ValueError, lambda: G.answer(app, "a", True)) and len(box.mails()) == 1 and G.waiting(app, "b") is not None


check("find_problems knows the three rules", lambda: G.find_problems("hello " + "x " * 60) == ["too long"] and G.find_problems(BAD) == ["promises a date", "no greeting"] and G.find_problems(GOOD) == [], "lower case; more than 60 words")
check("a good draft waits for a person; nothing is sent", waits, "interrupt() in approve")
check("a bad draft goes back with its problems named", revises, "after_check returns 'draft'; the prompt names draft and problems")
check("after three bad drafts a person takes over", gives_up, "count the drafts; MAX_DRAFTS")
check("approval sends the text the person edited", sends, "Command(goto='send', update=...)")
check("rejection sends nothing", rejects, "Command(goto=END, ...)")
check("a waiting thread survives a restart, without a new model call", restarts, "keep everything in the state, nothing in variables of your program")
check("a second click does nothing, and threads do not mix", second_click, "answer() raises ValueError if the thread is not waiting")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
