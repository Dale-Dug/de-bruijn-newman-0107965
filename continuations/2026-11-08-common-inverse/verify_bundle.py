#!/usr/bin/env python3
"""Verify hashes and replay the new finite consumers in an isolated copy.

This is a finite algebra/accounting verifier, not a proof of the remaining
analytic inequality or Lambda < 0.1. It leaves the archived bundle unchanged.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent


def semantic_receipt(value: dict) -> dict:
    result = dict(value)
    result.pop("executed_at_utc", None)
    return result


def run_checked(command: list[str], cwd: Path) -> str:
    environment = os.environ.copy()
    environment["PYTHONOPTIMIZE"] = "0"
    environment["PYTHONHASHSEED"] = "0"
    completed = subprocess.run(
        command, cwd=cwd, env=environment, capture_output=True,
        text=True, timeout=60, check=False,
    )
    if completed.returncode:
        raise RuntimeError(
            f"Consumer failed ({completed.returncode}): {command[2]}\n"
            f"{completed.stdout}\n{completed.stderr}"
        )
    return completed.stdout


def main() -> None:
    expected = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text().splitlines():
        digest, relative = line.split("  ", 1)
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError(f"Manifest path leaves bundle: {relative}")
        if relative in expected:
            raise ValueError(f"Duplicate manifest path: {relative}")
        expected[relative] = digest
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != digest:
            raise ValueError(f"Hash mismatch: {relative}")
    actual_paths = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*") if path.is_file()
        and path.name != "SHA256SUMS.txt"
    }
    if actual_paths != set(expected):
        raise ValueError(
            f"Manifest membership mismatch: extra={sorted(actual_paths-set(expected))}; "
            f"missing={sorted(set(expected)-actual_paths)}"
        )
    with tempfile.TemporaryDirectory(prefix="raymond-common-inverse-replay-") as temp:
        replay = Path(temp)
        for name in ("check_common_inverse_algebra.py", "continuation_accounting.py"):
            shutil.copy2(ROOT / name, replay / name)
        (replay / "retained_inputs").mkdir()
        for name in ("Attack_27_32_20261103.tex", "REVISED_PROBE_CONDITIONAL_THEOREM.md"):
            shutil.copy2(ROOT / "retained_inputs" / name, replay / "retained_inputs" / name)
        run_checked([sys.executable, "-B", "check_common_inverse_algebra.py"], replay)
        run_checked([
            sys.executable, "-B", "continuation_accounting.py",
            "--source-root", str(replay),
            "--heat-source", str(replay / "retained_inputs/REVISED_PROBE_CONDITIONAL_THEOREM.md"),
            "--scalar-source", str(replay / "retained_inputs/Attack_27_32_20261103.tex"),
            "--output", str(replay / "continuation_accounting_receipt.json"),
        ], replay)
        for name in ("common_inverse_algebra_receipt.json", "continuation_accounting_receipt.json"):
            retained = json.loads((ROOT / "receipts" / name).read_text())
            produced = json.loads((replay / name).read_text())
            if semantic_receipt(retained) != semantic_receipt(produced):
                raise ValueError(f"Replayed receipt differs from packaged receipt: {name}")
        algebra = json.loads((replay / "common_inverse_algebra_receipt.json").read_text())
        accounting = json.loads((replay / "continuation_accounting_receipt.json").read_text())
    print(json.dumps({
        "status": "PASS_MANIFEST_AND_ISOLATED_FINITE_REPLAY",
        "manifest_files_verified": len(expected),
        "algebra_status": algebra["status"],
        "annular_ideals_checked_per_inverse": algebra["all_ideal_annular_reconstruction"]["annulus_800_1599_ideals"],
        "nonsquarefree_annular_ideals": algebra["all_ideal_annular_reconstruction"]["annulus_800_1599_nonsquarefree"],
        "exact_accounting_checks": accounting["check_count"],
        "receipts_match_after_excluding_execution_timestamps": True,
        "archived_bundle_modified": False,
        "large_label_bound_proved": False,
        "new_zero_free_half_plane_proved": False,
        "lambda_below_one_tenth_proved": False,
    }, indent=2))


if __name__ == "__main__":
    main()
