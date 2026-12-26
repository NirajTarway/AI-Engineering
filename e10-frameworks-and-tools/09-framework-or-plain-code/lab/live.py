"""Your code with a REAL model. Run: python live.py   (settings: see realmodel.py)

Not scored: a real model answers differently from day to day and from model to model.
"""
import time

import plain
import with_langchain
import with_langgraph
from compare import code_lines, import_seconds, packages_behind, run_cases
from realmodel import connect
from tools_and_cases import CASES

print("installed packages behind langchain-core, langgraph, langchain:", *[len(packages_behind(p)) for p in ("langchain-core", "langgraph", "langchain")])
for version in (plain, with_langchain, with_langgraph):
    start = time.perf_counter()
    result = run_cases(version.make(connect()), CASES)
    seconds = time.perf_counter() - start
    print(f"{version.__name__:15} {code_lines(version.__file__)} lines, import {import_seconds(version.__name__)} s, {seconds:.1f} s for {len(CASES)} cases: {result}")
