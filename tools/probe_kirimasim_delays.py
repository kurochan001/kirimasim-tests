#!/usr/bin/env python3
# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Isolate the port connection, callback phase and enable flag in #189 and #190.

Run with --kirimasim PATH. The connected controls and both port index
checks must match. Print differences in the other delay configurations without
treating a simulator limitation as an expected result. Never write these diagnostics to suite evidence.
"""
import argparse
import difflib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import run_kirimasim as runner

INPUT = runner.ROOT / "tests/ch37/test_vpi_indexed_ports_and_input_delays.sv"
LAYOUT = runner.ROOT / "tests/ch38/test_vpi_put_delays_layout_flags.sv"


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"fixture changed, expected one occurrence of {old!r}")
    return source.replace(old, new)


def variants(test):
    design = test.read_text()
    app = test.with_suffix(".c").read_text()
    if test == INPUT:
        yield "connected input", design, app, True
        direct = replace_once(design, "  wire source = drive;\n", "")
        direct = replace_once(direct, ", source, source,", ", drive, drive,")
        yield "variable directly connected", direct, app, True
        early = replace_once(app, "cbStartOfSimulation", "cbEndOfCompile")
        yield "write at end of compile", design, early, True
        yield "delay writes disabled", design, app, False
    else:
        yield "connected output", design, app, False
        # Keep the paths, stimulus and VPI application identical. Remove the
        # parent and look up the original top-level output variable.
        wrapper = (f"endmodule\n\nmodule {test.stem};\n  logic a = 0, b = 1;\n"
                   "  wire y;\n  layout_paths dut(a, b, y);\n")
        top = replace_once(design, wrapper, "")
        top = replace_once(top, "module layout_paths (", f"module {test.stem} (")
        yield "unconnected top output", top, replace_once(app, test.stem + ".dut", test.stem), False


def indices(output):
    return [line for line in output.splitlines() if line.startswith(("single high=", "multi high="))]


def probe(exe, include, test, label, design, app, enabled):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / test.name
        path.write_text(design)
        path.with_suffix(".c").write_text(app)
        libs, why = runner.c_libraries(path, include, tmp)
        if why:
            raise RuntimeError(why)
        flags = ["--vpi-delays"] if enabled else []
        result = subprocess.run([exe, *flags, *libs, f"--top={test.stem}", str(path)],
                                cwd=tmp, text=True, capture_output=True, timeout=runner.RUN_TIMEOUT)
        if result.returncode:
            raise RuntimeError(f"{label} exited with {result.returncode}\n{result.stderr}")
        got = subprocess.run([sys.executable, str(runner.NORMALIZE)], input=result.stdout,
                             text=True, capture_output=True, check=True).stdout
        want = runner.expected_output(test)
        if test == INPUT:
            # A rejected delay write must never mask a bad port lookup.
            if len(indices(want)) != 2 or indices(got) != indices(want):
                raise RuntimeError(f"{label} failed port indexing: {indices(got)}")
            print(label, "port indices match")
        print(label, "delays match" if got == want else "delays differ")
        for line in difflib.unified_diff(want.splitlines(), got.splitlines(), n=0, lineterm=""):
            if line.startswith(("+", "-")) and not line.startswith(("+++", "---")):
                print(" ", line)
        return got == want


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kirimasim", default="kirimasim")
    parser.add_argument("--include", type=Path)
    args = parser.parse_args()
    exe = shutil.which(args.kirimasim)
    if not exe:
        parser.error("kirimasim executable not found")
    exe = str(Path(exe).resolve())
    include = args.include.resolve() if args.include else runner.c_headers(exe)
    ok = True
    for test in (INPUT, LAYOUT):
        configurations = variants(test)
        control = next(configurations)
        if not probe(exe, include, test, *control):
            ok = False
        for variant in configurations:
            probe(exe, include, test, *variant)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
