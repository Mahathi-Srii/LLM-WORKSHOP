from __future__ import annotations

from typing import Dict

from google import genai
from google.genai.types import GenerateContentConfig

from utils import (
    load_environment,
    get_api_key,
    safe_parse_json,
    validate_gemini,
    normalize_score,
)


class GeminiEngine:

    def __init__(self) -> None:
        load_environment()
        self.client = genai.Client(api_key=get_api_key())

    def analyze(self, message: str) -> Dict:
        prompt = f"""
Analyze this message for scam risk.

Message:
\"\"\"{message}\"\"\"

Return ONLY valid JSON:

{{
  "red_flags": ["string"],
  "scam_probability": 0-100,
  "scam_category": "phishing | lottery | investment | impersonation | romance | unknown",
  "explanation": "simple explanation",
  "safe_response": "clear advice"
}}
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=GenerateContentConfig(
                temperature=0.2,
                response_mime_type="application/json",
            ),
        )

        raw = response.text.strip().replace("```json", "").replace("```", "")
        parsed = safe_parse_json(raw)
        validated = validate_gemini(parsed)

        return {
            "score": normalize_score(validated.scam_probability),
            "flags": validated.red_flags,
            "category": validated.scam_category,
            "explanation": validated.explanation,
            "safe_response": validated.safe_response,
        }
    