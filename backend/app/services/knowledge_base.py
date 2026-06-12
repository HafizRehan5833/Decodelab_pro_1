"""
services/knowledge_base.py
--------------------------
THE BRAIN: The O(1) hash-map knowledge base.

Why a dictionary and NOT if-elif?
  - if-elif ladder = O(n) — scans every condition linearly.
  - Dictionary lookup = O(1) — instant retrieval regardless of size.
  (Ref: DecodeLabs Briefing, "Algorithmic Efficiency" slide)

Each key is a sanitized user intent.
Each value is the bot's hard-coded, deterministic response.
"""

import datetime

# ---------------------------------------------------------------------------
# STATIC RESPONSES  (plain strings)
# ---------------------------------------------------------------------------
STATIC_RESPONSES: dict[str, str] = {
    # --- Greetings ---
    "hello": "Hello! Welcome to DecodeLabs. How can I assist you today?",
    "hi": "Hi there! Great to see you. Ask me anything!",
    "hey": "Hey! I'm DecoBot, your rule-based AI assistant. What's up?",
    "good morning": "Good morning! Ready to build some intelligent systems today?",
    "good afternoon": "Good afternoon! Hope your coding session is going well.",
    "good evening": "Good evening! Still coding? Respect. 💪",
    # --- Identity ---
    "what is your name": "My name is DecoBot — built by an AI Engineer intern at DecodeLabs!",
    "who are you": "I am DecoBot, a rule-based AI chatbot. Project 1 of the DecodeLabs AI Training Kit.",
    "who made you": "I was built by an intern at DecodeLabs using Python and the IPO model.",
    "what are you": "I am a deterministic, rule-based chatbot. No neural networks — pure logic!",
    # --- Help ---
    "help": (
        "Sure! You can ask me about:\n"
        "  • Greetings (hello, hi, hey…)\n"
        "  • My identity (who are you, what is your name…)\n"
        "  • The time or date\n"
        "  • A joke\n"
        "  • DecodeLabs\n"
        "  • How I work\n"
        "Type 'exit' or 'quit' to end the session."
    ),
    # --- DecodeLabs ---
    "what is decodelabs": (
        "DecodeLabs is an AI training institute based in Greater Lucknow, India. "
        "They run hands-on AI engineering programs — this chatbot is Project 1!"
    ),
    "tell me about decodelabs": (
        "DecodeLabs (Batch 2026) trains aspiring AI engineers through real-world "
        "projects. Starting from rule-based systems and progressing to deep learning."
    ),
    # --- Jokes ---
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "joke": "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads. 🍫",
    # --- How it works ---
    "how do you work": (
        "I follow the IPO model:\n"
        "  1. INPUT — Your message is captured.\n"
        "  2. PROCESS — It's sanitized (lowercased + stripped), then looked up\n"
        "               in my O(1) dictionary knowledge base.\n"
        "  3. OUTPUT — A hard-coded or computed response is returned.\n"
        "No machine learning. 100% deterministic logic!"
    ),
    "what is rule based ai": (
        "Rule-based AI uses explicit if-else / dictionary logic to respond. "
        "It's a 'white box' — fully traceable, zero hallucination risk, "
        "and essential for compliance in Finance & Healthcare. "
        "(Ref: DecodeLabs Architecture Briefing)"
    ),
    # --- Motivational ---
    "motivate me": (
        "An LLM without rules is a hallucination engine. "
        "YOU are building the skeleton that holds the intelligence. Keep going! 🚀"
    ),
    "i am tired": "Even the best engineers get tired. Take a short break, then come back stronger! ☕",
    # --- Thanks ---
    "thank you": "You're welcome! Happy to help. Type 'help' to see what else I can do.",
    "thanks": "Anytime! Keep building cool things. 🛠",
}

# ---------------------------------------------------------------------------
# DYNAMIC RESPONSES  (functions called at runtime)
# ---------------------------------------------------------------------------
DYNAMIC_RESPONSES: dict[str, callable] = {
    "what time is it": lambda: f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}.",
    "what is the date": lambda: f"Today's date is {datetime.datetime.now().strftime('%A, %d %B %Y')}.",
    "what day is it": lambda: f"Today is {datetime.datetime.now().strftime('%A')}.",
}


def get_response(clean_input: str) -> str:
    """
    O(1) lookup: check static map first, then dynamic map.
    Returns the fallback message if no key matches.
    Imported and called by the chatbot engine — never by routes directly.
    """
    from app.core.config import FALLBACK_RESPONSE  # avoid circular at module level

    if clean_input in STATIC_RESPONSES:
        return STATIC_RESPONSES[clean_input]

    if clean_input in DYNAMIC_RESPONSES:
        return DYNAMIC_RESPONSES[clean_input]()  # call the lambda

    return FALLBACK_RESPONSE
