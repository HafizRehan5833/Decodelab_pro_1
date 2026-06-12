"""
services/chatbot_engine.py
--------------------------
THE LOGIC ENGINE — Orchestrates the full IPO cycle.

  INPUT  →  PROCESS  →  OUTPUT
   (sanitize)  (match)   (respond)

This is the single source of truth for chat logic.
Both the FastAPI routes and the CLI import from here.
"""

from app.core.config import BOT_NAME, EXIT_KEYWORDS
from app.services.sanitizer import sanitize
from app.services.knowledge_base import get_response


class ChatResult:
    """Simple value object returned by the engine."""
    def __init__(self, reply: str, should_exit: bool = False):
        self.reply = reply
        self.should_exit = should_exit

    def __repr__(self):
        return f"ChatResult(reply={self.reply!r}, should_exit={self.should_exit})"


def process_message(raw_input: str) -> ChatResult:
    """
    Full IPO pipeline for a single user message.

    Steps:
      1. Sanitize  — normalize the raw string
      2. Exit check — detect kill commands
      3. Lookup    — O(1) dictionary match
      4. Return    — ChatResult with reply and exit flag
    """
    # ── Phase 1: Sanitization ──────────────────────────────────────────────
    clean = sanitize(raw_input)

    if not clean:
        return ChatResult(reply="Please type something so I can help you!")

    # ── Phase 2: Exit Strategy (Kill Command) ─────────────────────────────
    if clean in EXIT_KEYWORDS:
        return ChatResult(
            reply=f"Goodbye! Thanks for chatting with {BOT_NAME}. Keep building! 🚀",
            should_exit=True,
        )

    # ── Phase 3: Intent Match + Response Generation ───────────────────────
    reply = get_response(clean)
    return ChatResult(reply=reply)


def run_cli_loop() -> None:
    """
    THE HEARTBEAT — The infinite while loop.
    Keeps the chatbot alive until the Kill Command is received.
    Used exclusively by the CLI entry point (cli_chatbot.py).

    Mirrors the DecodeLabs slide:
        while True:
            user_input = get_input()
            if user_input == 'exit':
                break
            process(user_input)
    """
    print(f"\n{'='*55}")
    print(f"  🤖  Welcome to {BOT_NAME} — DecodeLabs Project 1")
    print(f"{'='*55}")
    print("  Type 'help' to see what I can do.")
    print("  Type 'exit' or 'quit' to end the session.\n")

    while True:                            # ← THE INFINITE LOOP (heartbeat)
        try:
            raw_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{BOT_NAME}: Session interrupted. Goodbye! 👋")
            break

        result = process_message(raw_input)
        print(f"{BOT_NAME}: {result.reply}\n")

        if result.should_exit:             # ← KILL COMMAND (clean break)
            break
