"""Spans for every model and tool call, and checks of an agent's path."""
from langchain_core.callbacks import BaseCallbackHandler
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode


class SpanHandler(BaseCallbackHandler):
    """Turns LangChain's callbacks into OpenTelemetry spans.

    LangChain calls these methods with a `run_id` and a `parent_run_id`. Most runs are inner
    parts of the framework: they get no span, but you must remember their parent, so that a
    tool's span finds the agent's span above it.

    Spans: "invoke_agent" (the outermost run), "chat <model>", "execute_tool <tool>".
    Attributes use the names of the GenAI conventions. Private text is recorded only with
    `capture_text=True`.
    """

    def __init__(self, tracer, capture_text=False):
        self.tracer = tracer
        self.capture_text = capture_text
        self.spans = {}  # run_id -> open span
        self.parents = {}  # run_id -> parent run_id

    def nearest_span(self, run_id):
        """The span of this run, or of the closest run above it that has one, or None."""
        while run_id is not None:
            if run_id in self.spans:
                return self.spans[run_id]
            run_id = self.parents.get(run_id)
        return None

    def open(self, name, run_id, parent_run_id, attributes):
        """Start a span below the nearest one and remember it under run_id."""
        self.parents[run_id] = parent_run_id
        above = self.nearest_span(parent_run_id)
        context = trace.set_span_in_context(above) if above else None
        self.spans[run_id] = self.tracer.start_span(name, context=context, attributes=attributes)

    def close(self, run_id, error=None, **attributes):
        """End the span of run_id, if it has one. With an error: status ERROR and the attribute
        "error.type" (the class name). Never put the error's text into the span: it may hold data."""
        span = self.spans.get(run_id)
        if span is None or not span.is_recording():
            return
        for key, value in attributes.items():
            span.set_attribute(key.replace("__", "."), value)
        if error is not None:
            span.set_attribute("error.type", type(error).__name__)
            span.set_status(Status(StatusCode.ERROR))
        span.end()

    # --- the callbacks: given ---------------------------------------------------------------
    def on_chain_start(self, serialized, inputs, *, run_id, parent_run_id=None, **kwargs):
        if parent_run_id is None:
            self.open("invoke_agent", run_id, None, {"gen_ai.operation.name": "invoke_agent"})
        else:
            self.parents[run_id] = parent_run_id

    def on_chain_end(self, outputs, *, run_id, **kwargs):
        self.close(run_id)

    def on_chain_error(self, error, *, run_id, **kwargs):
        self.close(run_id, error)

    def on_chat_model_start(self, serialized, messages, *, run_id, parent_run_id=None, metadata=None, **kwargs):
        model = (metadata or {}).get("ls_model_name", "unknown")
        attributes = {"gen_ai.operation.name": "chat", "gen_ai.request.model": model}
        if self.capture_text:
            attributes["gen_ai.input.messages"] = "\n".join(f"{m.type}: {m.text}" for m in messages[0])
        self.open(f"chat {model}", run_id, parent_run_id, attributes)

    def on_llm_end(self, response, *, run_id, **kwargs):
        usage = getattr(response.generations[0][0].message, "usage_metadata", None) or {}
        self.close(run_id, gen_ai__usage__input_tokens=usage.get("input_tokens", 0),
                   gen_ai__usage__output_tokens=usage.get("output_tokens", 0))

    def on_llm_error(self, error, *, run_id, **kwargs):
        self.close(run_id, error)

    def on_tool_start(self, serialized, input_str, *, run_id, parent_run_id=None, **kwargs):
        name = serialized["name"]
        attributes = {"gen_ai.operation.name": "execute_tool", "gen_ai.tool.name": name}
        if self.capture_text:
            attributes["gen_ai.tool.call.arguments"] = input_str
        self.open(f"execute_tool {name}", run_id, parent_run_id, attributes)

    def on_tool_end(self, output, *, run_id, **kwargs):
        self.close(run_id)

    def on_tool_error(self, error, *, run_id, **kwargs):
        self.close(run_id, error)


def path_of(messages):
    """The tool calls of a run, in order: [(name, args), ...]."""
    return [(c["name"], c["args"]) for m in messages for c in getattr(m, "tool_calls", None) or []]


def problems(case, messages):
    """What is wrong with this run? A case may have these keys; check them in this order:

    "must_call":  [[name, args], ...] must appear in this order (other calls may be between them)
                  -> "missing call <name>" for the first one that is not found
    "never_call": [name, ...]   -> "forbidden call <name>"
    "max_calls":  number        -> "too many tool calls"
    "says":       text the last message must contain (ignore case) -> "answer lacks '<text>'"
    """
    path, found = path_of(messages), []
    rest = iter(path)
    for name, args in case.get("must_call", []):
        if (name, args) not in rest:  # `in` moves the iterator forward: this keeps the order
            found.append(f"missing call {name}")
            break
    found += [f"forbidden call {n}" for n in case.get("never_call", []) if n in [name for name, _ in path]]
    if len(path) > case.get("max_calls", len(path)):
        found.append("too many tool calls")
    if case.get("says", "").lower() not in messages[-1].text.lower():
        found.append(f"answer lacks '{case['says']}'")
    return found


def gate(results, baseline):
    """May this version be released? `results` maps a case id to its list of problems, `baseline`
    is the list of case ids that passed before. Return {"passed", "broken", "ok"}: the share that
    passes, the sorted cases that passed before and do not pass (or are missing) now, and whether
    nothing is broken."""
    good = {case for case, found in results.items() if not found}
    broken = sorted(set(baseline) - good)
    return {"passed": len(good) / len(results) if results else 0.0, "broken": broken, "ok": not broken}
