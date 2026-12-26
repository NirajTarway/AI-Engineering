"""The same agent with LangChain's create_agent. Do not edit."""
from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware
from tools_and_cases import MAX_MODEL_CALLS, SYSTEM, TOOLS


def make(model):
    limit = ModelCallLimitMiddleware(run_limit=MAX_MODEL_CALLS, exit_behavior="end")
    agent = create_agent(model, tools=TOOLS, system_prompt=SYSTEM, middleware=[limit])

    def ask(question):
        messages = agent.invoke({"messages": [("user", question)]})["messages"]
        replies = [m for m in messages if m.type == "ai" and m.usage_metadata]  # the limit adds one of its own
        return {"answer": messages[-1].text, "model_calls": len(replies)}

    return ask
