"""Tests for RAID log risk scorer and Go/No-Go readiness engine."""

from __future__ import annotations

import pytest

from tpmkit.raid import RaidItem, evaluate_raid_readiness, sample_raid_log


def test_mitigated_raid_reaches_go() -> None:
    report = evaluate_raid_readiness(sample_raid_log())
    assert report["launch_verdict"] == "GO"
    assert report["blocker_count"] == 0
    assert len(report["attestation_sha256"]) == 64


def test_unmitigated_high_exposure_triggers_no_go() -> None:
    report = evaluate_raid_readiness([RaidItem("R-99", "RISK", "Unpatched zero-day", 4, 5, mitigated=False)])
    assert report["launch_verdict"] == "NO_GO"
    assert report["blocker_count"] == 1

    with pytest.raises(ValueError):
        evaluate_raid_readiness([RaidItem("X", "RISK", "bad", 6, 1)])
