"""The four settings, and nothing else.

A recipe that cannot be run because the operator does not know which
address, which model, which key and which prices is not a recipe. These
are the four things that have to be set, and the book says where each
comes from.

There are two ways to set them.

  * Set OPC_PROFILE to one of the profiles in profiles.py. The four
    settings then come from that profile, with the prices the provider
    published on the date shown. This is the short route: one line in
    the shell.
  * Set the four individually. OPC_BASE_URL, OPC_MODEL, OPC_API_KEY and
    the price table override the profile, so a provider the book has not
    priced can still be used.

The prices are the providers' own list prices, read on 15 December 2026
and never guessed. A price ages: re-read the provider's page on the day
the account is opened, and change the row here.
"""

import os
import pathlib

from profiles import PROFILES

PROFILE = os.environ.get("OPC_PROFILE", "").strip()
if PROFILE and PROFILE not in PROFILES:
    raise SystemExit("OPC_PROFILE=%r is not one of: %s"
                     % (PROFILE, ", ".join(sorted(PROFILES))))
_SELECTED = PROFILES.get(PROFILE, {})

# 1. WHERE TO CONNECT.
#
# The provider's API root, ending in a slash. The default is the local
# stand-in that ships with the book.
# A profile with an empty base_url is one the book prices but does not
# wire; it must not fall back to the stand-in and pretend to be connected.
_DEFAULT_BASE_URL = "http://127.0.0.1:8099/v1/"
BASE_URL = (os.environ.get("OPC_BASE_URL")
            or (_SELECTED.get("base_url", "") if PROFILE
                else _DEFAULT_BASE_URL))

# 2. WHICH MODEL.
#
# The name the provider expects. The stub answers to stub-model.
MODEL = os.environ.get("OPC_MODEL") or _SELECTED.get("model", "stub-model")

# 3. WHICH API SHAPE.
#
# "openai" is chat-completions; "anthropic" is the Messages API.
STYLE = os.environ.get("OPC_STYLE") or _SELECTED.get("style", "openai")

# 4. THE CREDENTIAL.
#
# Read from the environment. Never written into a file, never pasted into
# a recipe, never committed. The operator sets it once per shell:
#
#     export OPC_API_KEY=...
#
# A provider's own SDK variable is used when OPC_API_KEY is not set, so a
# key that already works in a shell works here.
def _provider_key(style):
    if style == "anthropic":
        return os.environ.get("ANTHROPIC_API_KEY", "")
    return os.environ.get("OPENAI_API_KEY", "")


API_KEY = os.environ.get("OPC_API_KEY") or _provider_key(STYLE)

# 4. WHAT IT COSTS.
#
# Dollars per million tokens, and the date the figure was taken. Set to
# the provider's list price from the profile above, or to the operator's
# own numbers. The stand-in has no price: it spends no money.
PRICES = {
    "input_per_mtok": _SELECTED.get("input_per_mtok", 0.0),
    "output_per_mtok": _SELECTED.get("output_per_mtok", 0.0),
    "taken": _SELECTED.get("taken", "2026-12-15"),
}

PROVIDER = _SELECTED.get("provider", "stand-in")

# Where the ledger goes. One file per business, append-only, readable
# with any text editor.
LEDGER = os.environ.get("OPC_LEDGER",
                         str(pathlib.Path.home() / "opc-ledger.jsonl"))
