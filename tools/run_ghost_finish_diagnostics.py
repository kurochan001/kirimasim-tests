#!/usr/bin/env python3
"""Compare level-one and level-two $finish with generic exit output suppressed."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile

import suite_results


CHECKER = "tools/run_ghost_finish_diagnostics.py"
PROFILE = "ghost-finish-diagnostic-control"
CASE = "ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu"
CASES = {CASE: suite_results.ROOT / "tests" / f"{CASE}.sv"}
STATISTICS = {
    "memory": re.compile(
        r"(?im)^(?=[^\n]*\d)[^\n]*(?:\b(?:memory|allocated|RSS|heap)\b|"
        r"\b\d+(?:\.\d+)?\s*(?:[KMGT]i?B|bytes?)\b)"),
    "CPU time": re.compile(r"(?im)^(?=[^\n]*\d)[^\n]*\b(?:CPU|processor)\b"),
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checker_digest() -> str:
    return digest(suite_results.ROOT / CHECKER)


def judge(fixture: Path, level_one: subprocess.CompletedProcess[str],
          level_two: subprocess.CompletedProcess[str]) -> tuple[str, str]:
    expected = suite_results.expected_output(fixture)
    for level, result in ((1, level_one), (2, level_two)):
        if result.returncode != 0:
            return "fail", f"level {level} exit code {result.returncode}, expected 0"
        if expected is None or "\n" + expected not in "\n" + result.stdout:
            return "fail", f"level {level} did not reach the finish statement"
        diagnostic = result.stdout + "\n" + result.stderr
        if suite_results.judge_run(fixture, result.returncode, diagnostic):
            return "fail", f"level {level} did not report simulation time and location"
        for statistic, pattern in STATISTICS.items():
            present = bool(pattern.search(diagnostic))
            if level == 1 and present:
                return "fail", f"the level-one control reported {statistic}"
            if level == 2 and not present:
                return "fail", f"the level-two diagnostic is missing {statistic}"
    return "pass", ""


def run(simulator: Path, fixture: Path) -> tuple[str, str]:
    with tempfile.TemporaryDirectory() as directory:
        command = [str(simulator), "--lrm-strict", "--quiet-all", str(fixture)]
        try:
            level_one = subprocess.run([*command, "+finish_level_one"], cwd=directory,
                                       capture_output=True, text=True, errors="replace", timeout=60)
            level_two = subprocess.run(command, cwd=directory, capture_output=True, text=True,
                                       errors="replace", timeout=60)
        except subprocess.TimeoutExpired:
            return "fail", "finish diagnostic run timed out"
        except OSError:
            return "fail", "could not start the simulator"
    return judge(fixture, level_one, level_two)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simulator", required=True, type=Path, help="private Ghost executable")
    parser.add_argument("--json", required=True, type=Path, help="write public results to this file")
    args = parser.parse_args()
    simulator = args.simulator.resolve()
    if not simulator.is_file() or not os.access(simulator, os.X_OK):
        parser.error("Ghost executable is unavailable")
    binary_hash, checker_hash = digest(simulator), checker_digest()
    runner_hash = suite_results.runner_digest("ghost")
    tests = list(CASES.values())
    inputs = suite_results.fingerprints(tests)

    status, reason = run(simulator, CASES[CASE])
    if (digest(simulator) != binary_hash or checker_digest() != checker_hash
            or suite_results.fingerprints(tests) != inputs):
        parser.exit(2, "Ghost, the checker or the simulation inputs changed during execution.\n")
    suite_results.write(args.json, "ghost", "Ghost", f"private build {binary_hash[:12]}",
                        {CASE: (status, reason)}, inputs=inputs, runner_sha256=runner_hash,
                        configuration={"evidence_profile": PROFILE, "checker_sha256": checker_hash,
                                       "binary_sha256": binary_hash})
    print(status + (f": {reason}" if reason else ""))
    return int(status != "pass")


if __name__ == "__main__":
    raise SystemExit(main())
