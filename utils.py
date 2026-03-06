from __future__ import annotations

import json
import os
from typing import Any, Dict

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError


ALLOWED_CATEGORIES = {
    "phishing",
    "lottery",
    "investment",
    "impersonation",
    "romance",
    "unknown",
}


class GeminiResponse(BaseModel):
    red_flags: list[str]
    scam_probability: int = Field(ge=0, le=100)
    scam_category: str
    explanation: str
    safe_response: str


def load_environment() -> None:
    load_dotenv()


def get_api_key() -> str:
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY not found in environment.")
    return key


def safe_parse_json(text: str) -> Dict[str, Any]:
    try:
        parsed = json.loads(text)
        if not isinstance(parsed, dict):
            raise ValueError("JSON is not an object.")
        return parsed
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}") from e


def validate_gemini(data: Dict[str, Any]) -> GeminiResponse:
    try:
        model = GeminiResponse(**data)
    except ValidationError as e:
        raise ValueError(f"Invalid Gemini schema: {e}") from e

    if model.scam_category not in ALLOWED_CATEGORIES:
        model.scam_category = "unknown"

    return model


def normalize_score(score: float) -> int:
    score = max(0.0, min(100.0, score))
    return int(round(score))