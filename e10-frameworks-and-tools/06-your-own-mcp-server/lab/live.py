"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
import asyncio
import pathlib

from client import allowed_tools, approve
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from realmodel import connect

QUESTIONS = ["When will my refund be paid?", "At what time do parcels leave the warehouse?", "Which orders of customer c2 exist?"]


async def main():
    async with MCPAdapter(pathlib.Path("serve.py").resolve()) as adapter:
        tools = await adapter.list_tools()
        usable, _ = allowed_tools(tools, approve(tools, ["list_documents", "read_document", "find_orders"]))
        agent = create_agent(connect(), usable, system_prompt="Answer from the shop's documents and orders. Use the tools.")
        for question in QUESTIONS:
            result = await agent.ainvoke({"messages": [("user", question)]}, {"recursion_limit": 20})
            calls = [(c["name"], c["args"]) for m in result["messages"] for c in getattr(m, "tool_calls", None) or []]
            print(f"\n{question}\n  calls: {calls}\n  {result['messages'][-1].text}")


asyncio.run(main())
