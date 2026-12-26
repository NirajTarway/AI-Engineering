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


K = load("compare")
import pathlib
import plain, with_langchain, with_langgraph
from fakechat import FakeChat, call
from tools_and_cases import CASES, scripted

VERSIONS = {"plain": plain, "langchain": with_langchain, "langgraph": with_langgraph}


def all_versions():
    got = {n: K.run_cases(v.make(FakeChat(replies=scripted)), CASES) for n, v in VERSIONS.items()}
    return all(g == {"passed": 1.0, "model_calls": 10, "failed": []} for g in got.values())


def crash():
    def ask(question):
        if "A200" in question:
            raise TimeoutError
        return {"answer": "SHIPPED", "model_calls": 2}
    got = K.run_cases(ask, CASES)
    return got == {"passed": 0.2, "model_calls": 8, "failed": [c["question"] for c in CASES[1:]]}


def limits():
    stubborn = lambda m: call("order_status", f"c{len(m)}", order_id="A100")
    models = [FakeChat(replies=stubborn) for _ in VERSIONS]
    got = [K.run_cases(v.make(m), CASES[:1]) for v, m in zip(VERSIONS.values(), models)]
    return all(g["passed"] == 0 and g["model_calls"] == 4 for g in got) and [len(m.calls) for m in models] == [4, 4, 4]


def lines():
    path = pathlib.Path(tempfile.mkdtemp()) / "x.py"
    path.write_text("# comment\n\nx = 1  # note\n   # more\nprint(x)\n", encoding="utf-8")
    return K.code_lines(path) == 2 and K.code_lines("with_langchain.py") < K.code_lines("plain.py")


def packages():
    core, chain = K.packages_behind("langchain-core"), K.packages_behind("langchain")
    return core < chain and {"langgraph", "langchain", "pydantic", "typing-extensions"} <= chain and "langgraph" not in core and "langchain-anthropic" not in chain and K.packages_behind("no-such-package-x") == set()


GOOD = {n: {"passed": 1.0} for n in VERSIONS}
def decision():
    text = pathlib.Path("DECISION.md").read_text(encoding="utf-8")
    parts = {p.split("\n", 1)[0].strip().lower(): p.split("\n", 1)[1] for p in text.split("\n## ")[1:]}
    return all(len(parts.get(h, "").split()) >= 15 and "<" not in parts[h] for h in ("decision", "evidence", "what we give up", "we will change this when"))


check("all three versions pass the same cases with 10 model calls", all_versions, "add up result['model_calls']")
check("a crash is a failed case, not the end", crash, "try / except inside the loop; compare in lower case")
check("all three stop a stubborn model after 4 calls", limits, "nothing to add: this checks that you measure it")
check("code_lines counts code only", lines, "skip empty lines and lines that start with #")
check("packages_behind follows indirect packages and skips extras", packages, "a list of names still to visit; importlib.metadata.requires")
check("choose takes the smallest version that fits", lambda: K.choose(GOOD, set()) == "plain" and K.choose(GOOD, {"middleware"}) == "langchain" and K.choose(GOOD, {"middleware", "resume"}) == "langgraph", "needs is a set: use &")
check("choose never takes a version that fails", lambda: K.choose({**GOOD, "langgraph": {"passed": 0.8}}, {"resume"}) is None and K.choose({**GOOD, "plain": {"passed": 0.8}}, set()) is None, "return None: fix it first")
check("DECISION.md says what, why, the price and when to change", decision, "copy DECISION.template.md; 15 words or more under each heading, no <placeholders>")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
