"""Risk scoring engine based on Impact x Likelihood."""
from __future__ import annotations

from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RiskResult:
    """Calculated risk score and management response."""

    impact: int
    likelihood: int
    score: int
    rating: str
    treatment_priority: str

    def model_dump(self) -> dict[str, int | str]:
        return self.__dict__.copy()


class RiskEngine:
    """Calculates risk ratings and renders a 5x5 risk matrix."""

    def calculate(self, impact: int, likelihood: int) -> RiskResult:
        if not 1 <= impact <= 5 or not 1 <= likelihood <= 5:
            raise ValueError("Impact and likelihood must be between 1 and 5")
        score = impact * likelihood
        rating = self._rating(score)
        logger.info("Calculated risk score=%s rating=%s", score, rating)
        return RiskResult(impact, likelihood, score, rating, self._priority(rating))

    def matrix(self) -> list[list[str]]:
        return [
            [self._rating(impact * likelihood) for impact in range(1, 6)]
            for likelihood in range(5, 0, -1)
        ]

    @staticmethod
    def _rating(score: int) -> str:
        if score >= 20:
            return "Critical"
        if score >= 12:
            return "High"
        if score >= 6:
            return "Medium"
        return "Low"

    @staticmethod
    def _priority(rating: str) -> str:
        priorities = {
            "Critical": "Immediate executive review",
            "High": "Treatment plan required",
            "Medium": "Monitor and reduce",
            "Low": "Accept or monitor",
        }
        return priorities[rating]
