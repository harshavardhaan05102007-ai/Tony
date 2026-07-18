"""Interactive CLI loop for the agent.

Keeps a short in-memory conversation history (including a system prompt) and
passes that history to the provider seam. Streams the reply to the terminal as
chunks arrive. Handles provider errors gracefully and never crashes with a
stack trace in normal operation.
"""

from typing import List, Dict

from .config import SYSTEM_PROMPT, ASSISTANT_NAME
from .provider import send_conversation


def interactive_loop():
    print(f"{ASSISTANT_NAME} — text mode. Type 'exit' or Ctrl-C to quit.")
    # Conversation history: list of {'role': 'system'|'user'|'assistant', 'content': ...}
    history: List[Dict] = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        try:
            user = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not user:
            continue
        if user.lower() in ("exit", "quit"):
            print("Bye.")
            break

        # Append user message to history
        history.append({"role": "user", "content": user})

        # Call the provider seam and stream the reply
        print("Thinking...", end="", flush=True)
        try:
            stream_or_text = send_conversation(history, stream=True)

            # If the provider returned a generator, iterate and print chunks.
            print("\r", end="")  # clear the 'Thinking...' line
            print(f"{ASSISTANT_NAME}: ", end="", flush=True)

            # The mock provider yields strings. If a real provider is used that
            # returns an iterator yielding dict/events, adapt here.
            if hasattr(stream_or_text, "__iter__") and not isinstance(stream_or_text, str):
                for chunk in stream_or_text:
                    print(chunk, end="", flush=True)
                print()
            else:
                # Non-streaming fallback: print the full reply
                print(str(stream_or_text))

            # Append a lightweight assistant entry to history. For real providers
            # you should append the actual full assistant content.
            history.append({"role": "assistant", "content": "(assistant replied)"})

        except Exception as e:
            # Fail gracefully: show a short message and continue.
            print("\n[Error] Could not get a reply from the provider:", str(e))
            # Let the user decide the next step; do NOT crash with a traceback.


if __name__ == "__main__":
    interactive_loop()
