from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Optional

from utils import normalize_score


@dataclass
class RuleResult:
    score: int
    flags: List[str]
    category: Optional[str]


class ScamRuleEngine:

    def analyze(self, message: str) -> RuleResult:
        text = message.lower()

        score = 0
        flags: List[str] = []
        category_scores: dict[str, int] = {}

        def add(points: int, flag: str, cat: Optional[str]):
            nonlocal score
            score += points
            flags.append(flag)
            if cat:
                category_scores[cat] = category_scores.get(cat, 0) + points

        if any(w in text for w in ["urgent", "act now", "immediately"]):
            add(15, "urgent language", None)

        if any(w in text for w in ["lottery", "winner", "prize"]):
            add(20, "lottery winnings claim", "lottery")

        if any(w in text for w in ["otp", "verify account", "bank details"]):
            add(25, "bank verification request", "phishing")

        if re.search(r"http[s]?://", text):
            add(10, "suspicious link", "phishing")

        normalized = normalize_score(score)
        category = max(category_scores, key=category_scores.get) if category_scores else None

        return RuleResult(normalized, flags, category)