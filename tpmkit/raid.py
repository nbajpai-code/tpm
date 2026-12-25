"""Zero-dependency RAID Log (Risks, Assumptions, Issues, Dependencies) Launch Scorer."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Sequence


@dataclass(frozen=True)
class RaidItem:
    item_id: str
    kind: str  # RISK | ASSUMPTION | ISSUE | DEPENDENCY
    summary: str
    probability: int  # 1..5
    impact: int  # 1..5
    mitigated: bool = False


def evaluate_raid_readiness(items: Sequence[RaidItem]) -> Dict[str, Any]:
    """Score a RAID log into a Go/No-Go launch readiness report with SHA-256 sign-off."""
    blockers: List[Dict[str, Any]] = []
    penalty = 0.0
    enriched: List[Dict[str, Any]] = []

    for item in items:
        if not (1 <= item.probability <= 5) or not (1 <= item.impact <= 5):
            raise ValueError("probability and impact must be integers in 1..5")
        exposure = item.probability * item.impact
        effective = exposure * (0.25 if item.mitigated else 1.0)
        is_blocker = (not item.mitigated) and exposure >= 15
        if is_blocker:
            blockers.append({"item_id": item.item_id, "kind": item.kind, "exposure": exposure, "summary": item.summary})
        penalty += effective * 1.5
        enriched.append({**asdict(item), "exposure": exposure, "effective_exposure": round(effective, 2), "launch_blocker": is_blocker})

    readiness = max(0.0, round(100.0 - penalty, 2))
    verdict = "NO_GO" if blockers or readiness < 60.0 else ("CONDITIONAL_GO" if readiness < 80.0 else "GO")
    core = {
        "total_items": len(items),
        "blocker_count": len(blockers),
        "readiness_score": readiness,
        "launch_verdict": verdict,
        "blockers": blockers,
        "items": enriched,
    }
    canonical = json.dumps(core, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {**core, "attestation_sha256": hashlib.sha256(canonical).hexdigest()}


def sample_raid_log() -> List[RaidItem]:
    return [
        RaidItem("R-01", "RISK", "Third-party SSO latency spike", 3, 4, mitigated=True),
        RaidItem("D-01", "DEPENDENCY", "Data privacy sign-off", 2, 4, mitigated=True),
        RaidItem("I-01", "ISSUE", "Staging load-test quota pending", 2, 3, mitigated=False),
    ]
