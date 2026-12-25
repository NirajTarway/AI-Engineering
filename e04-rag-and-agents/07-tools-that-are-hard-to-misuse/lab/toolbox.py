"""Tools that check arguments, ask before acting and act only once per key."""


def validate_args(schema, args):
    raise NotImplementedError("sorted problems: missing, unknown, wrong type, not allowed")


def tool_spec(name, description, schema):
    raise NotImplementedError("the function-tool shape many chat APIs accept")


class ToolBox:
    def __init__(self, approve):
        self.approve = approve      # approve(name, args) -> bool, asked before a side effect
        self._tools = {}
        self._done = {}             # idempotency key -> successful reply

    def register(self, name, fn, schema, side_effect=False):
        self._tools[name] = (fn, schema, side_effect)

    def call(self, name, args, key=None):
        raise NotImplementedError("known? valid? key? already done? approved? then run")
