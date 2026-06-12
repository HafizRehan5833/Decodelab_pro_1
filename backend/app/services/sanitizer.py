"""
services/sanitizer.py
---------------------
PHASE 1 — INPUT & SANITIZATION

Mirrors the DecodeLabs slide:
    raw_input = input('You: ')
    clean_input = raw_input.lower().strip()

Centralizing sanitization here means the API layer and the
CLI both use identical normalization logic.
"""


def sanitize(raw_input: str) -> str:
    """
    Normalize raw user input:
      1. Strip leading/trailing whitespace
      2. Convert to lowercase
      3. Collapse internal multiple spaces into one

    Examples:
      "  Hello  "   → "hello"
      "HeLLo WoRLd" → "hello world"
      "WHAT IS YOUR NAME" → "what is your name"
    """
    return " ".join(raw_input.strip().lower().split())
