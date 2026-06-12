"""
models/schemas.py
-----------------
Pydantic models for request/response validation.
FastAPI uses these to auto-generate the Swagger docs and validate all I/O.
"""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """The payload a client sends to the /chat endpoint."""
    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="The raw user message to send to the chatbot.",
        examples=["Hello", "What is your name?", "Tell me a joke"],
    )

    class Config:
        json_schema_extra = {
            "example": {"message": "Hello"}
        }


class ChatResponse(BaseModel):
    """The payload the server returns after processing a message."""
    reply: str = Field(..., description="The chatbot's response.")
    should_exit: bool = Field(
        default=False,
        description="True if the user triggered an exit command.",
    )
    raw_input: str = Field(..., description="The original message as received.")
    clean_input: str = Field(..., description="The sanitized version of the message.")

    class Config:
        json_schema_extra = {
            "example": {
                "reply": "Hello! Welcome to DecodeLabs.",
                "should_exit": False,
                "raw_input": "  Hello  ",
                "clean_input": "hello",
            }
        }


class HealthResponse(BaseModel):
    status: str = "ok"
    app: str
    version: str
