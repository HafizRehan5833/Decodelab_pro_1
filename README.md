# 🤖 Rule-Based AI Chatbot — DecodeLabs Project 1

A production-grade rule-based chatbot built with **FastAPI** and **Python**.
Implements the full IPO (Input → Process → Output) model from the DecodeLabs
Architecture Briefing.

---

## 📁 Project Structure

```
rule_based_chatbot/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py          # App settings & constants
│   │   │
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       └── endpoints/
│   │   │           ├── __init__.py
│   │   │           └── chat.py    # Chat API routes
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py         # Pydantic request/response models
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── sanitizer.py       # Phase 1: Input sanitization
│   │   │   ├── knowledge_base.py  # The dictionary brain (O(1) lookup)
│   │   │   └── chatbot_engine.py  # Core IPO logic engine
│   │   │
│   │   ├── __init__.py
│   │   └── main.py                # FastAPI app entry point
│   │
│   └── requirements.txt
│
├── frontend/
│   └── index.html                 # Browser-based chat UI
│
├── tests/
│   ├── __init__.py
│   └── test_chatbot.py            # Unit tests
│
├── cli_chatbot.py                 # Pure Python CLI version (no server needed)
└── README.md
```

---

## 🚀 Quick Start

### Option A — CLI (Pure Python, no server)
```bash
python cli_chatbot.py
```

### Option B — FastAPI Web Server
```bash
# 1. Install dependencies
cd backend
pip install -r requirements.txt

# 2. Start the server
uvicorn app.main:app --reload --port 8000

# 3. Open the chat UI
# Open frontend/index.html in your browser
# OR visit http://localhost:8000/docs for the Swagger API docs
```

---

## 🧠 Architecture (IPO Model)

```
USER INPUT
    │
    ▼
[SANITIZATION]  →  lowercase + strip whitespace
    │
    ▼
[INTENT MATCH]  →  Dictionary O(1) lookup  ──→  EXIT? → break loop
    │
    ▼
[RESPONSE GEN]  →  Return reply or fallback
```

---

## ✅ Project 1 Checklist (from DecodeLabs Spec)

- [x] INPUT LOOP: Continuous `while` cycle
- [x] SANITIZATION: Handle case & whitespace
- [x] KNOWLEDGE BASE: Dictionary with 10+ intents
- [x] FALLBACK: Default response for unknowns
- [x] EXIT STRATEGY: Clean break command
- [x] BONUS: FastAPI REST API layer
- [x] BONUS: Browser-based chat UI
- [x] BONUS: Unit tests
