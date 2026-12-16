"""The four settings, and nothing else.

A recipe that cannot be run because the operator does not know which
address, which model, which key and which prices is not a recipe. These
are the four things that have to be set, and the book says where each
comes from.
"""

import os
import pathlib

# 1. WHERE TO CONNECT.
#
# The provider's API root, ending in a slash. The client speaks the
# chat-completions format, so this is the only line that changes when
# the operator moves to a different provider. For the local stand-in that
# ships with the book, it is:
#
#     http://127.0.0.1:8099/v1/
#
BASE_URL = os.environ.get("OPC_BASE_URL", "http://127.0.0.1:8099/v1/")

# 2. WHICH MODEL.
#
# The name the provider expects. The stub answers to stub-model.
MODEL = os.environ.get("OPC_MODEL", "stub-model")

# 3. THE CREDENTIAL.
#
# Read from the environment. Never written into a file, never pasted into
# a recipe, never committed. The operator sets it once per shell:
#
#     export OPC_API_KEY=...
#
# The stub does not need one and ignores whatever is set.
API_KEY = os.environ.get("OPC_API_KEY", "")

# 4. WHAT IT COSTS.
#
# Dollars per million tokens, and the date the figure was taken. The
# book's recipes report what a piece of work cost, and the operator
# needs the real prices to check that a job is worth doing. Set them to
# the operator's own numbers; the defaults are the ones the book
# recorded, and the date is on the line below.
PRICES = {
    "input_per_mtok": 0.00,
    "output_per_mtok": 0.00,
    "taken": "2026-12-15",
}

# Where the ledger goes. One file per business, append-only, readable
# with any text editor.
LEDGER = os.environ.get("OPC_LEDGER",
                         str(pathlib.Path.home() / "opc-ledger.jsonl"))
