"""A pretend mail server that keeps its mails in a file. Do not edit; nothing is sent."""
import json
import pathlib


class Outbox:
    def __init__(self, path):
        self.path = pathlib.Path(path)

    def mails(self):
        return json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else []

    def send(self, key, text):
        """Send a mail once per key. A second call with the same key does nothing and returns False."""
        mails = self.mails()
        if any(m["key"] == key for m in mails):
            return False
        self.path.write_text(json.dumps(mails + [{"key": key, "text": text}]), encoding="utf-8")
        return True
