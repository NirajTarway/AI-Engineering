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


import itertools

S = load("store")
import embedder as E

ROOT = tempfile.mkdtemp(prefix="e10_01_")
number = itertools.count()
DOCS = {
    "cancel": {"text": "To call off an order, open it and press Stop.", "topic": "orders"},
    "refund": {"text": "We pay your money back within 14 days.", "topic": "money"},
    "ship": {"text": "Parcels leave our warehouse every weekday.", "topic": "orders"},
    "cats": {"text": "Cats sleep up to sixteen hours a day.", "topic": "other"},
}


def filled():
    col = S.open_collection(os.path.join(ROOT, str(next(number))), E.NAME)
    S.sync(col, DOCS, E.embed)
    return col


def reopened():
    path = os.path.join(ROOT, str(next(number)))
    S.sync(S.open_collection(path, E.NAME), DOCS, E.embed)
    again = S.open_collection(path, E.NAME)
    return again.count() == 4 and "other-model" in raises(ValueError, lambda: S.open_collection(path, "other-model"))


def only_changes():
    col = filled()
    before = len(E.embedded)
    if S.sync(col, DOCS, E.embed) != {"added": [], "updated": [], "deleted": []} or len(E.embedded) != before:
        return False
    new = {k: dict(v) for k, v in DOCS.items() if k != "cats"}
    new["refund"]["text"] = "We pay your money back within 30 days."
    new["hours"] = {"text": "The shop is open from 9 to 17.", "topic": "other"}
    done = S.sync(col, new, E.embed)
    return done == {"added": ["hours"], "updated": ["refund"], "deleted": ["cats"]} and len(E.embedded) == before + 2


def topic_change():
    col = filled()
    before = len(E.embedded)
    done = S.sync(col, {**DOCS, "cats": {**DOCS["cats"], "topic": "animals"}}, E.embed)
    if done["updated"] != ["cats"] or len(E.embedded) != before:
        return False
    return [i for i, _, _ in S.search(col, E.embed, "sleeping pets", 1, topic="animals")] == ["cats"]


def by_meaning():
    hits = S.search(filled(), E.embed, "How do I cancel my purchase?", 2)
    return hits[0][0] == "cancel" and 0.4 < hits[0][1] < 0.7 and hits[0][2] == DOCS["cancel"]["text"] and hits[0][1] > hits[1][1]


check("the collection is kept on disk, and another model is refused", reopened, "PersistentClient; compare the stored model name and raise ValueError")
check("sync adds documents with their topic and hash", lambda: filled().get(ids=["ship"])["metadatas"][0] == {"topic": "orders", "hash": S.content_hash(DOCS["ship"]["text"])}, "metadata: topic and hash")
check("a second sync embeds only what is new or changed", only_changes, "compare the stored hash with the new one before you embed")
check("a new topic for the same text needs no new embedding", topic_change, "col.update(ids=..., metadatas=...)")
check("search finds a text that shares no important word with the question", by_meaning, "similarity = 1 - distance, with cosine distance")
check("search can stay inside one topic", lambda: {i for i, _, _ in S.search(filled(), E.embed, "refund", 4, topic="orders")} == {"cancel", "ship"}, 'where={"topic": topic}')
check("an empty collection gives an empty list", lambda: S.search(S.open_collection(os.path.join(ROOT, str(next(number))), E.NAME), E.embed, "refund") == [], "no special case is needed if you build the list from the result")
check("best_threshold makes the fewest mistakes, and prefers the higher limit", lambda: S.best_threshold([(0.9, True), (0.7, True), (0.6, False), (0.5, True), (0.2, False)]) == 0.7 and S.best_threshold([(0.4, False), (0.8, True)]) == 0.8, "limits 0.7 and 0.5 both make 1 mistake")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
