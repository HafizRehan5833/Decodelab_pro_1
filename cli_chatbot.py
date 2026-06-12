"""
cli_chatbot.py
--------------
Pure Python CLI entry point for the Rule-Based Chatbot.
No server required — just run:

    python cli_chatbot.py

This is the classic terminal loop described in the DecodeLabs briefing.
"""

import sys
import os

# Make the backend app importable from the project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from backend.app.services.chatbot_engine import run_cli_loop

if __name__ == "__main__":
    run_cli_loop()
