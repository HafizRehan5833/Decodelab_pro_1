"""
app/main.py
-----------
FastAPI application entry point.

Run with:
    uvicorn app.main:app --reload --port 8000

Docs available at:
    http://localhost:8000/docs   (Swagger UI)
    http://localhost:8000/redoc  (ReDoc)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import APP_NAME, APP_VERSION, APP_DESCRIPTION
from app.api.v1.endpoints.chat import router as chat_router
from app.models.schemas import HealthResponse


# ── App Initialization ─────────────────────────────────────────────────────
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS Middleware (allows the frontend HTML file to call the API) ─────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # In production, restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register Routers ───────────────────────────────────────────────────────
app.include_router(chat_router, prefix="/api/v1")


# ── Health Check ───────────────────────────────────────────────────────────
@app.get("/", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """Server health check — confirms the API is running."""
    return HealthResponse(status="ok", app=APP_NAME, version=APP_VERSION)
