'''from __future__ import annotations

from typing import Dict

from scam_rules import ScamRuleEngine
from gemini_engine import GeminiEngine
from utils import normalize_score


class ScamScorer:
    """
    Hybrid scam detection engine.
    Combines rule-based detection with Gemini reasoning.
    """

    def __init__(self) -> None:
        self.rule_engine = ScamRuleEngine()
        self.gemini_engine = GeminiEngine()

    def analyze(self, message: str) -> Dict:
        """
        Analyze message using hybrid fusion logic.
        """

        # Rule-based analysis
        rule_result = self.rule_engine.analyze(message)

        # Try Gemini analysis
        try:
            gemini_result = self.gemini_engine.analyze(message)
        except Exception:
            # Fallback if Gemini fails
            return self._fallback(rule_result)

        # Fusion scoring
        final_score = normalize_score(
            (0.6 * gemini_result["score"]) +
            (0.4 * rule_result.score)
        )

        # Merge flags
        combined_flags = list(
            set(rule_result.flags + gemini_result["flags"])
        )

        # Resolve category
        if gemini_result["score"] >= rule_result.score:
            final_category = gemini_result["category"]
        else:
            final_category = rule_result.category or "unknown"

        return {
            "red_flags": combined_flags,
            "scam_probability": final_score,
            "scam_category": final_category,
            "explanation": gemini_result["explanation"],
            "safe_response": gemini_result["safe_response"],
        }

    def _fallback(self, rule_result):
        """
        Fallback response if Gemini fails.
        """
        return {
            "red_flags": rule_result.flags,
            "scam_probability": rule_result.score,
            "scam_category": rule_result.category or "unknown",
            "explanation": "This message contains suspicious scam indicators.",
            "safe_response": "Do not respond. Verify with official sources.",
        }
    '''

from scam_rules import ScamRuleEngine
from bert_engine import BERTScamDetector
from utils import normalize_score


class ScamScorer:

    def __init__(self):
        self.rule_engine = ScamRuleEngine()
        self.bert_engine = BERTScamDetector()

    def analyze(self, message):

        rule_result = self.rule_engine.analyze(message)
        bert_result = self.bert_engine.analyze(message)

        rule_score = rule_result.score
        bert_score = bert_result["score"]

        final_score = normalize_score(
            (0.6 * bert_score) + (0.4 * rule_score)
        )

        combined_flags = list(set(
            rule_result.flags + bert_result["flags"]
        ))

        return {
            "red_flags": combined_flags,
            "scam_probability": final_score,
            "scam_category": bert_result["category"],
            "explanation": bert_result["explanation"],
            "safe_response": bert_result["safe_response"]
        }