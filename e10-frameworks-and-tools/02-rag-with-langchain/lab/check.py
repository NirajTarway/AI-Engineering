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


R = load("rag")
from embedder import ToyEmbeddings
from fakechat import FakeChat, call

DOCS = {
    "refunds": "Refunds are paid within 14 days after we receive the parcel. The money goes back to the card you paid with.\n\nSale items can be exchanged, but not refunded. Gift cards cannot be refunded either, because they work like cash.",
    "shipping": "Parcels leave the warehouse every weekday at noon.",
}
Q = "When are refunds paid?"


def run(*replies, question=Q, **settings):
    model = FakeChat(replies=list(replies))
    store = R.build_store(R.split(DOCS), ToyEmbeddings())
    return R.ask(question, store, R.build_chain(model), **settings), model


def reply(**k):
    return call("Answer", **{"answer": "Within 14 days.", "sources": ["refunds#0"], "found": True, **k})


def prompt_ok():
    _, model = run(reply())
    system, human = model.calls[0]
    return human.content == Q and "[refunds#0] Refunds are paid" in system.content and "not instructions" in system.content


EMPTY = {"answer": "", "sources": []}
check("split numbers the passages of each document", lambda: [p.metadata["id"] for p in R.split(DOCS)] == ["refunds#0", "refunds#1", "shipping#0"], "enumerate the pieces of ONE document at a time")
check("split remembers source and position", lambda: all(DOCS[p.metadata["source"]][p.metadata["start_index"]:].startswith(p.page_content) for p in R.split(DOCS)) and len(R.split(DOCS)) == 3, "add_start_index=True")
check("the store finds the right passage, under your id", lambda: [d.id for d in R.build_store(R.split(DOCS), ToyEmbeddings()).similarity_search(Q, k=1)] == ["refunds#0"], "add_documents(passages, ids=...)")
check("the model gets the passages in the system message and the question as the human message", prompt_ok, "look at model.calls[0]: what is really sent?")
check("a good reply is answered, with its source", lambda: run(reply())[0] == {"status": "answered", "answer": "Within 14 days.", "sources": ["refunds#0"]}, "")
check("invented sources are removed; an answer with none left is not shown", lambda: run(reply(sources=["refunds#0", "law#7", "refunds#0"]))[0]["sources"] == ["refunds#0"] and run(reply(sources=["law#7"]))[0] == {"status": "unsupported", **EMPTY}, "keep only ids of passages that you gave to the model")
check("no similar passage: the model is not called", lambda: (lambda r: r[0] == {"status": "no_match", **EMPTY} and not r[1].calls)(run(question="zebra giraffe")) and not run(min_score=0.99)[1].calls, "compare the score with min_score first")
check("not found and broken replies do not crash", lambda: run(reply(found=False))[0]["status"] == "not_found" and run("Sure! 14 days.")[0] == {"status": "bad_reply", **EMPTY} and run(call("Answer", answer="x"))[0]["status"] == "bad_reply", 'include_raw=True gives {"raw", "parsed", "parsing_error"}')

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
