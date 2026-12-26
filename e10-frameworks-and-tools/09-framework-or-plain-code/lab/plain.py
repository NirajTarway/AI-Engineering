"""The agent in plain Python: only the model client comes from a library. Do not edit."""
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from tools_and_cases import MAX_MODEL_CALLS, SYSTEM, TOOLS


def make(model):
    tools = {t.__name__: t for t in TOOLS}
    model = model.bind_tools(TOOLS)

    def ask(question):
        messages = [SystemMessage(SYSTEM), HumanMessage(question)]
        for n in range(1, MAX_MODEL_CALLS + 1):
            reply = model.invoke(messages)
            messages.append(reply)
            if not reply.tool_calls:
                return {"answer": reply.text, "model_calls": n}
            for c in reply.tool_calls:
                try:
                    result = tools[c["name"]](**c["args"])
                except Exception as error:
                    result = f"error: {type(error).__name__}"
                messages.append(ToolMessage(result, tool_call_id=c["id"]))
        return {"answer": "", "model_calls": MAX_MODEL_CALLS}

    return ask
