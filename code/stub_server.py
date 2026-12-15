"""A local stand-in for a chat-completions API.

This is the thing that makes the recipes in this book runnable without a
provider account, and it is the thing that lets the repository's tests
run offline. It speaks the same wire format as the major providers: POST
to /v1/chat/completions with a JSON body, and a JSON body back with the
choices and the usage.

To make it answer a particular way, put a marker such as [stub:valid] at
the end of the last user message. With no marker it returns a default
answer that is deliberately not valid JSON, so that a recipe which
forgets to ask for structure fails in the way it would against a real
provider.

    python3 code/stub_server.py --port 8099
"""

import argparse
import json
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

MARKER = re.compile(r"\[stub:([a-z0-9_-]+)\]", re.I)

DEFAULT = "Here is the answer. It is prose, not a structure, so a recipe "
DEFAULT += "that needs a schema has not asked for one."

ANSWERS = {
    # A well-formed result for the scoping recipe.
    "scope": json.dumps({
        "summary": "A one-person firm with agent workers can take on "
                   "repeatable professional work if the scope is written "
                   "as a specification with a test attached.",
        "deliverables": ["a written scope", "an acceptance check"],
        "risks": ["the client may not accept agent-produced work"],
        "estimate_days": 4,
    }),
    # A result that is missing a required field.
    "scope_incomplete": json.dumps({
        "summary": "A scope was written.",
        "risks": [],
    }),
    # A well-formed research brief.
    "brief": json.dumps({
        "question": "What does the evidence say about the effect?",
        "findings": [
            {"claim": "The effect is measured.",
             "source": "The primary study",
             "strength": "strong"}
        ],
        "gaps": ["no study of the small-firm case"],
    }),
    # A well-formed review.
    "review": json.dumps({
        "verdict": "revise",
        "problems": ["the second paragraph repeats the first"],
        "fixes": ["cut the second paragraph"],
    }),
    # A well-formed provenance record.
    "provenance": json.dumps({
        "task": "scope",
        "inputs": ["the client's brief"],
        "model": "stub-model",
        "tool_calls": 0,
        "checked_by": "the operator",
    }),
}


SCRIPTED = {
    # A first attempt that fails the check, and a second that passes.
    "scope_then_good": ["scope_incomplete", "scope"],
}

COUNTS = {}


def answer_for(messages):
    """The answer for this call.

    A marker in any user message selects a scripted answer. Where the
    script is a list, the first call takes the first entry and later
    calls take the next, which is how the tests drive the retry path.
    """
    text = ""
    earlier = ""
    for message in reversed(messages or []):
        if message.get("role") == "user":
            piece = message.get("content", "")
            if not text:
                text = piece
            earlier += piece
    m = MARKER.search(text) or MARKER.search(earlier)
    if not m:
        return DEFAULT
    key = m.group(1).lower()
    script = SCRIPTED.get(key)
    if script:
        seen = COUNTS.get(key, 0)
        COUNTS[key] = seen + 1
        name = script[min(seen, len(script) - 1)]
        return ANSWERS.get(name, DEFAULT)
    return ANSWERS.get(key, DEFAULT)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def _send(self, payload, status=200):
        blob = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(blob)))
        self.end_headers()
        self.wfile.write(blob)

    def do_GET(self):
        if self.path.startswith("/v1/models"):
            self._send({"object": "list", "data": [
                {"id": "stub-model", "object": "model"}]})
        else:
            self._send({"error": "not found"}, 404)

    def do_POST(self):
        if not self.path.startswith("/v1/chat/completions"):
            self._send({"error": "not found"}, 404)
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            request = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send({"error": "bad json"}, 400)
            return
        content = answer_for(request.get("messages", []))
        self._send({
            "id": "stub",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": request.get("model", "stub-model"),
            "choices": [{
                "index": 0,
                "message": {"role": "assistant", "content": content},
                "finish_reason": "stop",
            }],
            "usage": {"prompt_tokens": 120, "completion_tokens": 60,
                      "total_tokens": 180},
        })


def serve(port=8099, background=True):
    """Start the stub and return (server, thread, base_url).

    A port of zero asks the operating system for a free one, and the
    address it hands back is the one to use, not the one asked for.
    """
    server = HTTPServer(("127.0.0.1", port), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    actual = server.server_address[1]
    return server, thread, "http://127.0.0.1:%d/v1/" % actual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8099)
    args = parser.parse_args()
    server = HTTPServer(("127.0.0.1", args.port), Handler)
    print("stub listening on http://127.0.0.1:%d/v1/" % args.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
