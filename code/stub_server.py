"""A local stand-in for a chat-completions API.

This is the thing that makes the recipes in this book runnable without a
provider account, and it is the thing that lets the repository's tests
run offline. It speaks the same wire format as the major providers: POST
to /v1/chat/completions with a JSON body, and a JSON body back with the
choices and the usage. It also answers the Anthropic Messages shape at
/v1/messages, which is the other API shape the book's client speaks.

Two ways to make it answer:

  * Ask for a named JSON schema (response_format.json_schema.name). It
    returns the canned artifact for the worked job in examples/larkspur/
    with token counts that look like a real run's. This is the offline
    demo path: every recipe runs, with no account, no key and no network.
  * Put a marker such as [stub:scope] at the end of the last user
    message. Markers select the scripted answers the tests use, and keep
    the old 120/60 token counts so the tests stay exact.

With neither, it returns a deliberately unstructured prose answer, so
that a recipe which forgets to ask for structure fails the way it would
against a real provider.

    python3 code/stub_server.py --port 8099
"""

import argparse
import json
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import standin_answers

MARKER = re.compile(r"\[stub:([a-z0-9_-]+)\]", re.I)

DEFAULT = "Here is the answer. It is prose, not a structure, so a recipe "
DEFAULT += "that needs a schema has not asked for one."

READY_PROMPT = "Reply with the single word: ready"

ANSWERS = {
    # The scripted answers the tests use. They are small on purpose.
    "scope": json.dumps({
        "summary": "A one-person firm with agent workers can take on "
                   "repeatable professional work if the scope is written "
                   "as a specification with a test attached.",
        "deliverables": ["a written scope", "an acceptance check"],
        "risks": ["the client may not accept agent-produced work"],
        "estimate_days": 4,
    }),
    "scope_incomplete": json.dumps({
        "summary": "A scope was written.",
        "risks": [],
    }),
    "brief": json.dumps({
        "question": "What does the evidence say about the effect?",
        "findings": [
            {"claim": "The effect is measured.",
             "source": "The primary study",
             "strength": "strong"}
        ],
        "gaps": ["no study of the small-firm case"],
    }),
    "review": json.dumps({
        "verdict": "revise",
        "problems": ["the second paragraph repeats the first"],
        "fixes": ["cut the second paragraph"],
    }),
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


def text_of(messages):
    """The user text of the conversation, newest first, and all of it."""
    text = ""
    everything = ""
    for message in messages or []:
        if message.get("role") == "user":
            piece = message.get("content", "")
            if not text:
                text = piece
            everything += piece
    return text, everything


def named_schema(request):
    """The schema name a chat-completions request asked for, if any."""
    fmt = (request or {}).get("response_format") or {}
    return (fmt.get("json_schema") or {}).get("name")


def answer_for(messages, request=None):
    """The answer for this call.

    A marker in any user message selects a scripted answer. Where the
    script is a list, the first call takes the first entry and later
    calls take the next, which is how the tests drive the retry path.
    A named schema takes the canned artifact for the worked job.
    """
    text, everything = text_of(messages)
    m = MARKER.search(text) or MARKER.search(everything)
    if m:
        key = m.group(1).lower()
        script = SCRIPTED.get(key)
        if script:
            seen = COUNTS.get(key, 0)
            COUNTS[key] = seen + 1
            name = script[min(seen, len(script) - 1)]
            return ANSWERS.get(name, DEFAULT)
        return ANSWERS.get(key, DEFAULT)

    name = named_schema(request)
    if name in standin_answers.SCHEMA_ANSWERS:
        return standin_answers.SCHEMA_ANSWERS[name]

    # The Anthropic adapter carries the schema in the system text.
    blob = everything + "\n" + str((request or {}).get("system", ""))
    for name in standin_answers.SCHEMA_ANSWERS:
        if ('"name": "%s"' % name) in blob:
            return standin_answers.SCHEMA_ANSWERS[name]

    if READY_PROMPT in text:
        return "ready"
    return DEFAULT


def usage_for(messages, answer):
    """What the call used: the scripted figures for the tests, and counts
    in proportion to the text for the offline demo."""
    blob = "".join(str(m.get("content", "")) for m in (messages or []))
    if MARKER.search(blob) or READY_PROMPT in blob:
        return {"prompt_tokens": 120, "completion_tokens": 60,
                "total_tokens": 180}
    prompt = max(40, len(blob) // 4 + 80)
    completion = max(10, len(answer) // 4)
    return {"prompt_tokens": prompt, "completion_tokens": completion,
            "total_tokens": prompt + completion}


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
        length = int(self.headers.get("Content-Length", 0))
        try:
            request = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send({"error": "bad json"}, 400)
            return

        if self.path.startswith("/v1/chat/completions"):
            messages = request.get("messages", [])
            content = answer_for(messages, request)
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
                "usage": usage_for(messages, content),
            })
            return

        if self.path.rstrip("/").endswith("/messages"):
            messages = list(request.get("messages", []))
            if request.get("system"):
                messages = ([{"role": "system", "content": request["system"]}]
                            + messages)
            content = answer_for(messages, request)
            usage = usage_for(messages, content)
            self._send({
                "id": "stub-msg",
                "type": "message",
                "role": "assistant",
                "model": request.get("model", "stub-model"),
                "content": [{"type": "text", "text": content}],
                "stop_reason": "end_turn",
                "usage": {"input_tokens": usage["prompt_tokens"],
                          "output_tokens": usage["completion_tokens"]},
            })
            return

        self._send({"error": "not found"}, 404)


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
