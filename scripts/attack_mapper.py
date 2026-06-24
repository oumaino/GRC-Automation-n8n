"""MITRE ATT&CK mapping for vulnerability and incident records."""
from __future__ import annotations

from collections import Counter
import logging
from typing import Any

logger = logging.getLogger(__name__)

TECHNIQUE_NAMES = {
    "T1190": "Exploit Public-Facing Application",
    "T1059": "Command and Scripting Interpreter",
    "T1003": "OS Credential Dumping",
    "T1558": "Steal or Forge Kerberos Tickets",
    "T1068": "Exploitation for Privilege Escalation",
}


class AttackMapper:
    """Generates coverage reports by ATT&CK technique."""

    def coverage(self, vulnerabilities: list[dict[str, Any]]) -> list[dict[str, Any]]:
        counts = Counter(
            technique
            for vulnerability in vulnerabilities
            for technique in vulnerability.get("attack_techniques", [])
        )
        report = [
            {
                "technique_id": technique,
                "name": TECHNIQUE_NAMES.get(technique, "Unknown"),
                "mapped_findings": count,
            }
            for technique, count in counts.items()
        ]
        logger.info("Generated ATT&CK coverage for %s techniques", len(report))
        return report
