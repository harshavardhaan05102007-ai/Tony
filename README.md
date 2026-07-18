# Aethrix - Tier 1 README

This repository contains a small reference implementation of Tier 1 (the
"brain") for the Aethrix assistant. The implementation is intentionally
minimal and keeps the model provider behind a single seam so you can replace
it later without touching the CLI logic.

Quickstart (local, mock provider)

1. Create a virtual environment and install dependencies:

   python3 -m venv .venv
   source .venv/bin/activate    # or .\.venv\Scripts\activate on Windows
   pip install -r requirements.txt

2. (Optional) Copy the example env file and tweak values:

   cp .env.example .env
   # By default PROVIDER=mock; the mock provider needs no API keys.

3. Run the CLI:

   python run.py

4. Type some messages. The mock provider will stream a simulated reply. The
   conversation history is kept in memory and is forgotten when you exit (Tier
   4 will add persistent memory).

Notes
- To integrate a real model provider, edit agent/provider.py and implement the
  provider block for your chosen API (OpenAI, Anthropic, Claude, etc.). Keep
  the send_conversation(conversation, stream=True) signature so the CLI code
  need not change.

- Keep secrets out of source control. Place API keys in environment variables
  or a local `.env` file (which is git-ignored).
