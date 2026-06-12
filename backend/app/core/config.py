"""
core/config.py
--------------
Central configuration for the DecodeLabs Rule-Based Chatbot.
All constants and settings live here — easy to extend without touching logic.
"""

APP_NAME = "DecodeLabs Rule-Based AI Chatbot"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = (
    "Project 1 — Industrial Training Kit | Batch 2026 | Powered by DecodeLabs. "
    "A deterministic, rule-based chatbot built on the IPO model."
)

# The bot's display name shown in responses
BOT_NAME = "DecoBot"

# Words that trigger a clean session exit
EXIT_KEYWORDS: list[str] = ["exit", "quit", "bye", "goodbye", "stop", "end"]

# The fallback message when no rule matches
FALLBACK_RESPONSE = (
    "I don't understand that yet. Try asking about: "
    "greetings, my name, the time, help, jokes, weather, or DecodeLabs!"
)
