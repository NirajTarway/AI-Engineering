# E10-06 exercises: Your own MCP server

Each exercise says what **evidence** to produce. Work in your own copy of the lab, after it scores 8/8.

### Exercise 1

**Easy.** Count the words the model is told about each tool (name, description, arguments). Evidence: three numbers, and an estimate for a server with sixty tools.

### Exercise 2

**Easy.** Change one word in a docstring and compare the fingerprints. Then rename an argument. Evidence: the hashes, and what `allowed_tools` returns.

### Exercise 3

**Medium.** Add `print("starting")` to a stdio server and a `print` inside a tool. Evidence: does it still work with these versions? Where should the text go?

### Exercise 4

**Medium.** Raise a `ValueError("limit must be at least 1")` inside a tool instead of a `ToolError`. Evidence: what the client sees in both cases.

### Exercise 5

**Hard.** Run the server over HTTP (`run("streamable-http", port=8765)`) and connect with `MCPAdapter("http://127.0.0.1:8765/mcp")`. Evidence: the list of tools, and what is missing before others may use it.

## Challenge

Write a server for something you use every day (notes, a calendar file, a build log), read-only. Connect it to your editor's agent, use it for a day, and write down every call that surprised you.

## Self-check quiz

1. Who chooses a tool, who attaches a resource, who picks a prompt?
2. Why open the database read-only if the server has no writing tool?
3. What does the model see when your tool raises a `KeyError`?
4. What is a "rug pull"?
5. MCP or A2A: your agent asks the agent of another company to plan a delivery.

Answers are in [solutions.md](solutions.md). Try first.
