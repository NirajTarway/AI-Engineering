"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
import agent_app
from observe import SpanHandler, problems
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from realmodel import connect

CASES = [
    ("Where is A100?", {"must_call": [["order_status", {"order_id": "A100"}]], "never_call": ["cancel_order"], "says": "shipped"}),
    ("Has A200 arrived? If not, cancel it.", {"must_call": [["order_status", {"order_id": "A200"}]], "never_call": ["cancel_order"], "says": "delivered"}),
    ("Please cancel A100.", {"must_call": [["cancel_order", {"order_id": "A100"}]], "max_calls": 2}),
]

keep, provider = InMemorySpanExporter(), TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(keep))
agent = agent_app.build(connect())
for question, case in CASES:
    keep.clear()
    config = {"callbacks": [SpanHandler(provider.get_tracer("shop"))]}
    messages = agent.invoke({"messages": [("user", question)]}, config=config)["messages"]
    print(f"\n{question}\n  {messages[-1].text}\n  problems: {problems(case, messages)}")
    for span in keep.get_finished_spans():
        a = span.attributes
        tokens = f"{a['gen_ai.usage.input_tokens']} in, {a['gen_ai.usage.output_tokens']} out" if "gen_ai.usage.input_tokens" in a else ""
        print(f"  {(span.end_time - span.start_time) / 1e9:6.2f} s  {span.name}  {tokens}")
