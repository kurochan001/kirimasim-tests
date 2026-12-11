#!/usr/bin/env python3
"""Runs the test suite with Xezim and compares each test's normalized output
with its expected output.

Usage:
    python3 tools/run_xezim.py [--xezim PATH] [--commit SHA] [--include DIR]
                               [-j N] [--json FILE] [TEST ...]

With no TEST arguments, runs every test whose :type: is not formal. A formal
test belongs to tools/run_sby.py and has no expected output. Exits with 1 if
any test does not match. No expected output was recorded with Xezim, so every
test counts.

Xezim (https://github.com/aionhw/xezim) preprocesses, elaborates and simulates
in one command. The version in the results is the first line of `xezim -V` and
the commit that was built: --commit, or else the one that `xezim -V` names, as
"xezim version 0.11.7 (commit <SHA>)". Each test runs in its own temporary
directory, which is also Xezim's cache directory, with the directories of the
include files and of `:incdirs:` as -I, the macros of `:defines:` as -D, the
module of `:top_module:` as -s, the sources of `:files:` before the test and
the arguments of `:args:` after it. A design that calls $dumpfile or $dumpvars
gets --wave, without which Xezim compiles no waveform support. Without a limit
Xezim stops a simulation at 100 ms of simulated time; the runner gives the
limit that its own `run -all` uses, so that a run ends with $finish or when no
event is left (4.4), and the wall-clock limit ends a run that hangs. The
elaborated-design cache is turned off, as every test is another design.

The arguments of `:args:` that name kirimasim's options are translated:
--logfile FILE becomes Xezim's --tee FILE, which copies the output to the
file and keeps it on the console, and --compilation-unit=single is dropped, as
Xezim reads all files as one compilation unit. A test that asks for one
compilation unit per file (`--compilation-unit=per-file`) is therefore
unsupported without running it. A test that has only an expected output of
another simulator is unsupported as well, and so is one with
`:negative_timing: enabled`, as Xezim has no option for the negative timing
checks of 31.9.

A test with `:dpi_c:` names its C file among the sources, which Xezim builds
and loads itself. A test with `:vpi_c:` has a VPI application, which the
runner builds with the C compiler (`$CC`, or else cc) against Xezim's headers,
the include directory of the source checkout that --include names, and loads
with --vpi-lib.

Xezim opens a simulation on standard output with two lines that name its build
(`=== xezim 0.11.7 ===` and `git <hash> (<date>)`) and ends it with
`Simulation finished at time N` (with ` ($finish called)`) or `Simulation
stopped at time N ($stop called)`; these lines are removed before the output
is compared, as are Xezim's own messages on standard output, which open with
`[xezim]`, and the messages of the severity tasks (20.10), whose form the
standard leaves to the tool: `** Error: <message>` and the line after it with
the time and the scope. All of them stay in the messages that
`:expected_stderr_regex:` is matched against. When an error says that a
construct "is not supported", the test is unsupported.

A test with `:should_fail_because:` is an illegal design, which matches when
Xezim rejects it with an error at the place `:expected_stderr_regex:` names
(see tools/suite_results.py). The exit code and messages of a run are checked
against `:expected_exit:` and `:expected_stderr_regex:`. Xezim ends with exit
code 0 after $error unless --error-exit is given; the runner does not give it.

A run that a signal ends fails even when it printed the expected output, and
such a run did not reject an illegal design; a run that takes longer than its
time limit fails as "timed out". An error of this script fails only the test
it happened in. A reason names no directory of the machine (see neutral()).

With --json, the result of every test is also written to FILE in the form
that tools/suite_results.py describes.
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
# The simulated time at which a run stops: the limit of Xezim's own `run -all`.
MAX_TIME = "9000s"
OPTIONS = ["--no-cache", "--max-time", MAX_TIME]
# The two lines that open every simulation with the build of Xezim
# (src/main.rs, print_simulation_banner), and the line that ends it
# (print_finish_line).
BANNER = (re.compile(r"^=== xezim \S+ ===$"), re.compile(r"^git [0-9a-f]+ \(.*\)$"))
FINISH = re.compile(r"^Simulation (?:finished|stopped) at time \d+(?: \(\$(?:finish|stop) called\))?$")
# The messages of the severity tasks (20.10): "** Error: <message>", or
# "** Error" for a call without a message, and then a line with the time and
# the scope.
SEVERITY = re.compile(r"^(?:\*\* (?:Info|Warning|Error|Fatal)(?::(?: |$)|$)|\s+Time: \d+\s+Scope: )")
# Xezim's own messages on standard output, such as a run-time error
# ("[xezim][error] null object dereference: ...") or the seed of a run.
OWN = re.compile(r"^\[xezim\]")
# A design that dumps a waveform needs --wave, without which Xezim compiles
# no support for $dumpfile and $dumpvars (21.7).
DUMP = re.compile(r"\$dump")
UNSUPPORTED = re.compile(r"\bis not supported\b|\bnot yet supported\b")
ERROR = re.compile(r"\berror\b", re.IGNORECASE)
# The seconds that one test may take to build and run.
RUN_TIMEOUT = 120
VPI_BUILD_TIMEOUT = 120
# The shortest beginning of a directory that neutral() takes for a cut path.
CUT = 8


def expected_output(test: Path) -> str | None:
    return suite_results.expected_output(test)


def simulation_tests(tests: list[Path]) -> list[Path]:
    """The tests that a simulator runs. A test with :type: formal names a
    :formal_case: and belongs to tools/run_sby.py; it has no expected output,
    so counting it as a simulation failure would be wrong."""
    return [test for test in tests if suite_results.header(test).get("type") != "formal"]


def c_source(test: Path, name: str) -> Path | None:
    value = suite_results.header(test).get(name)
    if value is None:
        return None
    return (test.parent / value.removeprefix("@")).resolve()


def neutral(text: str, tmp: str | None = None, prefix: Path | None = None) -> str:
    """A reason without the directories of this machine, so that the results
    can be published and compared between machines: a path under the
    repository becomes relative to it, and the temporary directory of the
    test and the directory for temporary files become <tmp>, the directory
    Xezim is installed in <xezim> and the home directory <home>.
    The longest directory is replaced first, as one may lie in another. A
    simulator may cut a long file name short in a message; what is left of a
    directory then, CUT characters or more before a space, a quote, "..." or
    the end of a line, becomes <path>."""
    places = [(str(ROOT) + os.sep, ""), (str(ROOT), ".")]
    for path, name in ((tmp, "<tmp>"), (tempfile.gettempdir(), "<tmp>"),
                       (prefix, "<xezim>"), (Path.home(), "<home>")):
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


def execute(command: list[str], timeout: int, cwd: str, env: dict | None = None):
    """Runs a step and returns its exit code and output. A step that takes
    longer than `timeout` seconds is ended together with the processes it
    started (Xezim runs the C compiler for a DPI test), and
    subprocess.TimeoutExpired is raised."""
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                          errors="replace", cwd=cwd, env=env,
                          start_new_session=True) as process:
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


def install_prefix(xezim: str) -> Path | None:
    """The directory Xezim is installed in: the one above the directory of the
    executable."""
    exe = shutil.which(xezim)
    return Path(exe).resolve().parent.parent if exe else None


def translate(args: list[str]) -> tuple[list[str], str]:
    """The arguments of :args: in Xezim's form, or a reason why the test is
    unsupported."""
    out = []
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--compilation-unit=per-file":
            return [], "Xezim reads all files as one compilation unit"
        if arg == "--compilation-unit=single":
            pass
        elif arg == "--logfile" and i + 1 < len(args):
            out += ["--tee", args[i + 1]]
            i += 1
        else:
            out.append(arg)
        i += 1
    return out, ""


def design_output(stdout: str) -> str:
    """Standard output without the lines that Xezim prints itself: the banner
    before the run, its own messages, the severity messages and the line that
    ends the run."""
    lines = stdout.splitlines()
    if len(lines) >= 2 and BANNER[0].match(lines[0]) and BANNER[1].match(lines[1]):
        lines = lines[2:]
    return "".join(l + "\n" for l in lines
                   if not FINISH.match(l) and not SEVERITY.match(l) and not OWN.match(l))


def first(lines: list[str], pattern: re.Pattern) -> str:
    return next((l.strip() for l in lines if pattern.search(l)), "")


def run(test: Path, xezim: str, include: Path | None,
        prefix: Path | None = None) -> tuple[str, str]:
    """The status of the test (pass, fail or unsupported) and the reason.
    Whatever goes wrong with one test, such as an error of this script, is a
    failure of that test and does not end the run of the others."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        try:
            status, why = judge(test, xezim, include, tmp, prefix)
        except Exception as error:   # one test must not end the run
            status, why = "fail", f"runner error: {type(error).__name__}: {error}"
        return status, neutral(why, tmp, prefix)


def judge(test: Path, xezim: str, include: Path | None, tmp: str,
          prefix: Path | None = None) -> tuple[str, str]:
    fields = suite_results.header(test)
    illegal = "should_fail_because" in fields
    if (not illegal and suite_results.EXPECTED not in fields
            and any(field in fields for field in suite_results.EXPECTED_FIELDS[1:])):
        return "unsupported", "has an expected output specific to another simulator"
    if fields.get("negative_timing") == "enabled":
        return "unsupported", "requires a negative timing check option"
    if fields.get("compilation_unit") == "per-file":
        return "unsupported", "Xezim reads all files as one compilation unit"
    args, why = translate(suite_results.run_args(test))
    if why:
        return "unsupported", why
    env = {**os.environ, "XEZIM_CACHE_DIR": tmp}
    libraries = []
    vpi = c_source(test, "vpi_c")
    if vpi is not None:
        if include is None:
            return "fail", "VPI build failed: no include directory (see --include)"
        shared = Path(tmp) / "vpi_app.so"
        undefined = ["-Wl,-undefined,dynamic_lookup"] if sys.platform == "darwin" else []
        try:
            b = execute([os.environ.get("CC", "cc"), "-shared", "-fPIC", *undefined,
                         f"-I{include}", "-o", str(shared), str(vpi)], VPI_BUILD_TIMEOUT, tmp)
        except subprocess.TimeoutExpired:
            return "fail", "timed out (VPI build)"
        if b.returncode != 0:
            return "fail", "VPI build failed: " + first(b.stderr.splitlines(), ERROR)
        libraries = ["--vpi-lib", str(shared)]
    dpi = c_source(test, "dpi_c")
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    wave = any(DUMP.search(path.read_text(encoding="utf-8", errors="replace"))
               for path in (*sources, test))
    command = [xezim, *OPTIONS, *(["--wave"] if wave else []), *libraries,
               *[f"-I{d}" for d in include_dirs],
               *[f"-D{d}" for d in suite_results.defines(test)],
               *(["-s", top] if top else []),
               *([str(dpi)] if dpi else []),
               *map(str, sources), str(test.resolve()), *args]
    try:
        r = execute(command, RUN_TIMEOUT, tmp, env)
    except subprocess.TimeoutExpired:
        return "fail", "timed out"
    # A run that a signal ended is a failure whatever it printed before, and
    # it did not reject an illegal design.
    if r.returncode < 0:
        return "fail", f"crashed (signal {-r.returncode})"
    messages = r.stdout + r.stderr
    lines = messages.splitlines()
    unsupported = next((l.strip() for l in lines
                        if UNSUPPORTED.search(l) and ERROR.search(l)), "")
    if illegal:
        ok, why = suite_results.judge_illegal(test, r.returncode == 0, messages)
        if not ok and r.returncode != 0 and unsupported:
            return "unsupported", unsupported
        return ("pass" if ok else "fail"), why
    norm = subprocess.run([sys.executable, str(NORMALIZE)], input=design_output(r.stdout),
                          capture_output=True, text=True).stdout
    want = expected_output(test)
    if want is None:
        return "fail", "no :expected_stdout:"
    if norm == want:
        why = suite_results.judge_run(test, r.returncode, messages)
        return ("fail" if why else "pass"), why
    if r.returncode != 0 and unsupported:
        return "unsupported", unsupported
    error = first(r.stderr.splitlines(), ERROR)
    if r.returncode != 0 and error and not design_output(r.stdout).strip():
        return "fail", "compile failed: " + error
    # The directories are replaced before the lines are compared and cut
    # short, so that no part of one stays in the reason.
    return "fail", "output differs" + (f" (exit {r.returncode})" if r.returncode else "") + (
        ": " + suite_results.first_difference(neutral(norm, tmp, prefix),
                                              neutral(want, tmp, prefix)))


def xezim_version(exe: str, commit: str | None = None) -> str:
    """The version for the results: the first line of `xezim -V`
    ("xezim version 0.11.7") and the commit that was built, --commit or else
    the one that the second line names ("git d79a26a4 (2026-12-11T...)")."""
    try:
        r = subprocess.run([exe, "-V"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return "Xezim" + (f" (commit {commit[:12]})" if commit else "")
    lines = r.stdout.strip().splitlines()
    first = lines[0].strip() if lines else "Xezim"
    if commit is None:
        m = re.match(r"git ([0-9a-f]{7,40})\b", lines[1].strip()) if len(lines) > 1 else None
        commit = m.group(1) if m else None
    return first + (f" (commit {commit[:12]})" if commit else "")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--xezim", default="xezim", help="xezim executable")
    ap.add_argument("--commit", default=None, help="the commit of Xezim that was built")
    ap.add_argument("--include", type=Path, default=None,
                    help="Xezim's include directory (vpi_user.h), for the VPI tests")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.jobs < 1:
        ap.error("--jobs must be at least 1")
    exe = shutil.which(args.xezim)
    if exe is None:
        ap.error(f"cannot find {args.xezim}")
    exe = str(Path(exe).resolve())   # the tests run in other directories
    include = args.include.resolve() if args.include else None

    tests = simulation_tests(args.tests or suite_results.find_tests())
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("xezim") if args.json else None
    prefix = install_prefix(exe)
    failed = unsupported = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, exe, include, prefix), tests)
        for t, (status, why) in zip(tests, results):
            name = t.relative_to(ROOT) if t.is_absolute() else t
            if status == "unsupported":
                unsupported += 1
                print(f"UNSUPPORTED {name}: {why}", flush=True)
            elif status == "fail":
                failed += 1
                print(f"FAIL {name}: {why}", flush=True)
            statuses[suite_results.test_id(t)] = (status, why)
    print(f"{len(tests) - failed - unsupported}/{len(tests)} tests match"
          + (f"; {unsupported} use what Xezim does not support" if unsupported else ""))
    if args.json:
        version = xezim_version(exe, args.commit)
        suite_results.write(args.json, "xezim", "Xezim", version, statuses,
                            inputs=inputs, runner_sha256=runner_hash)
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    sys.exit(main())
