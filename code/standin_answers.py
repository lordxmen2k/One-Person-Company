"""Canned answers for the offline stand-in.

The stand-in is what lets every recipe run with no account, no key and no
network. When a request asks for a named JSON schema, it answers with the
artifact below: the same job, every time, so that a reader sees the shape
of the real thing before spending a penny.

The job is in examples/larkspur/: a one-page AI use policy for Larkspur &
Co, a nine-person architecture practice. The canned answers are what the
stand-in returns for each of the five recipes.
"""

import json

SCOPE = {
    "summary": "A one-page AI use policy for Larkspur & Co, written in "
               "plain English for all nine people in the practice, with a "
               "short reading list and a note for the insurance broker.",
    "deliverables": [
        "a one-page AI use policy in plain English answering the four "
        "questions from the Friday meeting: client material in tools, "
        "disclosure of AI help, tools barred from client work, and what "
        "the broker is told",
        "a reading list of at most six items, each with one line on why "
        "it is there",
        "a two-paragraph note for the insurance broker naming the "
        "controls the policy puts in place",
        "one hour on a call, on the Friday after delivery, to answer "
        "questions from the staff",
    ],
    "risks": [
        "the policy could be read as legal advice on the AI Act or data "
        "protection law; it carries a line saying it is a practice "
        "policy and not legal advice",
        "the Friday notes may not contain every question the staff will "
        "ask; the policy needs a named person to answer new ones",
        "the partners may want one rule for client work and another for "
        "internal use; the policy keeps those two separate",
        "the broker note must not claim cover the policy has not bought; "
        "it states controls and asks the broker to confirm",
    ],
    "estimate_days": 4,
}

BRIEF = {
    "question": "What can a nine-person architecture practice tell its "
                "staff, its clients and its insurance broker about using "
                "AI on client work?",
    "findings": [
        {"claim": "A deployer of certain AI systems must disclose "
                  "generated text published to inform the public on "
                  "matters of public interest.",
         "source": "Regulation (EU) 2024/1689, Article 50",
         "strength": "strong"},
        {"claim": "The provider assigns output to the user, but says "
                  "output may not always be accurate and should not be "
                  "relied on as a sole source of truth or as a substitute "
                  "for professional advice.",
         "source": "OpenAI Terms of Use, effective 1 January 2026",
         "strength": "strong"},
        {"claim": "In the United Kingdom the author of a computer-"
                  "generated work is the person who made the arrangements "
                  "for its creation.",
         "source": "Copyright, Designs and Patents Act 1988, s. 9(3)",
         "strength": "strong"},
    ],
    "gaps": [
        "No source in the packet says whether a planning authority "
        "expects AI help to be disclosed in a planning statement; ask "
        "the local planning authority or a planning consultant.",
        "No source in the packet covers the practice's professional "
        "indemnity policy or what the broker will ask; put the question "
        "to the broker in writing and file the answer.",
        "No source in the packet covers client confidentiality or data "
        "protection; the practice's client contracts and privacy notice "
        "were not supplied.",
    ],
}

POLICY_BODY = """Larkspur & Co: using AI tools — practice policy

This policy applies to everyone at Larkspur & Co, in the office and on site. It covers any tool that generates or edits text, images or drawings, including AI chat tools and AI features built into software we already use.

Client material. Do not put client drawings, photographs, reports or a planning application into an AI tool that runs in the cloud without the partner's written permission. Ask the partner responsible for the job first and record the answer in the job file. If a tool is used on a job, say which tool and what it did.

Planning statements and reports. AI may help draft. A named member of staff checks every sentence against the drawings and the brief before anything is sent, and the person who signs signs it as their own. Where a statement is published to inform the public, a sentence at its foot says an AI tool helped draft it.

What stays with us. The rules the practice already follows — a person checks, a person signs, client confidentiality holds — do not change because a tool wrote the first draft. A tool that does not meet these terms is not used on client work.

The broker. The practice keeps a list of the tools used on client work, the checks in this policy and the person responsible for each. The practice manager gives that list to the broker before renewal.

This is a practice policy, not legal advice. Questions go to the practice manager.

First issued: [date] · Reviewed on: [date] · Owner: practice manager"""

DRAFT = {
    "body": POLICY_BODY,
    "claims": [
        {"text": "A named person checks each AI-assisted deliverable "
                 "before it is signed.",
         "source": "practice policy, Friday team meeting notes"},
        {"text": "Generated text published to inform the public is "
                 "disclosed as generated.",
         "source": "Regulation (EU) 2024/1689, Article 50"},
        {"text": "The provider assigns output to the user but warns it "
                 "may be inaccurate and is not a sole source of truth.",
         "source": "OpenAI Terms of Use, effective 1 January 2026"},
        {"text": "For a computer-generated work in the UK the author is "
                 "the person who made the arrangements for its creation.",
         "source": "Copyright, Designs and Patents Act 1988, s. 9(3)"},
    ],
}

REVIEW = {
    "verdict": "revise",
    "problems": [
        "The policy says client drawings must not go into cloud AI tools "
        "without written permission, but the Friday notes say two people "
        "already use an AI chat tool for email drafts; the policy does "
        "not say whether internal use is covered or who decides.",
        "The disclosure paragraph speaks of a statement published to "
        "inform the public without naming the documents; the duty turns "
        "on that, so name them.",
        "There is no date, no review point and no named person, so "
        "nobody knows who answers a new question.",
    ],
    "fixes": [
        "Add a line covering email drafts and other internal use, with "
        "the practice manager as the person who decides.",
        "Name the documents — planning statements and design and access "
        "statements — and say the disclosure is one sentence at the foot.",
        "Put a first-issued date, a review date a year out and the name "
        "of the owner at the foot of the page.",
    ],
}

PROVENANCE = {
    "task": "AI use policy for Larkspur & Co",
    "inputs": ["examples/larkspur/brief.txt",
               "examples/larkspur/sources.txt"],
    "model": "stub-model",
    "tool_calls": 0,
    "checked_by": "the operator",
}

SCHEMA_ANSWERS = {
    "scope": json.dumps(SCOPE, ensure_ascii=False),
    "brief": json.dumps(BRIEF, ensure_ascii=False),
    "draft": json.dumps(DRAFT, ensure_ascii=False),
    "review": json.dumps(REVIEW, ensure_ascii=False),
    "provenance": json.dumps(PROVENANCE, ensure_ascii=False),
}
