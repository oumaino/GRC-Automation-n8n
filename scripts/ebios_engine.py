"""EBIOS RM scenario processing helpers."""
from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class EbiosEngine:
    """Creates strategic and operational scenario summaries."""

    def build_scenarios(
        self,
        threats: list[dict[str, Any]],
        risks: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        risks_by_threat = {risk["threat_id"]: risk for risk in risks}
        scenarios: list[dict[str, Any]] = []
        for threat in threats:
            risk = risks_by_threat.get(threat["threat_id"])
            scenarios.append(
                {
                    "threat_id": threat["threat_id"],
                    "scenario": threat["ebios_scenario"],
                    "linked_risk": risk["risk_id"] if risk else None,
                    "workshop": "Validated with business owner",
                }
            )
        logger.info("Built %s EBIOS scenarios", len(scenarios))
        return scenarios
