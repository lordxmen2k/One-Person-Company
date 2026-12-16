"""The toolkit the recipes in this book use.

Standard library only, and deliberately so: a one-person firm should not
have to maintain a dependency tree to run its own business, and a recipe
that needs an installation step is a recipe that will not be followed.

Three things live here.

  * A client for a chat-completions API. It speaks the format the major
    providers publish, so pointing BASE_URL at a different provider changes
    nothing in the code. See config.py for the four settings.
  * A task loop with a budget, a verification pass and a cost receipt. The
    loop is bounded, it records what it did, and it refuses to call a
    result finished when the check does not pass.
  * A ledger. Every decision an agent makes and every result it produces
    is appended to a file the owner can read, because the provenance of
    the work is one of the four things a one-person firm has to own.

The recipe modules in recipes/ import from here and nothing else.
"""

import json
import os
import pathlib
import time
import urllib.error
import urllib.request
import uuid

VERSION = "1.0"

# The Anthropic Messages API pins its shape with a version header. The
# value moves from time to time; this is the one the provider's Get
# started page printed on 15 December 2026.
ANTHROPIC_VERSION = "2026-10-21"

# A model call costs money, and the cost is part of the recipe. These
# prices are per million tokens and are the operator's to set, not the
# book's: config.py carries the defaults and the date they were taken.
PRICE_INPUT_PER_MTOK = 0.0
PRICE_OUTPUT_PER_MTOK = 0.0


class ModelError(RuntimeError):
    """The provider refused, and refusing twice was not enough."""


class BudgetExceeded(RuntimeError):
    """The task would have cost more than the operator allowed."""


class CostMeter:
    """Counts what a piece of work cost, in tokens and in money."""

    def __init__(self, input_price=PRICE_INPUT_PER_MTOK,
                 output_price=PRICE_OUTPUT_PER_MTOK):
        self.input_price = input_price
        self.output_price = output_price
        self.calls = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def add(self, usage):
        self.calls += 1
        self.input_tokens += int(usage.get("prompt_tokens", 0))
        self.output_tokens += int(usage.get("completion_tokens", 0))

    @property
    def dollars(self):
        return (self.input_tokens * self.input_price
                + self.output_tokens * self.output_price) / 1_000_000.0

    def receipt(self):
        return {
            "calls": self.calls,
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "cost_usd": round(self.dollars, 6),
        }


class Client:
    """A chat-completions client.

    base_url  the root of the provider's API, ending in /
    model     the model name the provider expects
    api_key   the credential; read from the environment, never hard-coded
    """

    def __init__(self, base_url, model, api_key=None, timeout=120,
                 max_retries=3, meter=None, style="openai"):
        self.base_url = base_url if base_url.endswith("/") else base_url + "/"
        self.model = model
        self.api_key = api_key if api_key is not None else os.environ.get(
            "OPC_API_KEY", "")
        self.timeout = timeout
        self.max_retries = max_retries
        self.meter = meter if meter is not None else CostMeter()
        self.style = style

    def chat(self, messages, tools=None, response_format=None,
             temperature=0.2, max_tokens=None):
        """One call. Returns the parsed JSON body, with usage counted."""
        if self.style == "anthropic":
            return self._chat_anthropic(messages, response_format,
                                        temperature, max_tokens)
        body = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        if tools:
            body["tools"] = tools
        if response_format:
            body["response_format"] = response_format
        if max_tokens:
            body["max_tokens"] = max_tokens
        data = self._post("chat/completions", body, {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.api_key,
        })
        self.meter.add(data.get("usage", {}))
        return data

    def _chat_anthropic(self, messages, response_format=None,
                        temperature=0.2, max_tokens=None):
        """One call to the Messages API, returned in the shape the rest
        of the toolkit expects: choices[0].message.content and usage."""
        system = []
        convo = []
        for message in messages:
            if message.get("role") == "system":
                system.append(message.get("content", ""))
            else:
                convo.append({"role": message.get("role", "user"),
                              "content": message.get("content", "")})
        if response_format:
            system.append("Return only JSON that matches this schema:\n"
                          + json.dumps(response_format))
        body = {
            "model": self.model,
            "max_tokens": max_tokens or 2048,
            "messages": convo,
        }
        if system:
            body["system"] = "\n\n".join(system)
        if temperature is not None:
            body["temperature"] = temperature
        data = self._post("messages", body, {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": ANTHROPIC_VERSION,
        })
        text = "".join(block.get("text", "")
                       for block in data.get("content", [])
                       if block.get("type") == "text")
        usage = data.get("usage", {})
        tokens = {"prompt_tokens": usage.get("input_tokens", 0),
                  "completion_tokens": usage.get("output_tokens", 0)}
        self.meter.add(tokens)
        return {"choices": [{"message": {"role": "assistant",
                                         "content": text}}],
                "usage": tokens}

    def _post(self, path, body, headers):
        """POST one JSON body, retrying a refusal that is worth retrying."""
        payload = json.dumps(body).encode("utf-8")
        last = None
        for attempt in range(self.max_retries):
            request = urllib.request.Request(
                self.base_url + path,
                data=payload,
                headers=headers,
                method="POST",
            )
            try:
                with urllib.request.urlopen(request,
                                            timeout=self.timeout) as reply:
                    return json.loads(reply.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                detail = exc.read().decode("utf-8", errors="replace")[:300]
                last = ModelError("%s: %s" % (exc.code, detail))
                if exc.code not in (408, 409, 429, 500, 502, 503, 504):
                    break
            except Exception as exc:
                last = ModelError(str(exc)[:300])
            time.sleep(1.5 * (attempt + 1))
        raise last if last else ModelError("the call failed for no reason")

    def text(self, messages, **kwargs):
        """The assistant's text, and nothing else."""
        data = self.chat(messages, **kwargs)
        return data["choices"][0]["message"]["content"]

    def json(self, messages, **kwargs):
        """The assistant's text, parsed as JSON.

        This is the workhorse of the book. An agent that returns free text
        has to be read by a person; an agent that returns JSON can be
        checked by a program, which is the difference between delegating a
        step and delegating a decision.
        """
        raw = self.text(messages, **kwargs)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            start = raw.find("{")
            end = raw.rfind("}")
            if start >= 0 and end > start:
                return json.loads(raw[start:end + 1])
            raise


class Ledger:
    """An append-only record of what the agent fleet did.

    The operator can read it. That is the point: the ledger is how a
    one-person firm answers the question a client or a regulator will
    eventually ask, which is what was done and on whose instruction.
    """

    def __init__(self, path):
        self.path = pathlib.Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, kind, **fields):
        record = {"at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                  "kind": kind,
                  "run": fields.pop("run", uuid.uuid4().hex[:8])}
        record.update(fields)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        return record

    def read(self):
        if not self.path.exists():
            return []
        out = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                out.append(json.loads(line))
        return out


class Task:
    """A piece of work to hand to an agent.

    The three fields are the whole contract. The specification says what
    the result must be. The check decides whether it is. The budget caps
    what the attempt may cost.
    """

    def __init__(self, name, spec, check, max_steps=3, max_dollars=0.50,
                 max_output_chars=20000):
        self.name = name
        self.spec = spec
        self.check = check
        self.max_steps = max_steps
        self.max_dollars = max_dollars
        self.max_output_chars = max_output_chars

    def before_step(self, spend):
        if spend > self.max_dollars:
            raise BudgetExceeded(
                "%s: %s spent, %s allowed" % (self.name,
                                               round(spend, 4),
                                               self.max_dollars))


def run_task(client, task, ledger=None, context=None, tools=None,
             schema=None, prompt=None):
    """Run a task: ask, check, and if the check fails, ask again.

    The loop is deliberately small. It is a draft, a check and a second
    draft with the check's complaints attached, and then it stops. An
    agent loop that keeps going until it likes the answer is the loop
    that spends the budget.
    """
    run = uuid.uuid4().hex[:8]
    ledger = ledger if ledger is not None else Ledger("ledger.jsonl")
    ledger.append("task.start", run=run, name=task.name,
                  max_steps=task.max_steps, max_dollars=task.max_dollars)

    context = context or {}
    history = []
    result = None
    verdict = None

    instruction = prompt if prompt else task.spec
    # The material is given once and kept. A second attempt that has
    # forgotten the sources it was given is not a second attempt, it is
    # a different task, and it will not be checked against the same
    # things.
    messages = [
        {"role": "system",
         "content": "You are a careful worker. Answer with the result "
                    "only."},
        {"role": "user",
         "content": instruction + "\n\n" + context_note(context)},
    ]

    for step in range(1, task.max_steps + 1):
        task.before_step(client.meter.dollars)

        if schema:
            result = client.json(messages, response_format=schema)
        else:
            result = client.text(messages)
        history.append(result if isinstance(result, str)
                       else json.dumps(result, ensure_ascii=False))
        messages.append({"role": "assistant", "content": history[-1]})
        ledger.append("task.step", run=run, step=step, name=task.name,
                      output_chars=len(history[-1]))

        ok, verdict = task.check(result)
        ledger.append("task.check", run=run, step=step, name=task.name,
                      passed=bool(ok), verdict=str(verdict)[:300])
        # The budget is checked again after the call, because a task that
        # has just gone over its cap must stop rather than spend again.
        task.before_step(client.meter.dollars)
        if ok:
            break
        messages.append({"role": "user", "content":
                         "That result failed the check. The check said:\n"
                         + str(verdict)})
    else:
        ok = False

    receipt = client.meter.receipt()
    ledger.append("task.end", run=run, name=task.name, passed=bool(ok),
                  steps=step, verdict=str(verdict)[:300], **receipt)
    return {
        "task": task.name,
        "run": run,
        "passed": bool(ok),
        "verdict": verdict,
        "result": result,
        "cost": receipt,
        "steps": step,
    }


def context_note(context):
    """The context block. It is labelled, so that a reader of the ledger
    can tell what the agent was given and what it was not."""
    if not context:
        return "No further context was supplied."
    out = []
    for key, value in context.items():
        out.append("%s:\n%s" % (key, value))
    return "\n\n".join(out)
