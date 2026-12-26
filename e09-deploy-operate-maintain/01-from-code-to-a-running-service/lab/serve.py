"""A small web server around service.py (standard library only). You do not need to change it.

GET /livez   the process runs          GET /readyz   it can serve        POST /ask {"question": "..."}
"""
import json
import os
import signal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import service
from fakellm import FakeModel


class Server(ThreadingHTTPServer):
    daemon_threads = False  # server_close() waits for requests in progress


def make_server(host, port, model, checks):
    class Handler(BaseHTTPRequestHandler):
        timeout = 30  # a silent client cannot keep a thread for ever

        def reply(self, status, payload):
            body = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/livez":
                self.reply(200, {"alive": True})
            elif self.path == "/readyz":
                ok, report = service.readiness(checks)
                self.reply(200 if ok else 503, report)
            else:
                self.reply(404, {"error": "not found"})

        def do_POST(self):
            size = self.headers.get("Content-Length", "")
            if self.path != "/ask" or not size.isdecimal() or int(size) > 20_000:
                self.close_connection = True
                return self.reply(404 if self.path != "/ask" else 413, {"error": "not accepted"})
            try:
                question = json.loads(self.rfile.read(int(size)))["question"]
            except (ValueError, KeyError, TypeError):
                question = None
            self.reply(*service.handle(question, model, service.readiness(checks)[0]))

        def log_message(self, *args):
            pass  # a real service writes a trace here (E08-02)

    return Server((host, port), Handler)


def main():
    config = service.load_config(os.environ)
    print("starting with", service.public_config(config), flush=True)
    model = FakeModel(default="This is a stand-in answer.")
    server = make_server(os.environ.get("HOST", "127.0.0.1"), int(os.environ.get("PORT", "8080")), model, {"settings": lambda: True})

    def stop(*_):
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, stop)  # what platforms send before they replace a copy
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("stopping: finishing the requests in progress", flush=True)
    server.server_close()


if __name__ == "__main__":
    main()
