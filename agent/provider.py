"""
Provider seam for sending a conversation to a model and receiving a reply.

This file intentionally keeps the provider implementation behind a single function:
- send_conversation(conversation: list[dict], stream=True)

By default this repository ships a safe "mock" provider that requires no API
keys and streams a simulated reply. Replace or extend the provider block below
to integrate a real model provider (OpenAI, Anthropic, Claude, etc.).

The rest of the code (agent.loop) only calls send_conversation and never touches
any provider SDK directly.
"""

import time
from typing import Generator, List, Dict

from .config import PROVIDER, MODEL_NAME, OPENAI_API_KEY, ASSISTANT_NAME, STREAMING_CHUNK_DELAY


def send_conversation(conversation: List[Dict], stream: bool = True):
    """Send the conversation to the selected provider.

    conversation: list of messages, each a dict with keys: 'role', 'content'.
    If stream=True, return a generator that yields chunks of the assistant's
    reply as they become available. If stream=False, return the final string.

    Current behavior:
    - PROVIDER=='mock': return a deterministic mocked reply (streams by chunks).
    - any other PROVIDER: raise RuntimeError with a helpful message.
    """

    if PROVIDER == "mock":
        # Build a simple reply based on the last user message so the loop feels real.
        user_messages = [m["content"] for m in conversation if m.get("role") == "user"]
        last = user_messages[-1] if user_messages else "Hello"
        reply = (
            f"{ASSISTANT_NAME}: I heard you say: \"{last}\" — I'm here for you. "
            "Tell me more or ask me to help with a decision. (mocked reply)"
        )
        if not stream:
            return reply

        # Stream the reply in small chunks to simulate real streaming.
        chunk_size = 16
        for i in range(0, len(reply), chunk_size):
            chunk = reply[i : i + chunk_size]
            time.sleep(STREAMING_CHUNK_DELAY)
            yield chunk
        return

    # Placeholder for real provider integration.
    # Example: if PROVIDER == 'openai': use openai.ChatCompletion.create(..., stream=True)
    raise RuntimeError(
        f"Provider '{PROVIDER}' is not implemented in this reference harness. "
        "Set PROVIDER=mock for local testing or implement the provider block in agent/provider.py."
    )
