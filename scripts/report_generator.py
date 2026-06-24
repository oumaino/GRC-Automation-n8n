"""RSSI and executive report generation."""
from __future__ import annotations

from datetime import date
from typing import Any


class ReportGenerator:
    """Creates concise management summaries from GRC datasets."""

    def weekly_rssi_report(
        self,
        risks: list[dict[str, Any]],
        vulnerabilities: list[dict[str, Any]],
    ) -> dict[str, Any]:
        critical_vulnerabilities = [
            vulnerability
            for vulnerability in vulnerabilities
            if vulnerability["severity"] == "Critical"
        ]
        high_risks = [risk for risk in risks if risk.get("inherent_score", 0) >= 12]
        return {
            "report_date": date.today().isoformat(),
            "critical_vulnerabilities": len(critical_vulnerabilities),
            "high_or_critical_risks": len(high_risks),
            "message": "Prioritize exposed services and identity controls.",
        }
