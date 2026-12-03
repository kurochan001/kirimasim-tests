#!/usr/bin/env python3
"""Check SDF overrides only after the configuration changes the annotated delays."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import run_ghost


FIXTURE = (Path(__file__).resolve().parent / "fixtures" / "sdf_config"
           / "test_sdf_task_arguments_override_configuration_scaling.sv")


def judge(output: str, expected: str) -> tuple[str, str]:
    observed = output.splitlines()
    expected_control, *expected_overrides = expected.splitlines()
    if not observed or not observed[0].startswith("default=5 "):
        return "fail", "the unconfigured annotation control differs"
    control, *overrides = observed
    if control != expected_control:
        return "unsupported", "the reference configuration syntax did not produce the configured delays"
    if overrides != expected_overrides:
        return "fail", "explicit scale-factor or scale-type override differs"
    return "pass", ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simulator", required=True)
    parser.add_argument("--profile", type=Path, required=True)
    args = parser.parse_args()
    simulator = shutil.which(args.simulator)
    if simulator is None:
        parser.error("the reference simulator is unavailable")
    simulator = str(Path(simulator).resolve())
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    try:
        with tempfile.TemporaryDirectory() as work:
            result = subprocess.run(
                [simulator, *profile["arguments"], str(FIXTURE)],
                cwd=work, env={**os.environ, **profile["environment"]},
                capture_output=True, text=True, errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        parser.exit(1, "fail: the simulator could not run the reference input\n")
    if result.returncode:
        parser.exit(1, "fail: the reference simulation did not complete\n")
    output = run_ghost.normalize(result.stdout, profile)
    status, reason = judge(output, FIXTURE.with_suffix(".expected").read_text(encoding="utf-8"))
    print(f"{status}: {reason}" if reason else status)
    return int(status == "fail")


if __name__ == "__main__":
    raise SystemExit(main())
