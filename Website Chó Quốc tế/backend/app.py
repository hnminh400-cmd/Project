"""FastAPI server for DogHub AI consultation chat and frontend static serving."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ai_engine import FallbackProvider, load_provider
from knowledge import BREEDS, filter_matching_breeds

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
load_dotenv(BASE_DIR / ".env")

logger = logging.getLogger("doghub.backend")
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

app = FastAPI(
    title="DogHub AI Consultation Backend",
    description="Backend API hỗ trợ tích hợp mô hình AI cho Chat box tư vấn DogHub.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

ai_provider, startup_warning = load_provider()
fallback_provider = FallbackProvider()
if startup_warning:
    logger.warning(startup_warning)
else:
    logger.info("AI Provider active: %s (%s)", ai_provider.provider_name, ai_provider.model_name)


class ChatTurn(BaseModel):
    """Single message turn in the conversation history."""

    role: str = Field(..., pattern="^(user|assistant)$")
    content: str = Field(..., min_length=1, max_length=4000)


class UserProfile(BaseModel):
    """Active filter criteria selected by the user on the DogHub frontend."""

    region: str = "all"
    budget: str = "all"
    space: str = "all"
    traits: list[str] = Field(default_factory=list)
    selectedBreed: str | None = None


class ChatRequest(BaseModel):
    """Request payload for /api/chat."""

    message: str = Field(..., min_length=1, max_length=2000)
    history: list[ChatTurn] = Field(default_factory=list)
    profile: UserProfile | None = None


class ChatResponse(BaseModel):
    """Response payload for /api/chat."""

    reply: str
    provider: str
    model: str
    fallbackUsed: bool = False
    matchedBreeds: list[str] = Field(default_factory=list)
    warning: str | None = None


@app.get("/api/health")
def health_check() -> dict[str, Any]:
    """Return backend health status and currently loaded AI provider info."""
    return {
        "status": "ok",
        "provider": ai_provider.provider_name,
        "model": ai_provider.model_name,
        "breedsCount": len(BREEDS),
        "warning": startup_warning,
    }


@app.get("/api/breeds")
def list_breeds() -> dict[str, Any]:
    """Return the DogHub breed catalog."""
    return {"breeds": BREEDS, "count": len(BREEDS)}


@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(payload: ChatRequest) -> ChatResponse:
    """Generate an AI consultation reply grounded in DogHub breed data and user profile."""
    profile_dict = payload.profile.model_dump() if payload.profile else {}
    history_list = [turn.model_dump() for turn in payload.history]
    matched_names = [b["name"] for b in filter_matching_breeds(profile_dict)[:5]]

    try:
        reply_text = ai_provider.generate(payload.message.strip(), history_list, profile_dict)
        if not reply_text:
            raise RuntimeError("Mô hình AI trả về phản hồi rỗng.")
        return ChatResponse(
            reply=reply_text,
            provider=ai_provider.provider_name,
            model=ai_provider.model_name,
            fallbackUsed=False,
            matchedBreeds=matched_names,
            warning=startup_warning,
        )
    except Exception as exc:
        logger.exception("AI provider error, using fallback: %s", exc)
        fallback_reply = fallback_provider.generate(payload.message.strip(), history_list, profile_dict)
        return ChatResponse(
            reply=fallback_reply,
            provider=fallback_provider.provider_name,
            model=fallback_provider.model_name,
            fallbackUsed=True,
            matchedBreeds=matched_names,
            warning=f"AI model lỗi ({exc}), đã chuyển sang dữ liệu tư vấn cục bộ.",
        )


@app.get("/", include_in_schema=False)
def root_redirect() -> RedirectResponse:
    """Redirect root URL to the main DogHub page."""
    return RedirectResponse(url="/page/index.html")


# Serve existing frontend folders directly when running backend
page_dir = PROJECT_ROOT / "page"
asset_dir = PROJECT_ROOT / "asset"
if page_dir.exists():
    app.mount("/page", StaticFiles(directory=str(page_dir), html=True), name="page")
if asset_dir.exists():
    app.mount("/asset", StaticFiles(directory=str(asset_dir)), name="asset")
