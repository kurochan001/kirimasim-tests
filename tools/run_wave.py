#!/usr/bin/env python3
"""Run waveform tests and read the VCD and FST files back with wellen.

Usage:
    python3 tools/run_wave.py --simulator kirimasim|icarus|verilator|ghost
                              [--exe PATH] [--profile PRIVATE.json]
                              [--formats vcd,fst] [-j N] [--json FILE] [TEST ...]

A test opts in with these metadata fields:

    :wave_expected: @test_x.wave.expected  # the text of tools/wave_reader.py
    :wave_file: wave.vcd                   # optional: the file of $dumpfile
    :wave_formats: vcd                     # optional: vcd, fst or both

Each test runs once for each format, in a temporary directory, and the file
it writes is read with tools/wave_reader.py. Both texts have to be the one
expected: one expectation checks the VCD and the FST file of the same run,
apart from what only one format has, such as the VCD header.

The format is chosen as each simulator chooses it; the design names the file
with $dumpfile:

- kirimasim writes VCD for the design's own dump. For FST it needs
  --wave=<file>.fst, which dumps everything from time 0 and ignores the
  design's $dumpfile and $dumpvars. The tests that check FST therefore call
  $dumpfile and $dumpvars with no arguments at time 0, which selects the same.
  The FST file is the one of :wave_file: with the suffix .fst.
- Icarus Verilog writes FST with `vvp ... -fst`, under the name of $dumpfile.
- Verilator writes VCD when built with --trace and FST with --trace-fst, under
  the name of $dumpfile. Its FST writer needs liblz4: on macOS with Homebrew,
  set CPATH and LIBRARY_PATH to /opt/homebrew/include and lib.
- Ghost, the unreleased simulator of tools/run_ghost.py, runs with the
  arguments and environment of its private profile (--profile). It writes VCD
  for the design's own dump and FST with --fst <file>.fst. As in
  tools/run_ghost.py, the results keep only a hash of the executable and of
  the profile, and a failure says where the text differs, not what it holds.

The file has to be of the format asked for, the run has to end with exit code
0 (or the one of :expected_exit:), and its messages have to match
:expected_stderr_regex: when the test has one. The standard output is not
compared here: the simulation runners compare it. --json records the
fingerprint of the inputs of each test and of this runner, as the other
runners do; the digest of the reader and the version of pywellen go into
"configuration", and the digest of each :wave_expected: file into the test,
because the input fingerprint does not cover it.

With no TEST arguments, runs every test that has :wave_expected:. VCD files are
fixed by IEEE 1800-2023 21.7 only in part, and FST is a format of the tools;
these are tool-format checks, outside the normal selection of the simulation
runners, and pywellen is not needed by the Check workflow.
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import suite_results
import wave_reader

ROOT = Path(__file__).resolve().parent.parent
FORMATS = ("vcd", "fst")
KINDS = ("kirimasim", "icarus", "verilator", "ghost")
RUN_TIMEOUT = 120
BUILD_TIMEOUT = 600


def header_field(test: Path, name: str) -> str | None:
    return suite_results.header(test).get(name)


def wave_tests(tests: list[Path]) -> list[Path]:
    return [test for test in tests if header_field(test, "wave_expected") is not None]


def expected_file(test: Path) -> Path:
    value = header_field(test, "wave_expected")
    if value is None or not value.startswith("@"):
        raise ValueError(f":wave_expected: of {test} names no file")
    return test.parent / value[1:]


def formats(test: Path, wanted: tuple[str, ...]) -> list[str]:
    declared = (header_field(test, "wave_formats") or " ".join(FORMATS)).split()
    if not declared or not set(declared) <= set(FORMATS):
        raise ValueError(f":wave_formats: of {test} is not vcd, fst or both")
    return [f for f in FORMATS if f in declared and f in wanted]


def execute(command: list[str], cwd: str, timeout: int,
            env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(command, capture_output=True, text=True, errors="replace",
                          cwd=cwd, timeout=timeout, env=env)


def simulate(kind: str, exe: str, test: Path, fmt: str, tmp: str, profile: dict | None = None):
    """Run the test; the result of the run and the file it wrote, or a reason."""
    test = test.resolve()
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    defines = suite_results.defines(test)
    args = suite_results.run_args(test)
    wave = header_field(test, "wave_file") or "wave.vcd"
    if kind == "kirimasim":
        option = []
        if fmt == "fst":
            wave = str(Path(wave).with_suffix(".fst"))
            option = [f"--wave={wave}"]
        run = execute([exe, *option, *[f"+incdir+{d}" for d in include_dirs],
                       *[f"+define+{d}" for d in defines], *([f"--top={top}"] if top else []),
                       *map(str, sources), str(test), *args], tmp, RUN_TIMEOUT)
    elif kind == "ghost":
        option = []
        if fmt == "fst":
            wave = str(Path(wave).with_suffix(".fst"))
            option = ["--fst", wave]
        run = execute([exe, *profile["arguments"], *option,
                       *[f"+incdir+{d}" for d in include_dirs],
                       *[f"+define+{d}" for d in defines], *(["-top", top] if top else []),
                       *map(str, sources), str(test), *args], tmp, RUN_TIMEOUT,
                      env={**os.environ, **profile["environment"]})
    elif kind == "icarus":
        compiled = Path(tmp) / "a.vvp"
        build = execute([exe, "-g2012", "-gspecify", "-ginterconnect",
                         *[f"-I{d}" for d in include_dirs], *[f"-D{d}" for d in defines],
                         *(["-s", top] if top else []), "-o", str(compiled),
                         *map(str, sources), str(test)], tmp, BUILD_TIMEOUT)
        if build.returncode != 0:
            return None, None, "compile failed: " + (build.stderr.strip().splitlines() or [""])[0]
        vvp = str(Path(exe).with_name("vvp"))
        run = execute([vvp, str(compiled), *(["-fst"] if fmt == "fst" else []), *args],
                      tmp, RUN_TIMEOUT)
    else:
        obj = Path(tmp) / "obj"
        build = execute([exe, "--binary", "--timing", "--trace-fst" if fmt == "fst" else "--trace",
                         "-Wno-fatal", "-Wno-lint", "-Wno-style",
                         "--x-assign", "unique", "--x-initial", "unique",
                         *[f"-I{d}" for d in include_dirs], *[f"-D{d}" for d in defines],
                         *(["--top-module", top] if top else []), "-Mdir", str(obj),
                         "--prefix", "Vt", *map(str, sources), str(test)], tmp, BUILD_TIMEOUT)
        if build.returncode != 0:
            errors = [line for line in build.stderr.splitlines() if line.startswith("%Error")]
            return None, None, "build failed: " + (errors[0] if errors else "")
        run = execute([str(obj / "Vt"), "+verilator+rand+reset+2", "+verilator+seed+1", *args],
                      tmp, RUN_TIMEOUT)
    return run, Path(tmp) / wave, ""


def check(kind: str, exe: str, test: Path, fmt: str, want: str,
          profile: dict | None = None) -> str:
    """Why the dump of one format is not the one expected, or ""."""
    with tempfile.TemporaryDirectory() as tmp:
        try:
            run, path, why = simulate(kind, exe, test, fmt, tmp, profile)
        except subprocess.TimeoutExpired:
            return "timed out"
        if why:
            return why
        if run.returncode < 0:
            return f"crashed (signal {-run.returncode})"
        if not path.is_file():
            return f"no file {path.name}"
        try:
            wave = wave_reader.load(path)
            got = wave_reader.text(wave)
        except RuntimeError as error:
            return "wellen cannot read the file" if kind == "ghost" else (
                str(error).replace(tmp, "<tmp>"))
    if wave.file_format.lower() != fmt:
        return f"wrote {wave.file_format}, not {fmt.upper()}"
    if got != want and kind == "ghost":
        # The private simulator's output stays private: say only where.
        lines = zip(got.splitlines(), want.splitlines())
        line = next((n for n, (a, b) in enumerate(lines, 1) if a != b),
                    min(len(got.splitlines()), len(want.splitlines())) + 1)
        return f"differs at line {line}"
    if got != want:
        return "differs: " + suite_results.first_difference(got, want)
    if header_field(test, "expected_exit") is None and run.returncode != 0:
        return f"exit code {run.returncode}, expected 0"
    return suite_results.judge_run(test, run.returncode, run.stdout + run.stderr)


def run(kind: str, exe: str, test: Path, wanted: tuple[str, ...],
        profile: dict | None = None) -> tuple[str, str]:
    """The status of a test and the reason, over the formats it checks."""
    try:
        want = expected_file(test).read_text(encoding="utf-8")
        selected = formats(test, wanted)
    except (OSError, ValueError) as error:
        return "fail", str(error)
    if not selected:
        return "unsupported", "no format of :wave_formats: was asked for"
    reasons = []
    for fmt in selected:
        why = check(kind, exe, test, fmt, want, profile)
        if why:
            # A reason names files from the root of the suite, as in the JSON.
            reasons.append(f"{fmt.upper()}: " + why.replace(f"{ROOT}/", ""))
    return ("fail", "; ".join(reasons)) if reasons else ("pass", "")


def reader_digest() -> str:
    """The digest of the reader, which judges with this runner but is not in
    suite_results.runner_digest."""
    return hashlib.sha256((ROOT / "tools" / "wave_reader.py").read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--simulator", choices=KINDS, required=True)
    ap.add_argument("--exe", default=None,
                    help="kirimasim, iverilog (vvp next to it), verilator or Ghost; default: PATH")
    ap.add_argument("--profile", type=Path, default=None,
                    help="the private runtime profile of Ghost (see tools/run_ghost.py)")
    ap.add_argument("--formats", default="vcd,fst", help="vcd, fst or vcd,fst")
    ap.add_argument("-j", "--jobs", type=int, default=1)
    ap.add_argument("--json", type=Path, default=None)
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()

    if wave_reader.pywellen is None:
        ap.error("pywellen is not installed")
    wanted = tuple(args.formats.split(","))
    if not wanted or not set(wanted) <= set(FORMATS):
        ap.error("--formats takes vcd, fst or vcd,fst")
    profile = None
    if args.simulator == "ghost":
        if args.exe is None or args.profile is None:
            ap.error("Ghost needs --exe and --profile")
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
    name = args.exe or {"icarus": "iverilog"}.get(args.simulator, args.simulator)
    exe = shutil.which(name)
    if exe is None:
        ap.error(f"cannot find {name}")
    exe = str(Path(exe).resolve())
    tests = wave_tests(args.tests or suite_results.find_tests())
    if not tests:
        ap.error("no tests with :wave_expected:")
    inputs = suite_results.fingerprints(tests) if args.json else None
    expectations = {suite_results.test_id(t): hashlib.sha256(
        expected_file(t).read_bytes()).hexdigest() for t in tests} if args.json else None
    runner_hash = suite_results.runner_digest("wave") if args.json else None
    reader_hash = reader_digest() if args.json else None

    failed = unsupported = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(args.simulator, exe, t, wanted, profile), tests)
        for test, (status, why) in zip(tests, results):
            test_name = suite_results.test_id(test)
            if status == "unsupported":
                unsupported += 1
                print(f"UNSUPPORTED {test_name}: {why}", flush=True)
            elif status == "fail":
                failed += 1
                print(f"FAIL {test_name}: {why}", flush=True)
            statuses[test_name] = (status, why)
    print(f"{len(tests) - failed - unsupported}/{len(tests)} tests match"
          + (f"; {unsupported} unsupported" if unsupported else ""))
    if args.json:
        configuration = {"simulator": args.simulator, "formats": list(wanted),
                         "pywellen": wave_reader.version(), "wave_reader_sha256": reader_hash,
                         "wave_reader_changed": reader_hash != reader_digest()}
        if profile is not None:
            binary = hashlib.sha256(Path(exe).read_bytes()).hexdigest()
            version = f"private build {binary[:12]}"
            configuration.update(binary_sha256=binary, profile_sha256=hashlib.sha256(
                args.profile.read_bytes()).hexdigest())
        else:
            version_option = {"icarus": "-V"}.get(args.simulator, "--version")
            version = suite_results.tool_version([exe, version_option])
        suite_results.write(args.json, "wave", f"Waveforms read with wellen ({args.simulator})",
                            version, statuses, inputs=inputs, runner_sha256=runner_hash,
                            configuration=configuration)
        data = json.loads(args.json.read_text(encoding="utf-8"))
        paths = {suite_results.test_id(t): t for t in tests}
        for test_name, entry in data["tests"].items():
            current = hashlib.sha256(expected_file(paths[test_name]).read_bytes()).hexdigest()
            if expectations[test_name] == current:
                entry["wave_expected_sha256"] = current
            else:
                entry["wave_expected_changed"] = True
        args.json.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                             encoding="utf-8")
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    raise SystemExit(main())
