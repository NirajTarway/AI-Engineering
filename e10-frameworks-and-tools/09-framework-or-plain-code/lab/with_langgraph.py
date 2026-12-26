"""The same agent as a LangGraph graph. Do not edit."""
from langchain_core.messages import SystemMessage
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from tools_and_cases import MAX_MODEL_CALLS, SYSTEM, TOOLS


def make(model):
    model = model.bind_tools(TOOLS)

    def think(state):
        return {"messages": [model.invoke([SystemMessage(SYSTEM), *state["messages"]])]}

    def after_tools(state):
        return "think" if sum(m.type == "ai" for m in state["messages"]) < MAX_MODEL_CALLS else "__end__"

    graph = StateGraph(MessagesState)
    graph.add_node("think", think)
    graph.add_node("tools", ToolNode(TOOLS))
    graph.add_edge(START, "think")
    graph.add_conditional_edges("think", tools_condition)
    graph.add_conditional_edges("tools", after_tools, ["think", "__end__"])
    app = graph.compile()

    def ask(question):
        messages = app.invoke({"messages": [("user", question)]})["messages"]
        last = messages[-1]
        return {"answer": last.text if last.type == "ai" else "", "model_calls": sum(m.type == "ai" for m in messages)}

    return ask
