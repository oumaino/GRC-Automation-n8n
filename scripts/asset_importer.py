"""Asset import utilities for JSON, CMDB, and future enterprise connectors."""
from __future__ import annotations

from dataclasses import asdict, dataclass
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass(slots=True)
class Asset:
    """Normalized business or technical asset."""

    asset_id: str
    name: str
    type: str
    owner: str
    criticality: str


class AssetImporter:
    """Normalizes enterprise assets into a GRC-ready inventory."""

    def load_from_json(self, path: Path) -> list[Asset]:
        logger.info("Loading assets from %s", path)
        records = json.loads(path.read_text(encoding="utf-8"))
        return [
            Asset(
                asset_id=record["asset_id"],
                name=record["name"],
                type=record["type"],
                owner=record["owner"],
                criticality=record["criticality"],
            )
            for record in records
        ]

    def enrich_with_ownership(self, assets: list[Asset]) -> list[dict[str, str]]:
        logger.info("Enriching %s assets with ownership metadata", len(assets))
        return [{**asdict(asset), "raci": "Accountable owner assigned"} for asset in assets]
