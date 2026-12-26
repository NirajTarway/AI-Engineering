"""Starts YOUR server for a client, over standard input and output. Do not edit.

An editor or an agent starts this file itself: python serve.py
Standard output carries the protocol: write log lines to standard error, not with print().
"""
import os
import pathlib

from make_shop import make
from server import build_server

here = pathlib.Path(__file__).parent
build_server(make(os.environ.get("SHOP_FOLDER") or here / "shop")).run("stdio")
