"""Mock CISO Assistant REST client."""
from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class CisoAssistantClient:
    """Simulates asset, risk, control, and compliance updates against CISO Assistant."""

    def __init__(self, base_url: str, token: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.token = token

    def create_asset(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._mock_post("/assets", payload)

    def create_risk(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._mock_post("/risks", payload)

    def create_control(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._mock_post("/controls", payload)

    def update_compliance(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._mock_post("/compliance", payload)

    def _mock_post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        logger.info("Mock POST %s%s", self.base_url, path)
        return {
            "endpoint": f"{self.base_url}{path}",
            "status": "simulated",
            "payload": payload,
        }
