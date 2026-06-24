"""Compliance mapping between controls, risks, and assets."""
from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class ControlMapper:
    """Builds traceability across ISO 27001, NIST CSF, EBIOS RM, assets, and risks."""

    def map_controls_to_risks(
        self,
        controls: list[dict[str, Any]],
        risks: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        control_index = {control["control_id"]: control for control in controls}
        mappings: list[dict[str, Any]] = []
        for risk in risks:
            for control_id in risk.get("linked_controls", []):
                control = control_index.get(control_id)
                if control:
                    mappings.append(
                        {
                            "risk_id": risk["risk_id"],
                            "asset_id": risk["asset_id"],
                            "control_id": control_id,
                            "framework": control["framework"],
                            "status": control["status"],
                        }
                    )
        logger.info("Generated %s control mappings", len(mappings))
        return mappings
