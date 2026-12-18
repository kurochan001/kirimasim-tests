#!/usr/bin/env python3
"""Check kirimasim's rejection of nested PATHPULSE after a legal waveform control."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import run_kirimasim
import suite_results


CONTROL = suite_results.ROOT / "tests/ch32/test_sdf_pathpulse_delay_placement.sv"
# This is kirimasim's input-error contract, not a portable SDF diagnostic.
DIAGNOSTIC = re.compile(r"(?m)^nested_pathpulse\.sdf:3:(?:\d+:)? error: "
                        r"(?:expected a delay definition|(?:invalid|unexpected|illegal).*PATHPULSE)")


def check(executable):
    status, reason = run_kirimasim.run(CONTROL, executable)
    if status != "pass":
        return f"legal PATHPULSE control: {status} {reason}"
    with tempfile.TemporaryDirectory() as tmp:
        try:
            probe = subprocess.run([executable, str(CONTROL), "+nested_pathpulse"], cwd=tmp,
                                   capture_output=True, text=True, timeout=run_kirimasim.RUN_TIMEOUT)
        except subprocess.TimeoutExpired:
            return "nested PATHPULSE timed out"
    if probe.returncode != 2 or probe.stdout.strip() or not DIAGNOSTIC.search(probe.stderr):
        return f"expected a nested PATHPULSE input error before annotation returned (exit {probe.returncode})"
    return ""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kirimasim", default="kirimasim")
    args = parser.parse_args()
    exe = shutil.which(args.kirimasim)
    if not exe:
        parser.error("cannot find kirimasim")
    failure = check(str(Path(exe).resolve()))
    if failure:
        parser.exit(1, failure + "\n")
    print("PASS: legal pulse waveform and rejection of nested PATHPULSE")
