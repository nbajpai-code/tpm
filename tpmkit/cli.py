"""Command-line interface for tpmkit (CPM/PERT scheduler & RAID launch scorer)."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from tpmkit import __version__
from tpmkit.raid import evaluate_raid_readiness, sample_raid_log
from tpmkit.scheduler import compute_critical_path, sample_launch_program


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tpmkit-cli", description="Technical Program Management CPM/PERT & RAID CLI")
    parser.add_argument("--version", action="version", version=f"tpmkit-cli {__version__}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("cpm", help="Run sample PERT/CPM critical path schedule")
    sub.add_parser("raid", help="Run sample RAID Go/No-Go readiness evaluation")

    args = parser.parse_args(argv)
    if args.command == "cpm":
        result = compute_critical_path(sample_launch_program())
    elif args.command == "raid":
        result = evaluate_raid_readiness(sample_raid_log())
    else:
        parser.print_help()
        return 0
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
