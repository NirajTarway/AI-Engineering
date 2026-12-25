"""Offline test of the live labs, against a stand-in HTTP server. Run: python live/test_live.py

It proves that the client, its error handling and the four labs work. It says nothing about any real model.
"""
import contextlib
import io
import json
import pathlib
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import live_1_flaky, live_2_judge, live_3_rag, live_4_agent, livellm  # noqa: E402

KEY = "sk-FAKE-for-lab-only"
seen, script = [], []  # script: (status, raw body) replies to send before the normal ones


def reply_to(prompt):
    if "Which answer is better" in prompt:
        good = {g for _, g, _ in live_2_judge.PAIRS}
        return "Answer A." if prompt.split("Answer A: ")[1].split("\n")[0] in good else "B"
    if "ACTION: tool" in prompt:
        for needle, action, answer in (("17*23", "calc | 17*23", "391"), ("3 lamps", "calc | 3*30", "90"), ("2 pens", "calc | 2*2+4*5", "24")):
            if needle in prompt:
                return f"FINAL: {answer}" if "->" in prompt else f"ACTION: {action}"
    if "Answer only from these notes" in prompt:
        first = prompt.split("\n")[1]
        return f"{first.split('] ', 1)[1]} [{first[1:first.index(']')]}]"
    return next((c["expect"] for c in live_1_flaky.CASES if c["prompt"] == prompt), "hello")


class Server(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((self.path, self.headers["Authorization"], body))
        if script:
            status, raw = script.pop(0)
        else:
            text = reply_to(body["messages"][-1]["content"])
            status, raw = 200, json.dumps({"choices": [{"message": {"content": text}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 11, "completion_tokens": 3}})
        self.send_response(status)
        self.end_headers()
        self.wfile.write(raw.encode())

    def log_message(self, *args):
        pass


def raises(kind, fn):
    try:
        fn()
    except kind as e:
        return type(e) is kind and KEY not in str(e)
    return False


def output(lab, model):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        lab.run(model)
    return out.getvalue()


def main():
    server = HTTPServer(("127.0.0.1", 0), Server)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    m = livellm.LiveModel(f"http://127.0.0.1:{server.server_port}/v1/", "stand-in", KEY, timeout=10)
    r = m.complete("hi", system="be kind", temperature=0.5, max_tokens=7)
    path, auth, body = seen[-1]
    results = {
        "request has the chat shape": path == "/v1/chat/completions" and auth == f"Bearer {KEY}" and body == {"model": "stand-in", "temperature": 0.5, "max_tokens": 7, "messages": [{"role": "system", "content": "be kind"}, {"role": "user", "content": "hi"}]},
        "reply is read": (r.text, r.input_tokens, r.output_tokens, r.finish_reason) == ("hello", 11, 3, "stop"),
        "the key is never shown": KEY not in repr(m),
    }
    for status, kind in ((503, livellm.TransientError), (429, livellm.TransientError), (404, livellm.ModelError)):
        script.append((status, "{}"))
        results[f"HTTP {status} is a {kind.__name__}"] = raises(kind, lambda: m.complete("x"))
    script.append((200, "<html>"))
    results["a reply that is not JSON is a ModelError"] = raises(livellm.ModelError, lambda: m.complete("x"))
    script.append((200, "{}"))
    results["a reply without choices is a ModelError"] = raises(livellm.ModelError, lambda: m.complete("x"))
    results["lab 1 runs"] = "pass rate 1.00, consistent pass 1.00" in output(live_1_flaky, m)
    results["lab 2 finds a fair judge"] = "right 12, wrong 0, ties 0, unclear 0" in output(live_2_judge, m)
    rag = output(live_3_rag, m)
    results["lab 3: golden set passes, customer words do not"] = "passed 8/8" in rag and "passed 0/4" in rag
    agent = output(live_4_agent, m)
    results["lab 4: the agent finishes all tasks"] = agent.count("success 1.00") == 3 and "calc | 3*30 -> 90" in agent
    results["calc refuses code"] = raises(ValueError, lambda: live_4_agent.calc("__import__('os')"))
    server.shutdown()
    server.server_close()
    results["a server that is off is a TransientError"] = raises(livellm.TransientError, lambda: m.complete("x"))
    for name, ok in results.items():
        print("ok  " if ok else "FAIL", name)
    if not all(results.values()):
        print(rag, agent)
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
