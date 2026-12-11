#!/usr/bin/env python3
"""Nightly extension for exact program/interface VPI observations on OSS tools.

Other tests use the unchanged generic runner. Keep historical raw verdict
codes and fingerprint this extension separately.
"""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import program_vpi_policy as policy
import run_icarus
import run_verilator
import suite_results


def digest():
    h = hashlib.sha256(Path(__file__).read_bytes())
    h.update(policy.digest().encode())
    return h.hexdigest()


def build_failure(result, phase):
    if result.returncode < 0:
        return "fail", policy.FAILURE + phase + " crashed"
    raw = result.stdout + "\n" + result.stderr
    if re.search(r"(?im)(?:fatal error|error):[^\n]*sv_vpi_user\.h[^\n]*(?:No such file|not found)", raw):
        return "unsupported", policy.UNAVAILABLE + "SV VPI header absent"
    if re.search(r"(?m)^%Error-UNSUPPORTED:", raw):
        return "unsupported", policy.UNAVAILABLE + "compiler reported unsupported construct"
    return "fail", policy.FAILURE + phase + " failed"


def normalize(module, stdout):
    if module is run_icarus:
        raw = "".join(l + "\n" for l in stdout.splitlines()
                      if not module.SEVERITY.match(l) and not module.VCD_BANNER.match(l))
    else:
        raw = "".join(l + "\n" for l in stdout.splitlines() if not module.BANNER.match(l))
    return subprocess.run([sys.executable, str(module.NORMALIZE)], input=raw,
                          capture_output=True, text=True, check=True).stdout


def run_probe(module, test, executable, seed=1):
    """Use the generic runner's compiler options and normalizer."""
    fields = suite_results.header(test)
    vpi = (test.parent / fields["vpi_c"].removeprefix("@")).resolve()
    top = suite_results.top_module(test)
    sources, include_dirs = suite_results.files(test)
    defs = suite_results.defines(test)
    phase = "setup"
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            if module is run_icarus:
                bindir = Path(executable) if executable else None
                def tool(name):
                    return str(bindir / name) if bindir else name
                phase = "VPI build"
                b = module.execute([tool("iverilog-vpi"), "--name=app", str(vpi)],
                                   module.VPI_BUILD_TIMEOUT, cwd=tmp)
                if b.returncode:
                    return build_failure(b, phase)
                phase = "HDL build"
                out = Path(tmp) / "a.vvp"
                b = module.execute([tool("iverilog"), "-g2012", "-gspecify", "-ginterconnect",
                                    *[f"-I{d}" for d in include_dirs],
                                    *[f"-D{d}" for d in defs],
                                    *(["-s", top] if top else []), "-o", str(out),
                                    *map(str, sources), str(test)], module.COMPILE_TIMEOUT)
                if b.returncode:
                    return build_failure(b, phase)
                command = [tool("vvp"), "-M", tmp, "-mapp", str(out), *suite_results.run_args(test)]
            else:
                phase = "HDL/VPI build"
                obj = Path(tmp) / "obj"
                b = module.execute([str(executable), "--binary", "--timing", "--coverage-user",
                                    "-Wno-fatal", "-Wno-lint", "-Wno-style",
                                    "--x-assign", "unique", "--x-initial", "unique",
                                    *[f"-I{d}" for d in include_dirs],
                                    *[f"-D{d}" for d in defs],
                                    *(["--top-module", top] if top else []), "-Mdir", str(obj),
                                    "--prefix", "Vt", *map(str, sources), str(test),
                                    "--vpi", "--public-flat-rw", str(vpi)], module.BUILD_TIMEOUT)
                if b.returncode:
                    return build_failure(b, phase)
                command = [str(obj / "Vt"), "+verilator+rand+reset+2",
                           f"+verilator+seed+{seed}", f"+verilator+error+limit+{module.ERROR_LIMIT}",
                           *suite_results.run_args(test)]
            phase = "simulation"
            result = subprocess.run(command, capture_output=True, text=True, errors="replace",
                                    cwd=tmp, timeout=module.RUN_TIMEOUT)
            return policy.result_for_probe(test, normalize(module, result.stdout), result.returncode,
                                           result.stdout + "\n" + result.stderr)
    except subprocess.TimeoutExpired:
        return "fail", policy.FAILURE + phase + " timed out"
    except (OSError, subprocess.CalledProcessError):
        return "fail", policy.FAILURE + phase + " invocation failed"


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0], add_help=False)
    p.add_argument("simulator", choices=("icarus", "verilator"))
    args, remaining = p.parse_known_args()
    module = run_icarus if args.simulator == "icarus" else run_verilator
    out_parser = argparse.ArgumentParser(add_help=False)
    out_parser.add_argument("--json", type=Path)
    opts, _ = out_parser.parse_known_args(remaining)
    extension_hash = digest()
    selected = set(policy.policy()) | policy.companions()
    original = module.run

    def run(test, executable, *more):
        if suite_results.test_id(test) not in selected:
            return original(test, executable, *more)
        seed = more[0] if module is run_verilator else 1
        status, reason = run_probe(module, test, executable, seed)
        # Historical codes remain as in the pinned-oracle runner; reason
        # distinguishes the exact observation, explicit unsupported or error.
        return status == "pass", reason

    module.run = run
    sys.argv = [sys.argv[0], *remaining]
    status = module.main()
    if opts.json:
        if digest() != extension_hash:
            opts.json.unlink(missing_ok=True)
            print("Program VPI runner changed; results discarded.", file=sys.stderr)
            return 2
        data = json.loads(opts.json.read_text(encoding="utf-8"))
        data.setdefault("configuration", {})["program_vpi_runner_sha256"] = extension_hash
        temporary = opts.json.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        temporary.replace(opts.json)
    return status


if __name__ == "__main__":
    sys.exit(main())
