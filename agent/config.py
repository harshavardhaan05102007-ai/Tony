# Agent configuration and environment handling

import os
from dotenv import load_dotenv

load_dotenv()

# Basic identity and system prompt derived from AGENT.md
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Aethrix")
SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    f"You are {ASSISTANT_NAME}. Be warm, plain-spoken, and brief. Help relieve stress and assist in day-to-day life. "
    "Audience: group of ~100 users. Keep responses empathetic and concise.")

# Provider selection: 'mock' is the default for local testing without API keys.
PROVIDER = os.getenv("PROVIDER", "mock").lower()
MODEL_NAME = os.getenv("MODEL_NAME", "mock-model")

# Optional real-provider API keys (not required for mock provider)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# Add other provider keys as needed (DEEPGRAM_KEY, ELEVENLABS_KEY, etc.)

# Confirmation rules (from Tier 0 answers)
NEVER_AUTOMATIC = [
    "send_message",
    "spend_money",
    "delete_data",
    "change_setting",
]

# Runtime / behavior configuration
STREAMING_CHUNK_DELAY = float(os.getenv("STREAMING_CHUNK_DELAY", "0.06"))
