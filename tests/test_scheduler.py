"""Tests for CPM/PERT program schedule engine."""

from __future__ import annotations

import pytest

from tpmkit.scheduler import ProgramTask, compute_critical_path, sample_launch_program


def test_critical_path_identifies_bottleneck_and_slack() -> None:
    res = compute_critical_path(sample_launch_program())
    assert res["critical_path"] == ["RFC", "Backend", "SecurityAudit", "GA_Launch"]
    assert res["schedule"]["UI"]["slack"] > 0
    assert res["p90_duration_days"] > res["expected_duration_days"]


def test_cycle_detection_raises() -> None:
    with pytest.raises(ValueError):
        compute_critical_path([ProgramTask("A", 1, 2, 3, ("B",)), ProgramTask("B", 1, 2, 3, ("A",))])
