#!/usr/bin/env python3
"""Measure two interpretation observations and two independent normative probes.

Run within each Nightly simulator job, using the same executable/profile as
the primary result. A separate, hash-bound receipt avoids invalidating old
generic-runner evidence or adding unreviewed requirement mappings.
"""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import program_vpi_scope as scope
import suite_results
import run_ghost
import run_icarus
import run_kirimasim
import run_verilator
import run_xezim

# Only explicit unsupported diagnostics establish a capability gap. Ordinary
# syntax errors, arbitrary C build errors, crashes and timeouts remain failures.
MISSING_HEADER = re.compile(r"(?i)sv_vpi_user\.h[^\n]*(?:no such file|file not found)|(?:no such file|file not found)[^\n]*sv_vpi_user\.h")
EXPLICIT_UNSUPPORTED = re.compile(r"(?im)(?:^%Error-UNSUPPORTED:|\bsorry:\s[^\n]*\bnot (?:yet )?supported\b)")


def failure(result, stage):
    if result.returncode < 0:
        return {"status": "fail", "reason": stage + " crashed"}
    messages = result.stdout + "\n" + result.stderr
    if stage == "VPI build" and MISSING_HEADER.search(messages):
        return {"status": "unsupported", "reason": "VPI header unavailable"}
    if stage == "compile" and EXPLICIT_UNSUPPORTED.search(messages):
        return {"status": "unsupported", "reason": "explicit unsupported compile diagnostic"}
    return {"status": "fail", "reason": stage + " failed"}


def execute(command, directory, env=None, timeout=90):
    return subprocess.run(list(map(str, command)), cwd=directory, env=env,
                          capture_output=True, text=True, errors="replace", timeout=timeout)


def normalized(raw):
    return subprocess.run([sys.executable, str(scope.ROOT / "tools/normalize_output.py")],
                          input=raw, capture_output=True, text=True, check=True).stdout


def run_case(case, args, profile, interpreted):
    test = scope.fixture(case)
    source = (test.parent / suite_results.header(test)["vpi_c"].removeprefix("@")).resolve()
    top = suite_results.top_module(test)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        try:
            if args.simulator == "icarus":
                build = run_icarus.execute([str(args.bin / "iverilog-vpi"), "--name=app", str(source)],
                                           run_icarus.VPI_BUILD_TIMEOUT, cwd=tmp)
                if build.returncode:
                    return failure(build, "VPI build")
                compile = run_icarus.execute([str(args.bin / "iverilog"), "-g2012", "-gspecify",
                                             "-ginterconnect", *(["-s", top] if top else []),
                                             "-o", str(work / "a.vvp"), str(test)],
                                            run_icarus.COMPILE_TIMEOUT, cwd=tmp)
                if compile.returncode:
                    return failure(compile, "compile")
                result = execute([args.bin / "vvp", "-M", work, "-mapp", work / "a.vvp"], tmp)
                output = normalized("".join(line + "\n" for line in result.stdout.splitlines()
                                            if not run_icarus.SEVERITY.match(line)
                                            and not run_icarus.VCD_BANNER.match(line)))
            elif args.simulator == "verilator":
                build = run_verilator.execute(
                    [str(args.exe), "--binary", "--timing", "--coverage-user", "-Wno-fatal",
                     "-Wno-lint", "-Wno-style", "--x-assign", "unique", "--x-initial", "unique",
                     "--vpi", "--public-flat-rw", *(["--top-module", top] if top else []),
                     "-Mdir", str(work / "obj"), "--prefix", "Vt", str(test), str(source)],
                    run_verilator.BUILD_TIMEOUT, cwd=tmp)
                if build.returncode:
                    # Header failures in generated C++ and explicit frontend unsupported
                    # diagnostics are distinguishable from other compile failures.
                    if MISSING_HEADER.search(build.stdout + "\n" + build.stderr):
                        return failure(build, "VPI build")
                    return failure(build, "compile")
                result = execute([work / "obj/Vt", "+verilator+rand+reset+2",
                                  f"+verilator+seed+{args.seed}",
                                  f"+verilator+error+limit+{run_verilator.ERROR_LIMIT}"], tmp)
                output = normalized("".join(line + "\n" for line in result.stdout.splitlines()
                                            if not run_verilator.BANNER.match(line)))
            elif args.simulator == "ghost":
                (work / "sv_vpi_user.h").write_text('#include "vpi_user.h"\n', encoding="utf-8")
                shared = work / "libtest.so"
                undefined = ["-undefined", "dynamic_lookup"] if sys.platform == "darwin" else []
                build = execute([os.environ.get("CC", "cc"), "-shared", "-fPIC", *undefined,
                                 "-o", shared, source, f"-I{args.include}",
                                 *[f"-I{args.include / d}" for d in profile["include_subdirs"]],
                                 f"-I{work}"], tmp, timeout=60)
                if build.returncode:
                    return failure(build, "VPI build")
                result = execute([args.exe, *profile["arguments"], "--lib", shared,
                                  *(["-top", top] if top else []), test], tmp,
                                 env={**os.environ, **profile["environment"]})
                output = run_ghost.normalize(result.stdout, profile)
            elif args.simulator == "xezim":
                shared = work / "vpi_app.so"
                undefined = ["-Wl,-undefined,dynamic_lookup"] if sys.platform == "darwin" else []
                build = execute([os.environ.get("CC", "cc"), "-shared", "-fPIC", *undefined,
                                 f"-I{args.include}", "-o", shared, source], tmp,
                                timeout=run_xezim.VPI_BUILD_TIMEOUT)
                if build.returncode:
                    return failure(build, "VPI build")
                result = run_xezim.execute([str(args.exe), *run_xezim.OPTIONS, "--vpi-lib", str(shared),
                                            *(["-s", top] if top else []), str(test)],
                                           run_xezim.RUN_TIMEOUT, tmp,
                                           {**os.environ, "XEZIM_CACHE_DIR": tmp})
                output = normalized(run_xezim.design_output(result.stdout))
            elif args.simulator == "kirimasim":
                libraries, why = run_kirimasim.c_libraries(test, args.include, tmp)
                if why:
                    return {"status": "fail", "reason": "VPI build failed"}
                result = execute([args.exe, *libraries, *([f"--top={top}"] if top else []), test],
                                 tmp, timeout=run_kirimasim.RUN_TIMEOUT)
                if result.returncode == 2 and run_kirimasim.UNSUPPORTED.search(result.stderr):
                    return {"status": "unsupported", "reason": "explicit unsupported diagnostic"}
                output = normalized(result.stdout)
            else:
                raise ValueError("no VPI execution path")
        except subprocess.TimeoutExpired:
            return {"status": "fail", "reason": "probe timed out"}
        except (OSError, subprocess.CalledProcessError):
            return {"status": "fail", "reason": "probe invocation failed"}
        return scope.classify(case, output, result.returncode, result.stdout + "\n" + result.stderr,
                              interpreted=interpreted)


def skipped_by_base(result, chosen):
    """Lyra's base runner explicitly refuses all C VPI tests.

    Derive a capability verdict only from both original probes in this very
    artifact; never claim to have executed the supplemental HDL or VPI C code.
    """
    reason = {"lyra": "Lyra has no VPI"}[result["simulator"]]
    if not all(result["tests"].get(case, {}).get("status") == "unsupported"
               and result["tests"][case].get("reason") == reason for case in chosen):
        raise ValueError("base VPI capability changed; add a real execution path")
    return {case: {"status": "unsupported", "reason": "base runner explicitly skips VPI; not executed"}
            for case in set(chosen) | set(chosen.values())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--simulator", choices=scope.SIMULATORS, required=True)
    p.add_argument("--primary", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--suite-commit", required=True)
    p.add_argument("--bin", type=Path)
    p.add_argument("--exe", type=Path)
    p.add_argument("--profile", type=Path)
    p.add_argument("--include", type=Path)
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()
    primary = json.loads(args.primary.read_text(encoding="utf-8"))
    if primary["simulator"] != args.simulator or primary.get("runner_changed"):
        p.error("invalid primary artifact")
    chosen = scope.policy()
    cases = sorted(set(chosen) | set(chosen.values()))
    before = {case: suite_results.input_digest(scope.fixture(case)) for case in cases}
    primary_hash = scope.digest(args.primary)
    checker_hash = scope.checker_digest()
    profile = None
    fingerprints = {}
    private = {}
    if args.simulator == "icarus":
        if args.bin is None:
            p.error("--bin required for Icarus")
        args.bin = args.bin.resolve()
        fingerprints = {args.bin / name: scope.digest(args.bin / name)
                        for name in ("iverilog", "vvp", "iverilog-vpi")}
        if suite_results.tool_version([str(args.bin / "iverilog"), "-V"]) != primary["version"]:
            p.error("primary Icarus version mismatch")
    elif args.simulator in ("verilator", "ghost", "xezim", "kirimasim"):
        if args.exe is None:
            p.error("--exe required")
        args.exe = args.exe.resolve()
        fingerprints[args.exe] = scope.digest(args.exe)
        if args.simulator == "verilator":
            backend = args.exe.with_name("verilator_bin")
            if backend.is_file():
                fingerprints[backend] = scope.digest(backend)
            if (suite_results.tool_version([str(args.exe), "--version"]) != primary["version"]
                    or primary.get("configuration", {}).get("seed") != args.seed):
                p.error("primary Verilator version/seed mismatch")
        elif args.simulator == "xezim":
            if args.include is None:
                p.error("--include required for Xezim")
            args.include = args.include.resolve()
            version = suite_results.tool_version([str(args.exe), "-V"])
            if not version or not (primary["version"] == version
                                   or primary["version"].startswith(version + " (commit ")):
                p.error("primary Xezim version mismatch")
        elif args.simulator == "kirimasim":
            args.include = args.include.resolve() if args.include else run_kirimasim.c_headers(str(args.exe))
            if args.include is None:
                p.error("cannot find the C headers of kirimasim (see --include)")
            if suite_results.tool_version([str(args.exe), "--version"]) != primary["version"]:
                p.error("primary kirimasim version mismatch")
        else:
            if args.profile is None or args.include is None:
                p.error("--profile and --include required for Ghost")
            args.include = args.include.resolve()
            profile = json.loads(args.profile.read_text(encoding="utf-8"))
            fingerprints[args.profile] = scope.digest(args.profile)
            private = {"binary_sha256": fingerprints[args.exe],
                       "profile_sha256": fingerprints[args.profile]}
            if any(primary["configuration"].get(key) != value for key, value in private.items()):
                p.error("private build/profile mismatch")
    if args.simulator == "lyra":
        rows = skipped_by_base(primary, chosen)
    else:
        rows = {case: run_case(case, args, profile, case in chosen) for case in cases}
    if (scope.digest(args.primary) != primary_hash or scope.checker_digest() != checker_hash
            or any(scope.digest(path) != value for path, value in fingerprints.items())
            or any(suite_results.input_digest(scope.fixture(case)) != value for case, value in before.items())):
        p.error("program VPI inputs changed during execution")
    for case, row in rows.items():
        row["inputs_sha256"] = before[case]
    data = {"schema": 1, "simulator": args.simulator, "version": primary["version"],
            "suite_commit": args.suite_commit, "primary_sha256": primary_hash,
            "checker_sha256": checker_hash, **private, "tests": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    for case, row in rows.items():
        print(f"{case}: {row['status']} {row.get('profile', '')}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
