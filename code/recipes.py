"""The recipes.

One function per recipe, each with the same shape: a specification the
agent is given, a check that decides whether the result is any good, and
a budget the attempt may not exceed. The operator's judgement is named
where it occurs, and the part that can be handed over is handed over.

These are the versions the repository ships. The book prints them and
explains what each line is for; the gate checks that the code in the
book is this code.
"""

import agentkit
from agentkit import Client, Ledger, Task, run_task

import config


# ---------------------------------------------------------------- 1. scoping

SCOPE_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "scope",
        "schema": {
            "type": "object",
            "required": ["summary", "deliverables", "risks", "estimate_days"],
            "properties": {
                "summary": {"type": "string"},
                "deliverables": {"type": "array", "items": {"type": "string"}},
                "risks": {"type": "array", "items": {"type": "string"}},
                "estimate_days": {"type": "integer"},
            },
        },
    },
}

SCOPE_PROMPT = (
    "Scope this engagement as a specification somebody else could be "
    "checked against.\n"
    "Give the summary in one sentence, the deliverables as a list of things "
    "that will exist at the end, the risks as a list of things that could go "
    "wrong including anything about whether the work will be accepted, and "
    "the estimate in working days.\n"
    "Do not begin work. Only write the scope."
)


def scope_engagement(client, ledger, brief):
    """Recipe: scope the engagement before anything is started.

    The judgement call is the estimate of days, and it belongs to the
    operator, not to the agent. Everything else is drafting.
    """
    def check(result):
        if not isinstance(result, dict):
            return False, "the result was not an object"
        for field in ("summary", "deliverables", "risks", "estimate_days"):
            if field not in result:
                return False, "the scope is missing %s" % field
        if not result.get("risks"):
            return False, "no risk was stated, so the scope is not a scope"
        if not isinstance(result.get("estimate_days"), int):
            return False, "the estimate is not a number of days"
        return True, "the scope names what is delivered, what may go wrong, and how long"

    task = Task("scope", SCOPE_PROMPT, check, max_steps=3, max_dollars=0.25)
    return run_task(client, task, ledger=ledger,
                    context={"client brief": brief}, schema=SCOPE_SCHEMA)


# --------------------------------------------------------------- 2. research

BRIEF_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "brief",
        "schema": {
            "type": "object",
            "required": ["question", "findings", "gaps"],
            "properties": {
                "question": {"type": "string"},
                "findings": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["claim", "source", "strength"],
                        "properties": {
                            "claim": {"type": "string"},
                            "source": {"type": "string"},
                            "strength": {"type": "string",
                                         "enum": ["strong", "weak",
                                                  "contested"]},
                        },
                    },
                },
                "gaps": {"type": "array", "items": {"type": "string"}},
            },
        },
    },
}

BRIEF_PROMPT = (
    "Answer the question using the sources supplied.\n"
    "For each finding give the claim, the source it came from, and how "
    "strong the evidence is: strong, weak or contested.\n"
    "List under gaps the questions the supplied sources do not answer.\n"
    "A finding with no source is not a finding. Do not use any source that "
    "is not in the material you were given."
)


def research_brief(client, ledger, question, sources):
    """Recipe: research, with the sources handed over and the gaps named.

    The gap list is the part the operator reads first. An agent that
    reports no gaps has usually been asked too softly.
    """
    def check(result):
        if not isinstance(result, dict):
            return False, "the result was not an object"
        for field in ("question", "findings", "gaps"):
            if field not in result:
                return False, "the brief is missing %s" % field
        for finding in result.get("findings", []):
            if not finding.get("source"):
                return False, "a finding has no source"
        return True, "every finding has a source and the gaps are listed"

    task = Task("research", BRIEF_PROMPT, check, max_steps=3, max_dollars=0.50)
    return run_task(client, task, ledger=ledger,
                    context={"question": question, "sources": sources},
                    schema=BRIEF_SCHEMA)


# ------------------------------------------------------------- 3. production

PRODUCE_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "draft",
        "schema": {
            "type": "object",
            "required": ["body", "claims"],
            "properties": {
                "body": {"type": "string"},
                "claims": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["text", "source"],
                        "properties": {
                            "text": {"type": "string"},
                            "source": {"type": "string"},
                        },
                    },
                },
            },
        },
    },
}

PRODUCE_PROMPT = (
    "Write the deliverable.\n"
    "Return the body as a single string and a list of the claims it makes, "
    "each with the source from the material that supports it.\n"
    "Make no claim that the material does not support."
)


def produce(client, ledger, brief, sources):
    """Recipe: production, with the claims separated from the prose.

    The split matters. The prose is the work; the claims list is what the
    operator checks, and it is the part that survives a change of model.
    """
    def check(result):
        if not isinstance(result, dict):
            return False, "the result was not an object"
        body = result.get("body")
        if not isinstance(body, str) or len(body) < 40:
            return False, "there is no body, or it is too short to be work"
        claims = result.get("claims")
        if not isinstance(claims, list):
            return False, "the claims were not listed"
        for claim in claims:
            if not claim.get("source"):
                return False, "a claim has no source"
        return True, "there is a body and every claim has a source"

    task = Task("produce", PRODUCE_PROMPT, check, max_steps=3, max_dollars=1.00)
    return run_task(client, task, ledger=ledger,
                    context={"brief": brief, "sources": sources},
                    schema=PRODUCE_SCHEMA)


# ------------------------------------------------------------------ 4. review

REVIEW_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "review",
        "schema": {
            "type": "object",
            "required": ["verdict", "problems", "fixes"],
            "properties": {
                "verdict": {"type": "string",
                            "enum": ["accept", "revise", "reject"]},
                "problems": {"type": "array", "items": {"type": "string"}},
                "fixes": {"type": "array", "items": {"type": "string"}},
            },
        },
    },
}

REVIEW_PROMPT = (
    "Review the draft against the brief it was written from.\n"
    "Give the verdict: accept, revise or reject. List the problems you "
    "found, and for each one the fix. Do not rewrite the draft."
)


def review(client, ledger, draft, brief):
    """Recipe: the machine reads the draft so that the person reads it once.

    This is the step that does not scale with the fleet, and it is the
    step the operator must not skip. What is delegated here is the
    reading; the decision to accept is not.
    """
    def check(result):
        if not isinstance(result, dict):
            return False, "the result was not an object"
        if result.get("verdict") not in ("accept", "revise", "reject"):
            return False, "the verdict is not one of the three"
        if result.get("verdict") in ("revise", "reject") \
                and not result.get("problems"):
            return False, "the verdict is negative but no problem is named"
        return True, "the verdict is one of the three and the problems are named"

    task = Task("review", REVIEW_PROMPT, check, max_steps=3, max_dollars=0.40)
    return run_task(client, task, ledger=ledger,
                    context={"draft": draft, "brief": brief},
                    schema=REVIEW_SCHEMA)


# ------------------------------------------------------------- 5. provenance

PROVENANCE_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "provenance",
        "schema": {
            "type": "object",
            "required": ["task", "inputs", "model", "tool_calls", "checked_by"],
            "properties": {
                "task": {"type": "string"},
                "inputs": {"type": "array", "items": {"type": "string"}},
                "model": {"type": "string"},
                "tool_calls": {"type": "integer"},
                "checked_by": {"type": "string"},
            },
        },
    },
}

PROVENANCE_PROMPT = (
    "Write the provenance record for the work that was just done.\n"
    "Name the task, the inputs it was given, the model that did it, the "
    "number of tool calls it made, and the person who checked it."
)


def provenance(client, ledger, task_name, inputs, model, tool_calls,
               checked_by):
    """Recipe: the provenance record, written by the agent that did the work.

    This is the record a client, an insurer or a regulator will ask for
    one day. It is cheap to keep and impossible to reconstruct.
    """
    def check(result):
        if not isinstance(result, dict):
            return False, "the result was not an object"
        for field in ("task", "inputs", "model", "tool_calls", "checked_by"):
            if field not in result:
                return False, "the record is missing %s" % field
        if not result.get("checked_by"):
            return False, "nobody is recorded as having checked the work"
        return True, "the record names the work, the inputs, the model and the checker"

    task = Task("provenance", PROVENANCE_PROMPT, check, max_steps=2,
                max_dollars=0.10)
    return run_task(client, task, ledger=ledger,
                    context={
                        "task": task_name,
                        "inputs": "\n".join(inputs),
                        "model": model,
                        "tool_calls": tool_calls,
                        "checked_by": checked_by,
                    },
                    schema=PROVENANCE_SCHEMA)


# ------------------------------------------------------------- 6. the ledger

def ledger_entries(ledger, kind=None):
    """The operator's own view of the work: what was done, in order."""
    rows = ledger.read()
    if kind:
        rows = [row for row in rows if row.get("kind") == kind]
    return rows


def cost_of(rows):
    """What the work cost, summed over the ledger."""
    total = 0.0
    for row in rows:
        total += float(row.get("cost_usd", 0.0) or 0.0)
    return round(total, 6)


def make_client(meter=None):
    """The client the recipes use, built from the four settings."""
    if meter is None:
        meter = agentkit.CostMeter(
            input_price=config.PRICES["input_per_mtok"],
            output_price=config.PRICES["output_per_mtok"])
    return Client(
        base_url=config.BASE_URL,
        model=config.MODEL,
        api_key=config.API_KEY,
        meter=meter,
        style=config.STYLE,
    )
