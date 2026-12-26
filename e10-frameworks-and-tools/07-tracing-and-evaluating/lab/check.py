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


O = load("observe")
import agent_app
from fakechat import FakeChat, call
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

QUESTION = "Where is A100? I live at 5 Main Street."


def run(*replies, **settings):
    """Run the agent; return its messages (None after a crash) and the finished spans."""
    keep, provider = InMemorySpanExporter(), TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(keep))
    handler = O.SpanHandler(provider.get_tracer("shop"), **settings)
    agent, messages = agent_app.build(FakeChat(replies=list(replies))), None
    try:
        messages = agent.invoke({"messages": [("user", QUESTION)]}, config={"callbacks": [handler]})["messages"]
    except (KeyError, TimeoutError):
        pass
    return messages, keep.get_finished_spans()


LOOK = call("order_status", order_id="A100")


def names():
    return [s.name for s in run(LOOK, "Shipped.")[1]] == ["chat fake-chat", "execute_tool order_status", "chat fake-chat", "invoke_agent"]


def tree():
    spans = run(LOOK, "Shipped.")[1]
    root = spans[-1]
    return root.parent is None and all(s.parent.span_id == root.context.span_id for s in spans[:-1]) and len({s.context.trace_id for s in spans}) == 1


def tokens():
    a = run(LOOK, "Shipped.")[1][0].attributes
    return a["gen_ai.usage.input_tokens"] == 21 and a["gen_ai.usage.output_tokens"] == 3 and a["gen_ai.request.model"] == "fake-chat"


def private():
    text = lambda spans: " ".join(str(dict(s.attributes)) for s in spans)
    return len(run(LOOK, "Shipped.")[1]) == 4 and "Main Street" not in text(run(LOOK, "Shipped.")[1]) and "Main Street" in text(run(LOOK, "Shipped.", capture_text=True)[1])


def errors():
    _, spans = run(call("order_status", order_id="Main Street"), "x")
    bad = [s.name for s in spans if s.status.status_code.name == "ERROR" and s.attributes["error.type"] == "KeyError"]
    _, down = run(TimeoutError("customer at Main Street"))
    everything = str([(dict(s.attributes), s.status.description, [dict(e.attributes) for e in s.events]) for s in [*spans, *down]])
    return bad == ["execute_tool order_status", "invoke_agent"] and [s.attributes.get("error.type") for s in down] == ["TimeoutError"] * 2 and "Main Street" not in everything


CASE = {"must_call": [["order_status", {"order_id": "A100"}]], "never_call": ["cancel_order"], "max_calls": 1, "says": "shipped"}


def path():
    good = run(LOOK, "It is SHIPPED.")[0]
    bad = run(call("cancel_order", order_id="A100"), call("order_status", "c2", order_id="A200"), "Done.")[0]
    return O.problems(CASE, good) == [] and O.problems({}, good) == [] and O.problems(CASE, bad) == ["missing call order_status", "forbidden call cancel_order", "too many tool calls", "answer lacks 'shipped'"]


def in_order():
    two = run(call("order_status", "1", order_id="A100"), call("order_status", "2", order_id="A200"), "ok")[0]
    a, b = ["order_status", {"order_id": "A100"}], ["order_status", {"order_id": "A200"}]
    return O.problems({"must_call": [a, b]}, two) == [] and O.problems({"must_call": [b, a]}, two) == ["missing call order_status"]


check("one span per model and tool call, none for inner steps", names, "open() for the four kinds the callbacks ask for")
check("every span hangs below the agent's span", tree, "nearest_span: climb self.parents until a run has a span")
check("model name and tokens are recorded", tokens, "close() sets the attributes; replace __ by a dot")
check("private text stays out unless you ask for it", private, "the callbacks use capture_text; open and close add nothing themselves")
check("errors are marked, without their text", errors, "error.type and Status(StatusCode.ERROR); no record_exception")
check("problems() judges path and answer", path, "check must_call, never_call, max_calls, says, in this order")
check("the order of the calls counts", in_order, "a shared iterator: `(name, args) in rest`")
check("the gate blocks what used to work", lambda: O.gate({"a": [], "b": ["x"], "c": []}, ["a", "b", "d"]) == {"passed": 2 / 3, "broken": ["b", "d"], "ok": False} and O.gate({"a": [], "b": ["x"]}, ["a"])["ok"] and O.gate({}, [])["passed"] == 0.0, "a case that is missing now is broken, too")

passed, total = sum(RESULTS), len(RESULTS)
print(f"\nScore: {passed}/{total}")
print("All checks pass." if passed == total else "Not done yet: fix the \u2718 lines above and run again.")
sys.stdout.flush()
os._exit(0 if passed == total else 1)  # some libraries keep threads open; do not wait for them
