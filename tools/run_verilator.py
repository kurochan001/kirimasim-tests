#!/usr/bin/env python3
"""Runs the tests whose expected output was recorded with Verilator and
compares each test's normalized output with its expected output.

Usage:
    python3 tools/run_verilator.py [--verilator PATH] [--seed N] [--all] [-j N]
                                   [--json FILE] [TEST ...]

With no TEST arguments, runs every test whose `:type:` is not formal and whose
`:oracle:` lists verilator@5.052 (with --all, every test whose `:type:` is not
formal). A formal test belongs to tools/run_sby.py and has no expected output.
These are tests that Icarus Verilog 13.0 cannot compile or run; their expected
outputs were recorded with Verilator 5.052 and checked against the standard.
Verilator is a
two-state simulator, so these tests do not depend on x or z values
(`:fourstate: no`). Each test is built with `verilator --binary --timing
--coverage-user`, without which Verilator does not run cover statements, and
run with random initial values, so a test that depended on uninitialized
values would show up as a difference. With OBJCACHE=ccache in the
environment, the makefile of each model compiles through ccache, so the
runtime library of Verilator, the same for every test, is compiled only once.
Exits with 1 if any test does not match.

A test with `:dpi_c: @<file>.c` or `:vpi_c: @<file>.c` has C code next to it,
which is built with the model (Verilator compiles it as C++); for `:vpi_c:` the
model is also built with --vpi and --public-flat-rw.

A test with `:should_fail_because:` is an illegal design, which matches when
Verilator rejects it with an error at the place `:expected_stderr_regex:`
names. The sources and include files of `:files:` are passed to verilator,
the macros of `:defines:` as -D, the directories of `:incdirs:` as -I and the
module of `:top_module:` as --top-module, the arguments of `:args:` to the
model, and the exit code and messages of the model are checked against `:expected_exit:` and `:expected_stderr_regex:`
(see tools/suite_results.py). The model runs with
+verilator+error+limit+1000000, so that $error does not stop it, and the
messages of the severity tasks are removed from the output before it is
compared.

A run that a signal ends fails even when it printed the expected output, and
a compiler that a signal ends did not reject an illegal design;
a step that takes longer than its time limit fails as "timed out". An
error of this script fails only the test it happened in. A reason names no
directory of the machine (see neutral()).

With --all, or when a test is named, a test whose `:oracle:` does not list
verilator@5.052 is reported as a known difference when it does not match,
and does not make the run fail. With --json, the result of every test is also
written to FILE in the form that tools/suite_results.py describes.
"""

import argparse
import concurrent.futures
import functools
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

import suite_results

ROOT = Path(__file__).resolve().parent.parent
NORMALIZE = ROOT / "tools" / "normalize_output.py"
# Lines that Verilator itself prints, not the test: its banners, its run-time
# warnings, such as the one for a randomize() call whose constraints fail, and
# the messages of the severity tasks (IEEE 1800-2023 20.10), whose form the
# standard leaves to the tool, such as "[0] %Error: <file>:<line>: ...", with
# the lines it prints when $fatal ends the run.
BANNER = re.compile(r"^(?:- (?:\S+:\d+: Verilog \$finish|S i m u l a t i o n|Verilator: )|%Warning-"
                    r"|%Warning: Bounded queue \[\$:[0-9]+\] overflow, attempted size [0-9]+"
                    r" exceeds maximum size [0-9]+, discarding out-of-bounds elements"
                    r" \(IEEE 1800-2023 7\.10\.5\)$"
                    r"|\[\d+\] (?:-Info|%Warning|%Error|%Fatal): "
                    r"|(?:-Info|%Error): \S+:\d+: Verilog \$stop|Aborting\.\.\.$)")
# Verilator stops the run at the first $error unless told to allow more; the
# standard has $error report the error and the run go on (20.10).
ERROR_LIMIT = 1000000
# The seconds that building a model (verilator --binary, which also compiles
# the C++) and running it may take for one test. A build normally takes well
# under a minute, also when many run at once, so a much longer one hangs.
BUILD_TIMEOUT = 900
RUN_TIMEOUT = 60
# The shortest beginning of a directory that neutral() takes for a cut path.
CUT = 8


def header_field(test: Path, name: str) -> str | None:
    header = re.search(r"/\*(.*?)\*/", test.read_text(encoding="utf-8"), re.DOTALL)
    if not header:
        return None
    m = re.search(rf"^:{name}:\s*(.*)$", header.group(1), re.MULTILINE)
    return m.group(1).strip() if m else None


def expected_output(test: Path) -> str | None:
    return suite_results.expected_output(test, "verilator")


def simulation_tests(tests: list[Path]) -> list[Path]:
    """The tests that a simulator runs. A test with :type: formal names a
    :formal_case: and belongs to tools/run_sby.py; it has no expected output,
    so counting it as a simulation failure would be wrong."""
    return [test for test in tests if header_field(test, "type") != "formal"]


def c_source(test: Path, name: str) -> Path | None:
    value = header_field(test, name)
    if value is None:
        return None
    return (test.parent / value.removeprefix("@")).resolve()


def neutral(text: str, tmp: str | None = None, prefix: Path | None = None) -> str:
    """A reason without the directories of this machine, so that the results
    can be published and compared between machines: a path under the
    repository becomes relative to it, and the temporary directory of the
    test and the directory for temporary files become <tmp>, the directory
    Verilator is installed in <verilator> and the home directory <home>.
    The longest directory is replaced first, as one may lie in another. A
    simulator may cut a long file name short in a message; what is left of a
    directory then, CUT characters or more before a space, a quote, "..." or
    the end of a line, becomes <path>."""
    places = [(str(ROOT) + os.sep, ""), (str(ROOT), ".")]
    for path, name in ((tmp, "<tmp>"), (tempfile.gettempdir(), "<tmp>"),
                       (prefix, "<verilator>"), (Path.home(), "<home>")):
        if path is not None:
            places += [(p, name) for p in {str(path), os.path.realpath(path)} if len(p) > 1]
    places.sort(key=lambda place: -len(place[0]))
    for path, name in places:
        text = text.replace(path, name)
    for path, _ in places:
        if len(path) > CUT and path[:CUT] in text:
            text = cut_path(path).sub("<path>", text)
    return text


@functools.lru_cache(maxsize=None)
def cut_path(path: str) -> re.Pattern:
    """Matches the longest beginning of the path, of CUT characters or more,
    that a space, a quote, "..." or the end of a line follows."""
    rest = path[CUT:]
    return re.compile(re.escape(path[:CUT]) + "".join("(?:" + re.escape(c) for c in rest)
                      + ")?" * len(rest) + r"""(?=\s|$|\.\.\.|['"])""", re.MULTILINE)


def execute(command: list[str], timeout: int, cwd: str | None = None):
    """Runs a build step and returns its exit code and output. A step that
    takes longer than `timeout` seconds is ended together with the processes
    it started, and subprocess.TimeoutExpired is raised."""
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                          errors="replace", cwd=cwd, start_new_session=True) as process:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.kill()
            process.wait()
            raise
    return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)


def install_prefix(verilator: str) -> Path | None:
    """The directory Verilator is installed in: the one above the directory
    of the executable, which its messages name for its own files."""
    exe = shutil.which(verilator)
    return Path(exe).resolve().parent.parent if exe else None


def run(test: Path, verilator: str, seed: int, prefix: Path | None = None) -> tuple[bool, str]:
    """Whether the test matches, and the reason if it does not. Whatever goes
    wrong with one test, a build that hangs or an error of this script, is a
    failure of that test and does not end the run of the others."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        try:
            ok, why = judge(test, verilator, seed, tmp, prefix)
        except Exception as error:   # one test must not end the run
            ok, why = False, f"runner error: {type(error).__name__}: {error}"
        return ok, neutral(why, tmp, prefix)


def judge(test: Path, verilator: str, seed: int, tmp: str,
          prefix: Path | None = None) -> tuple[bool, str]:
    extra = []
    dpi, vpi = c_source(test, "dpi_c"), c_source(test, "vpi_c")
    if dpi is not None:
        extra.append(str(dpi))
    if vpi is not None:
        extra += ["--vpi", "--public-flat-rw"]
        if vpi != dpi:  # one translation unit can implement both interfaces
            extra.append(str(vpi))
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    obj = Path(tmp) / "obj"
    try:
        b = execute([verilator, "--binary", "--timing", "--coverage-user", "-Wno-fatal",
                     "-Wno-lint", "-Wno-style", "--x-assign", "unique", "--x-initial", "unique",
                     *[f"-I{d}" for d in include_dirs],
                     *[f"-D{d}" for d in suite_results.defines(test)],
                     *(["--top-module", top] if top else []), "-Mdir", str(obj),
                     "--prefix", "Vt", *map(str, sources), str(test), *extra], BUILD_TIMEOUT)
    except subprocess.TimeoutExpired:
        return False, "timed out (build)"
    # A compiler that a signal ended did not reject the design: it crashed.
    if b.returncode < 0:
        return False, f"build crashed (signal {-b.returncode})"
    if header_field(test, "should_fail_because") is not None:
        return suite_results.judge_illegal(test, b.returncode == 0, b.stdout + b.stderr)
    if b.returncode != 0:
        err = [l for l in b.stderr.splitlines() if l.startswith("%Error")]
        return False, "build failed: " + (err[0] if err else "")
    try:
        r = subprocess.run([str(obj / "Vt"), "+verilator+rand+reset+2",
                            f"+verilator+seed+{seed}", f"+verilator+error+limit+{ERROR_LIMIT}",
                            *suite_results.run_args(test)],
                           capture_output=True, text=True, errors="replace", cwd=tmp,
                           timeout=RUN_TIMEOUT)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    # A run that a signal ended is a failure whatever it printed before.
    if r.returncode < 0:
        return False, f"crashed (signal {-r.returncode})"
    raw = "".join(l + "\n" for l in r.stdout.splitlines() if not BANNER.match(l))
    norm = subprocess.run([sys.executable, str(NORMALIZE)], input=raw,
                          capture_output=True, text=True).stdout
    want = expected_output(test)
    if want is None:
        return False, "no :expected_stdout:"
    if norm != want:
        # The directories are replaced before the lines are compared and cut
        # short, so that no part of one stays in the reason.
        return False, "output differs: " + suite_results.first_difference(
            neutral(norm, tmp, prefix), neutral(want, tmp, prefix))
    why = suite_results.judge_run(test, r.returncode, r.stdout + r.stderr)
    return not why, why


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--verilator", default="verilator", help="verilator executable")
    ap.add_argument("--seed", type=int, default=1, help="seed for random initial values")
    ap.add_argument("--all", action="store_true",
                    help="run every simulation test, not only those recorded with Verilator")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()

    tests = simulation_tests(args.tests or suite_results.find_tests())
    if not args.tests and not args.all:
        tests = [t for t in tests
                 if "verilator@5.052" in (header_field(t, "oracle") or "").split()]
    prefix = install_prefix(args.verilator)
    failed = known = 0
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("verilator") if args.json else None
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, args.verilator, args.seed, prefix), tests)
        for t, (ok, why) in zip(tests, results):
            name = t.relative_to(ROOT) if t.is_absolute() else t
            verilator_oracle = "verilator@5.052" in (header_field(t, "oracle") or "").split()
            if not verilator_oracle:
                known += 1
                if not ok:
                    print(f"KNOWN {name}: the expected output is not from Verilator 5.052",
                          flush=True)
            elif not ok:
                failed += 1
                print(f"FAIL {name}: {why}", flush=True)
            statuses[suite_results.test_id(t)] = (
                "pass" if ok else "fail" if verilator_oracle else "known", why)
    print(f"{len(tests) - known - failed}/{len(tests) - known} tests match"
          + (f"; {known} other tests not counted" if known else ""))
    if args.json:
        suite_results.write(args.json, "verilator", "Verilator",
                            suite_results.tool_version([args.verilator, "--version"]), statuses,
                            inputs=inputs, runner_sha256=runner_hash,
                            configuration={"seed": args.seed})
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
