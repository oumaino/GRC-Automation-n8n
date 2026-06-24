"""Dashboard data aggregation for Grafana-style panels."""
from __future__ import annotations

from typing import Any


class DashboardGenerator:
    """Aggregates high-level GRC KPIs."""

    def kpis(
        self,
        assets: list[dict[str, Any]],
        risks: list[dict[str, Any]],
        controls: list[dict[str, Any]],
    ) -> dict[str, int]:
        return {
            "assets": len(assets),
            "critical_assets": sum(asset["criticality"] == "Critical" for asset in assets),
            "open_risks": len(risks),
            "implemented_controls": sum(
                control["status"] == "Implemented" for control in controls
            ),
        }
