"""The engine profiles: where each provider is, what it charges, and when.

Separate from the settings so that the settings stay four lines long: this
file is the menu, config.py is the order. Every row was read from the
provider page on 15 December 2026. The style field is the shape of the API
the client speaks: openai is the chat-completions shape; anthropic is the
Messages API, which has a different request and response and is handled by
the same client; google marks a provider the book prices but whose client
wiring is not yet in this repository. A price ages: re-read the provider
page on the day the account is opened and change the row.
"""

# THE ENGINE PROFILES.
#
# Every row was read from the provider's published page on 15 December
# 2026. 'style' is the shape of the API the client speaks: "openai" is
# the chat-completions shape; "anthropic" is the Messages API, which has
# a different request and response and is handled by the same client.
# "google" marks a provider the book prices but whose client wiring is
# not yet in this repository.
PROFILES = {
    "openai-luna": {
        "provider": "OpenAI", "style": "openai",
        "base_url": "https://api.openai.com/v1/",
        "model": "gpt-6-luna",
        "input_per_mtok": 0.10, "output_per_mtok": 0.50,
        "taken": "2026-12-15",
        "note": "cheapest on the OpenAI list; above 272K input tokens the price is 2x input and 1.5x output",
    },
    "openai-sol": {
        "provider": "OpenAI", "style": "openai",
        "base_url": "https://api.openai.com/v1/",
        "model": "gpt-6.2-sol",
        "input_per_mtok": 2.00, "output_per_mtok": 10.00,
        "taken": "2026-12-15",
        "note": "the middle of the OpenAI list",
    },
    "openai-astra": {
        "provider": "OpenAI", "style": "openai",
        "base_url": "https://api.openai.com/v1/",
        "model": "gpt-6.3-astra",
        "input_per_mtok": 8.00, "output_per_mtok": 40.00,
        "taken": "2026-12-15",
        "note": "top of the OpenAI list; output costs five times input",
    },
    "anthropic-haiku": {
        "provider": "Anthropic", "style": "anthropic",
        "base_url": "https://api.anthropic.com/v1/",
        "model": "claude-haiku-5-5",
        "input_per_mtok": 0.10, "output_per_mtok": 0.50,
        "taken": "2026-12-15",
        "note": "the rate quoted is for prompts up to 100K tokens; above that it is $0.50 / $2.50",
    },
    "anthropic-sonnet": {
        "provider": "Anthropic", "style": "anthropic",
        "base_url": "https://api.anthropic.com/v1/",
        "model": "claude-sonnet-5-5",
        "input_per_mtok": 2.00, "output_per_mtok": 10.00,
        "taken": "2026-12-15",
        "note": "the middle of the Anthropic list",
    },
    "anthropic-opus": {
        "provider": "Anthropic", "style": "anthropic",
        "base_url": "https://api.anthropic.com/v1/",
        "model": "claude-opus-5-5",
        "input_per_mtok": 4.00, "output_per_mtok": 20.00,
        "taken": "2026-12-15",
        "note": "twice the Sonnet rate; for the hardest reasoning",
    },
    "anthropic-fable": {
        "provider": "Anthropic", "style": "anthropic",
        "base_url": "https://api.anthropic.com/v1/",
        "model": "claude-fable-5-2",
        "input_per_mtok": 8.00, "output_per_mtok": 40.00,
        "taken": "2026-12-15",
        "note": "the top of the standard Anthropic list; output five times input",
    },
    "google-hydrogen": {
        "provider": "Google", "style": "google",
        "base_url": "",
        "model": "gemini-4-hydrogen",
        "input_per_mtok": 1.50, "output_per_mtok": 7.50,
        "taken": "2026-12-15",
        "note": "the only Gemini 4 model with a free tier; client wiring is not in this repository yet",
    },
    "google-neon": {
        "provider": "Google", "style": "google",
        "base_url": "",
        "model": "gemini-4-neon",
        "input_per_mtok": 3.00, "output_per_mtok": 15.00,
        "taken": "2026-12-15",
        "note": "paid tier only; client wiring is not in this repository yet",
    },
    "google-carbon": {
        "provider": "Google", "style": "google",
        "base_url": "",
        "model": "gemini-4-carbon",
        "input_per_mtok": 4.00, "output_per_mtok": 20.00,
        "taken": "2026-12-15",
        "note": "paid tier only; client wiring is not in this repository yet",
    },
    "local-gpt-oss-20b": {
        "provider": "Ollama (local)", "style": "openai",
        "base_url": "http://127.0.0.1:11434/v1/",
        "model": "gpt-oss:20b",
        "input_per_mtok": 0.0, "output_per_mtok": 0.0,
        "taken": "2026-12-15",
        "note": "Apache-2.0 weights; runs within 16GB of memory; no token bill",
    },
    "local-gpt-oss-120b": {
        "provider": "Ollama (local)", "style": "openai",
        "base_url": "http://127.0.0.1:11434/v1/",
        "model": "gpt-oss:120b",
        "input_per_mtok": 0.0, "output_per_mtok": 0.0,
        "taken": "2026-12-15",
        "note": "Apache-2.0 weights; needs one 80GB GPU; no token bill",
    },
}
