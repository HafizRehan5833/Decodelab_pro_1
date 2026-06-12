"""
api/v1/endpoints/chat.py
------------------------
FastAPI router for the chat API.

Endpoints:
  POST /api/v1/chat        — Send a message, get a response
  GET  /api/v1/chat/intents — List all known intents (for devs / UI)
"""

from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.chatbot_engine import process_message
from app.services.sanitizer import sanitize
from app.services.knowledge_base import STATIC_RESPONSES, DYNAMIC_RESPONSES

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post(
    "/",
    response_model=ChatResponse,
    summary="Send a message to the chatbot",
    description=(
        "Sends a raw user message through the full IPO pipeline: "
        "sanitization → intent matching → response generation."
    ),
)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Main chat endpoint.

    - Accepts a raw message string.
    - Runs the full IPO pipeline (sanitize → match → respond).
    - Returns the bot reply plus metadata.
    """
    raw = request.message
    clean = sanitize(raw)
    result = process_message(raw)

    return ChatResponse(
        reply=result.reply,
        should_exit=result.should_exit,
        raw_input=raw,
        clean_input=clean,
    )


@router.get(
    "/intents",
    summary="List all known intents",
    description="Returns the full list of keywords the chatbot understands.",
)
async def list_intents() -> dict:
    """
    Developer utility endpoint.
    Lists every intent key the knowledge base recognizes.
    """
    return {
        "static_intents": sorted(STATIC_RESPONSES.keys()),
        "dynamic_intents": sorted(DYNAMIC_RESPONSES.keys()),
        "total": len(STATIC_RESPONSES) + len(DYNAMIC_RESPONSES),
    }
