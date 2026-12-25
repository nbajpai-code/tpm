"""Zero-dependency Critical Path Method (CPM) & PERT 3-Point Schedule Engine.

Computes:
- Expected PERT durations & standard deviations across program milestones
- Topological forward/backward pass (Early Start/Finish, Late Start/Finish, Slack)
- Critical path sequence, total project duration, and P90 schedule buffer
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Dict, List, Sequence, Tuple


@dataclass(frozen=True)
class ProgramTask:
    task_id: str
    optimistic_days: float
    likely_days: float
    pessimistic_days: float
    deps: Tuple[str, ...] = ()

    @property
    def expected_days(self) -> float:
        return (self.optimistic_days + 4.0 * self.likely_days + self.pessimistic_days) / 6.0

    @property
    def std_dev(self) -> float:
        return (self.pessimistic_days - self.optimistic_days) / 6.0


def compute_critical_path(tasks: Sequence[ProgramTask]) -> Dict[str, Any]:
    """Run PERT + CPM forward/backward passes and detect cyclic dependencies."""
    if not tasks:
        raise ValueError("tasks must not be empty")
    by_id = {t.task_id: t for t in tasks}
    in_deg = {t.task_id: 0 for t in tasks}
    adj: Dict[str, List[str]] = {t.task_id: [] for t in tasks}
    for t in tasks:
        for d in t.deps:
            if d not in by_id:
                raise ValueError(f"Task {t.task_id!r} references unknown dependency {d!r}")
            adj[d].append(t.task_id)
            in_deg[t.task_id] += 1

    queue = [tid for tid, deg in in_deg.items() if deg == 0]
    order: List[str] = []
    while queue:
        u = queue.pop(0)
        order.append(u)
        for v in adj[u]:
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.append(v)
    if len(order) != len(tasks):
        raise ValueError("Dependency cycle detected in program schedule")

    es: Dict[str, float] = {}
    ef: Dict[str, float] = {}
    for tid in order:
        t = by_id[tid]
        es[tid] = max((ef[d] for d in t.deps), default=0.0)
        ef[tid] = es[tid] + t.expected_days

    total_duration = max(ef.values())
    ls: Dict[str, float] = {}
    lf: Dict[str, float] = {}
    for tid in reversed(order):
        t = by_id[tid]
        lf[tid] = min((ls[v] for v in adj[tid]), default=total_duration)
        ls[tid] = lf[tid] - t.expected_days

    critical_path = [tid for tid in order if abs(ls[tid] - es[tid]) < 1e-6]
    cp_variance = sum(by_id[tid].std_dev ** 2 for tid in critical_path)
    p90_duration = total_duration + 1.2816 * math.sqrt(cp_variance)

    return {
        "task_count": len(tasks),
        "expected_duration_days": round(total_duration, 2),
        "p90_duration_days": round(p90_duration, 2),
        "critical_path": critical_path,
        "schedule": {
            tid: {
                "es": round(es[tid], 2),
                "ef": round(ef[tid], 2),
                "ls": round(ls[tid], 2),
                "lf": round(lf[tid], 2),
                "slack": round(ls[tid] - es[tid], 2),
            }
            for tid in order
        },
    }


def sample_launch_program() -> List[ProgramTask]:
    return [
        ProgramTask("RFC", 3, 5, 8),
        ProgramTask("Backend", 8, 12, 18, ("RFC",)),
        ProgramTask("UI", 5, 7, 10, ("RFC",)),
        ProgramTask("SecurityAudit", 4, 6, 10, ("Backend",)),
        ProgramTask("GA_Launch", 2, 3, 5, ("SecurityAudit", "UI")),
    ]
