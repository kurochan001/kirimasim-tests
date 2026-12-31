#!/usr/bin/env python3
"""Runs the test suite with kirimasim and compares each test's normalized
output with its expected output.

Usage:
    python3 tools/run_kirimasim.py [--kirimasim PATH] [--include DIR] [-j N]
                                   [--allow-system] [--json FILE] [TEST ...]

With no TEST arguments, runs every test whose :type: is not formal. A formal
test belongs to tools/run_sby.py and has no expected output, so a simulation
runner must not count it. Exits with 1 if any test does not match. No expected
output was recorded with kirimasim, so every simulation test counts, except a
test whose output was recorded only with another simulator: that is a known
difference, not a failure.

Each test runs in its own temporary directory as `kirimasim <test>.sv`.
kirimasim writes only what the design prints to standard output and its own
messages to standard error, so nothing more than what
tools/normalize_output.py removes is removed. A test that uses a construct
kirimasim does not support yet, which it reports with exit code 2 and an
"error: unsupported:" message, is reported as unsupported.
The C code of `:dpi_c:` and `:vpi_c:` is compiled into a shared library in the
temporary directory (with $CC, or $CXX for C++) and loaded with -sv_lib and
--vpi=. It is compiled against kirimasim's own svdpi.h, vpi_user.h and
sv_vpi_user.h, which are looked for next to the executable (see c_headers());
--include names another directory. Code that does not compile, for example
because these headers do not declare a name of Annexes I, K or M, fails the
test, as with the other runners.
A legal simulation that requires a solver absent from the build is also
unsupported when kirimasim reports `kirima-randomize-no-solver`.
The SDF capability probes recognize kirimasim's specific diagnostics for
unimplemented LABEL annotation, PORT loads driven by a variable, and named
configuration files. Other SDF errors still fail the probes.
A test with `:negative_timing: enabled` needs the negative timing check
option of 31.9. kirimasim uses a negative limit as 0 unless
--negative-timing-checks=on is given, an option that older builds do not
have. Before such a test runs, a control (NEGATIVE_TIMING_PROBE) checks that
the build has the option and that the option, and only the option, delays
the references of negative limits; the test then runs with it. Without a
qualified option the test is unsupported without running it, as in
tools/run_ghost.py.
The library map and precompiled cell tests of DEDICATED_SETUP need setup
that this runner does not provide. Other special options apply only to the
cases in SPECIAL_OPTIONS. --allow-system opts in to the two reviewed
$system tests on a trusted, isolated host.
A test with `:should_fail_because:` is an illegal design, which matches when
kirimasim rejects it (exit code 2) with an error at the place
`:expected_stderr_regex:` names; when the error says the design uses what
kirimasim does not support yet, the test is unsupported. The sources of
`:files:` are passed before the test, the directories of its include files
and of `:incdirs:` as +incdir+, the macros of `:defines:` as +define+, the
module of `:top_module:` as --top=, and the arguments of `:args:` after the test.
A single compilation unit is selected with --single-unit. The runner translates
the explicit --compilation-unit choices in `:args:`, using kirimasim's default
for per-file mode. A `:fst_file:` selects the FST output with --wave=.
The two stacktrace fixtures compare ordered frame identities.
The exit code and
standard error are checked against `:expected_exit:` and
`:expected_stderr_regex:` (see tools/suite_results.py).

A run that a signal ends fails even when it printed the expected output, and
such a run did not reject an illegal design;
a step that takes longer than its time limit fails as "timed out". An
error of this script fails only the test it happened in. A reason names no
directory of the machine (see neutral()).

With --json, the result of every test is also written to FILE in the form
that tools/suite_results.py describes.
"""

import argparse
import concurrent.futures
import functools
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import run_stacktrace
import suite_results

ROOT = Path(__file__).resolve().parent.parent
NORMALIZE = ROOT / "tools" / "normalize_output.py"
# The fields that name C code and the option that loads its library. -sv_lib
# takes the name without the suffix, which it adds itself.
C_FIELDS = ("vpi_c", "dpi_c")
C_HEADERS = ("svdpi.h", "vpi_user.h", "sv_vpi_user.h")
C_ERROR = re.compile(r"^(?:(.*?):(\d+)(?::\d+)?: )?(?:fatal )?error: (.*)$", re.MULTILINE)
LIBRARY_SUFFIX = ".dylib" if sys.platform == "darwin" else ".so"
NEGATIVE_TIMING_OPTION = "--negative-timing-checks=on"
# The control of tools/run_ghost.py with nets as the timing check terminals,
# which kirimasim requires. Without the option the delayed copies follow their
# inputs at 10; with it they come later, the recovery reference (limit -3)
# later than the setup one (-2). How much later is left to the simulator: the
# delay is at least the size of the negative limit (31.9).
NEGATIVE_TIMING_PROBE = """`timescale 1ns/1ns
module negative_timing_mode;
  reg setup_clk_r = 0, setup_data_r = 0, recovery_clk_r = 0, recovery_reset_r = 0;
  wire setup_clk = setup_clk_r, setup_data = setup_data_r;
  wire recovery_clk = recovery_clk_r, recovery_reset = recovery_reset_r;
  wire delayed_setup_clk, delayed_setup_data;
  wire delayed_recovery_clk, delayed_recovery_reset;
  time setup_edge, recovery_edge;
  specify
    $setuphold(posedge setup_clk, posedge setup_data, -2, 6, , , ,
               delayed_setup_clk, delayed_setup_data);
    $recrem(posedge recovery_reset, posedge recovery_clk, -3, 7, , , ,
            delayed_recovery_reset, delayed_recovery_clk);
  endspecify
  always @(posedge delayed_setup_clk) setup_edge = $time;
  always @(posedge delayed_recovery_clk) recovery_edge = $time;
  initial begin
    #10;
    setup_clk_r = 1;
    recovery_clk_r = 1;
    #10 $display("setup=%0d recovery=%0d", setup_edge, recovery_edge);
  end
endmodule
"""
NEGATIVE_TIMING_LINE = re.compile(r"setup=(\d+) recovery=(\d+)")
# The library map tests that pass without the maps (the annex grammar tests)
# are not listed: their output does not depend on the maps.
_LIBRARY_MAPS = "requires ordered library maps"
_PRECOMPILED = "requires separate library compilation and binding"
DEDICATED_SETUP = {
    "ch33/test_config_precompiled_cells": _PRECOMPILED,
    "ch33/test_config_precompiled_transitive_cells": _PRECOMPILED,
    "ch3/test_library_contains_all_seven_cell_categories": _LIBRARY_MAPS,
    "ch33/test_illegal_library_map_contains_a_module_declaration": _LIBRARY_MAPS,
    "ch33/test_illegal_library_map_same_priority_file_match": _LIBRARY_MAPS,
    "ch33/test_library_map_dot_and_parent_are_relative_to_the_map": _LIBRARY_MAPS,
    "ch33/test_library_map_grammar_binds_config_and_local_include_lists": _LIBRARY_MAPS,
    "ch33/test_library_map_hierarchical_wildcard_matches_zero_and_nested_directories": _LIBRARY_MAPS,
    "ch33/test_library_map_include_preserves_its_own_relative_paths": _LIBRARY_MAPS,
    "ch33/test_library_map_order_selects_first_matching_cell": _LIBRARY_MAPS,
    "ch33/test_library_map_question_matches_exactly_one_character": _LIBRARY_MAPS,
    "ch33/test_library_map_relative_directory_path_aliases": _LIBRARY_MAPS,
    "ch33/test_library_map_reversed_order_changes_selected_cell": _LIBRARY_MAPS,
    "ch33/test_library_map_star_stays_within_a_path_component": _LIBRARY_MAPS,
    "ch33/test_library_maps_prefer_explicit_then_wildcard_then_directory": _LIBRARY_MAPS,
    "ch33/test_library_search_option_follows_two_names_in_order": _LIBRARY_MAPS,
    "ch33/test_library_search_option_overrides_map_default_order": _LIBRARY_MAPS,
    "ch33/test_nested_library_map_includes_restore_the_containing_directory": _LIBRARY_MAPS,
}
REPEATED_STOP = "ch20/test_stop_suspends_each_call_and_resumes_same_tick"
DEFAULT_LEVEL = "ch20/test_control_diagnostic_argument_defaults_to_one"
ANGLE_INCLUDE = "ch22/test_angle_include_search_uses_only_standard_files"
DEFAULT_KEYWORDS = "ch22/test_selected_default_keyword_set_controls_bit"
# Only these two self-contained inputs were reviewed for host execution.
# Recheck the source before updating a digest, even for a comment change.
SYSTEM_SOURCES = {
    "ch20/test_system_call_null_command": "171d71e2e8339240f1948a0593ac534878c58c51ec966c5739720d803eb47639",
    "ch20/test_system_call_status": "deb3921a6e37915ee46c2006b3ca000cba57c2c7f9c0d28d2dcace696ecd2b2f",
}
SPECIAL_OPTIONS = {
    **dict.fromkeys(SYSTEM_SOURCES, "--allow-system"),
    REPEATED_STOP: "--stop=suspend",
    DEFAULT_LEVEL: "--stop=suspend",
    ANGLE_INCLUDE: "--isystem",
    DEFAULT_KEYWORDS: "--keywords=1364-2005",
    "ch20/test_assertcontrol_callbacks_system": "--code-coverage=assertion",
    "ch40/test_vpi_covered_count_assertion_successes": "--code-coverage=assertion",
    "ch40/test_vpi_covered_count_fsm_state_sum": "--code-coverage=fsm",
    "ch37/test_vpi_delay_source_and_effective": "--vpi-delays",
    "ch37/test_vpi_handle_creating_routines": "--vpi-delays",
    "ch37/test_vpi_intermod_path_delays": "--vpi-delays",
    "ch37/test_vpi_indexed_ports_and_input_delays": "--vpi-delays",
    "ch38/test_38_extra_intermod_delays": "--vpi-delays",
    "ch38/test_vpi_gate_delays": "--vpi-delays",
    "ch38/test_vpi_put_delays_primitive_counts": "--vpi-delays",
}
UNSUPPORTED = re.compile(r"error: unsupported: (.*)")
MISSING_SOLVER = re.compile(
    r"^(?:[^\n]*: )?error: ([^\n]*) \[kirima-randomize-no-solver\](?:[ \t]|$)",
    re.MULTILINE,
)
SDF_LABEL_PROBES = {
    "ch6/test_parameter_and_specparam_override_mechanisms",
    "ch32/test_sdf_backannotates_all_timing_values",
    "ch32/test_sdf_label_recomputes_delay_expression",
    "ch32/test_sdf_label_specparam",
}
SDF_LABEL_WARNING = re.compile(
    r"^.*: warning: LABEL \w+: specparams are not annotated \(IEEE 1800-2023 32\.4\.3\)",
    re.MULTILINE,
)
SDF_PORT_WARNING = re.compile(
    r"^.*: warning: PORT u2\.i: test_sdf_port_delay\.u2 has no load point i: "
    r"only an input(?: or inout)? port between nets with no driver inside is one "
    r"\(IEEE 1800-2023 32\.4\.4\); not annotated",
    re.MULTILINE,
)
SDF_CONFIG_ERROR = re.compile(
    r'\$sdf_annotate: config_file "empty_config\.cfg": kirimasim reads no configuration file'
    r' \[test_sdf_empty_config_file_annotates_like_an_omitted_one @ 0ns\]',
)
STACKTRACE_TESTS = {ROOT / "tests" / (case + ".sv"): case for case in run_stacktrace.CASES}
STACKTRACE_FRAME = re.compile(r"([\w$]+(?:\.[\w$]+)*) \((?:.+:\d+|\?)\)")
# The seconds that the compiler may take for one C file and kirimasim for one
# test.
C_BUILD_TIMEOUT = 60
RUN_TIMEOUT = 120
# The shortest beginning of a directory that neutral() takes for a cut path.
CUT = 8


def qualify_negative_timing(kirimasim: str) -> bool:
    """Whether NEGATIVE_TIMING_PROBE leaves the delayed references at 10
    without NEGATIVE_TIMING_OPTION and delays them with it."""
    edges = []
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "negative_timing_mode.sv"
        source.write_text(NEGATIVE_TIMING_PROBE, encoding="utf-8")
        for options in ((), (NEGATIVE_TIMING_OPTION,)):
            try:
                r = subprocess.run([kirimasim, *options, source.name], cwd=tmp,
                                   capture_output=True, text=True, errors="replace", timeout=25)
            except (OSError, subprocess.TimeoutExpired):
                return False
            line = NEGATIVE_TIMING_LINE.fullmatch(r.stdout.strip())
            if r.returncode or line is None:
                return False
            edges.append((int(line[1]), int(line[2])))
    (setup, recovery), (delayed_setup, delayed_recovery) = edges
    return (setup, recovery) == (10, 10) and 10 < delayed_setup < delayed_recovery


def header_field(test: Path, name: str) -> str | None:
    header = re.search(r"/\*(.*?)\*/", test.read_text(encoding="utf-8"), re.DOTALL)
    if not header:
        return None
    m = re.search(rf"^:{name}:\s*(.*)$", header.group(1), re.MULTILINE)
    return m.group(1).strip() if m else None


def expected_output(test: Path) -> str | None:
    return suite_results.expected_output(test, "kirimasim")


def simulation_tests(tests: list[Path]) -> list[Path]:
    """The tests that a simulator runs. A test with :type: formal names a
    :formal_case: and belongs to tools/run_sby.py; it has no expected output,
    so counting it as a simulation failure would be wrong."""
    return [test for test in tests if header_field(test, "type") != "formal"]


def expectation_of_other_simulator(test: Path) -> str | None:
    """The simulator whose own expected output the test records, when the test
    records none for kirimasim. Such a test is a known difference, not a
    failure, because its output was recorded for another simulator."""
    fields = suite_results.header(test)
    if any(name in fields for name in suite_results.expected_fields("kirimasim")):
        return None
    return next((other for other in suite_results.SIMULATORS
                 if other != "kirimasim"
                 and f"{suite_results.EXPECTED}_{other}" in fields), None)


def neutral(text: str, tmp: str | None = None, prefix: Path | None = None) -> str:
    """A reason without the directories of this machine, so that the results
    can be published and compared between machines: a path under the
    repository becomes relative to it, and the temporary directory of the
    test and the directory for temporary files become <tmp>, the directory
    kirimasim is installed in <kirimasim> and the home directory <home>.
    The longest directory is replaced first, as one may lie in another. A
    simulator may cut a long file name short in a message; what is left of a
    directory then, CUT characters or more before a space, a quote, "..." or
    the end of a line, becomes <path>."""
    places = [(str(ROOT) + os.sep, ""), (str(ROOT), ".")]
    for path, name in ((tmp, "<tmp>"), (tempfile.gettempdir(), "<tmp>"),
                       (prefix, "<kirimasim>"), (Path.home(), "<home>")):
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


def install_prefix(kirimasim: str) -> Path | None:
    """The directory kirimasim is installed in: the one above the directory
    of the executable."""
    exe = shutil.which(kirimasim)
    return Path(exe).resolve().parent.parent if exe else None


@functools.lru_cache(maxsize=None)
def c_headers(kirimasim: str) -> Path | None:
    """The directory of kirimasim's C headers: `include` of an installation
    (bin/kirimasim), or src/kernel/include of the source tree that the
    executable was built in."""
    exe = shutil.which(kirimasim)
    if exe is None:
        return None
    parents = Path(exe).resolve().parents
    places = [parents[1] / "include"] if len(parents) > 1 else []
    places += [parent / "src" / "kernel" / "include" for parent in parents]
    return next((place for place in places
                 if all((place / name).is_file() for name in C_HEADERS)), None)


def c_libraries(test: Path, include: Path | None, tmp: str) -> tuple[list[str], str]:
    """Compiles the C code of the test in tmp. Returns the options that load
    it and, if it could not be compiled, why. One file that both fields name
    becomes one library."""
    options, built = [], {}
    for field in C_FIELDS:
        value = header_field(test, field)
        if value is None:
            continue
        if include is None:
            return [], "C build failed: no include directory (see --include)"
        source = (test.parent / value.removeprefix("@")).resolve()
        if source not in built:
            library = Path(tmp).resolve() / f"fixture{len(built)}{LIBRARY_SUFFIX}"
            # A C compiler may only warn about a function that no header
            # declares, and the library then fails to load or fails in the
            # call. It is an error here, so that every compiler agrees.
            compiler = ([os.environ.get("CC", "cc"), "-Werror=implicit-function-declaration"]
                        if source.suffix == ".c" else [os.environ.get("CXX", "c++")])
            undefined = ["-undefined", "dynamic_lookup"] if sys.platform == "darwin" else []
            try:
                b = subprocess.run([*compiler, "-shared", "-fPIC", *undefined, f"-I{include}",
                                    "-o", str(library), str(source)],
                                   capture_output=True, text=True, errors="replace", cwd=tmp,
                                   timeout=C_BUILD_TIMEOUT)
            except subprocess.TimeoutExpired:
                return [], "timed out (C build)"
            if b.returncode != 0:
                error = C_ERROR.search(b.stderr)
                place = f"{Path(error[1]).name}:{error[2]}: " if error and error[1] else ""
                return [], "C build failed" + (f": {place}{error[3]}" if error else "")
            built[source] = library
        options += ([f"--vpi={built[source]}"] if field == "vpi_c"
                    else ["-sv_lib", str(built[source].with_suffix(""))])
    return options, ""


def stacktrace_frames(module: str, lines: list[str]) -> str:
    """Read the innermost-first frames ending with the fixture's module."""
    scopes = []
    for line in lines:
        match = STACKTRACE_FRAME.fullmatch(line)
        if match is None:
            raise ValueError("could not decode a kirimasim stack frame")
        scopes.append(match[1])
    if (not scopes or scopes[-1] != module
            or any(not scope.startswith(module + ".") for scope in scopes[:-1])):
        raise ValueError("stack trace does not end at the fixture's module")
    return ",".join(scope.rsplit(".", 1)[-1] for scope in scopes[:-1]) or "top level"


@functools.lru_cache(maxsize=None)
def option_help(exe: str) -> str:
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run([exe, "--help"], cwd=work, capture_output=True,
                                text=True, errors="replace", timeout=25)
    if result.returncode:
        raise RuntimeError(f"kirimasim --help exited with {result.returncode}")
    return result.stdout + "\n" + result.stderr


def supports(exe: str, option: str) -> bool:
    help_text = option_help(exe)
    name, _, value = option.partition("=")
    if not re.search(r"(?<!\S)" + re.escape(name) + r"(?=[=\s]|$)", help_text):
        return False
    if name == "--stop":
        return bool(re.search(r"--stop=[^\s]*\bsuspend\b", help_text))
    if name == "--code-coverage":
        return bool(re.search(r"\b" + value + r"\b", help_text))
    return True


def run_control(test: Path, exe: str, tmp: str, case: str) -> tuple[str, str]:
    """Check suspension independently of the debugger's presentation."""
    def invoke(commands, *args):
        return subprocess.run([exe, "--stop=suspend", str(test.resolve()), *args],
                              cwd=tmp, input=commands, text=True, errors="replace",
                              capture_output=True, timeout=RUN_TIMEOUT)

    def matches(result, lines):
        return (result.returncode == 0 and result.stdout.splitlines() == lines
                and not re.search(r": (error|fatal): ", result.stderr)
                and not suite_results.judge_run(test, result.returncode, result.stderr))

    expected = expected_output(test).splitlines()
    if case == REPEATED_STOP:
        # The shared transcript includes debugger output. Compare every
        # design line and prove that either stop can terminate the run.
        lines = [line for line in expected
                 if not re.fullmatch(r"\d+ ticks|\*\* Continue \*\*", line)]
        for commands, want in (("finish\n", lines[:1]), ("continue\nfinish\n", lines[:3]),
                               ("continue\ncontinue\n", lines)):
            if not matches(invoke(commands), want):
                return "fail", "stop/resume sequence or simulation time differs"
        return "pass", ""

    for task in ("stop", "finish"):
        args = [] if task == "stop" else ["+finish-control"]
        want = expected if task == "stop" else expected[:1]
        for level in (None, 0, 1, 2):
            extra = [] if level is None else [f"+level={level}"]
            result = invoke("continue\n" if task == "stop" else "", *args, *extra)
            if not matches(result, want):
                return "fail", f"${task} execution sequence differs at level {level}"
            # Omitted and explicit arguments occur on different source lines.
            notices = re.findall(r"(?m)^.*?" + re.escape(test.name) +
                                 r":\d+(?::\d+)?: (\$(?:stop|finish) at .*)$", result.stderr)
            usage = "kirimasim: info: usage " in result.stderr
            if notices != ([] if level == 0 else [f"${task} at 17 ns"]) or usage != (level == 2):
                return "fail", f"${task} diagnostic differs at level {level}"
    return "pass", ""


def run(test: Path, kirimasim: str, prefix: Path | None = None,
        negative_timing: tuple[str, ...] = (), include: Path | None = None,
        allow_system: bool = False) -> tuple[str, str]:
    """The status of the test (pass, fail, known or unsupported) and the
    reason. Whatever goes wrong with one test, such as an error of this
    script, is a failure of that test and does not end the run of the others."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        try:
            status, why = judge(test, kirimasim, tmp, prefix, negative_timing, include, allow_system)
        except Exception as error:   # one test must not end the run
            status, why = "fail", f"runner error: {type(error).__name__}: {error}"
        return status, neutral(why, tmp, prefix)


def judge(test: Path, kirimasim: str, tmp: str, prefix: Path | None = None,
          negative_timing: tuple[str, ...] = (), include: Path | None = None,
          allow_system: bool = False) -> tuple[str, str]:
    negative = header_field(test, "negative_timing") == "enabled"
    if negative and not negative_timing:
        return "unsupported", "requires a negative timing check option"
    try:
        case = suite_results.test_id(test)
    except ValueError:
        case = None
    if case in DEDICATED_SETUP:
        return "unsupported", DEDICATED_SETUP[case]
    path = test.resolve()
    option = SPECIAL_OPTIONS.get(case)
    if case in SYSTEM_SOURCES:
        if not allow_system:
            return "unsupported", "requires explicit --allow-system on a trusted isolated host"
        source = path.read_bytes()
        if hashlib.sha256(source).hexdigest() != SYSTEM_SOURCES[case]:
            return "fail", "unreviewed $system input"
        path = Path(tmp) / test.name
        path.write_bytes(source)
        shutil.copyfile(test.with_suffix(".expected"), path.with_suffix(".expected"))
        test = path
    if option and not supports(kirimasim, option):
        return "unsupported", f"requires kirimasim {option}"
    if case in (REPEATED_STOP, DEFAULT_LEVEL):
        return run_control(test, kirimasim, tmp, case)
    libraries, why = c_libraries(test, include or c_headers(kirimasim), tmp)
    if why:
        return "fail", why
    sources, include_dirs = suite_results.files(test)
    top = suite_results.top_module(test)
    fields = suite_results.header(test)
    args = suite_results.run_args(test)
    compilation_unit = fields.get("compilation_unit")
    if "--compilation-unit=single" in args:
        compilation_unit = "single"
        args.remove("--compilation-unit=single")
    if "--compilation-unit=per-file" in args:
        compilation_unit = "per-file"
        args.remove("--compilation-unit=per-file")
    options = ["--single-unit"] if compilation_unit == "single" else []
    if fst_file := fields.get("fst_file"):
        options.append(f"--wave={fst_file}")
    if negative:
        options.extend(negative_timing)
    if any(arg.split("=", 1)[0] == "--allow-system" for arg in args):
        return "fail", "--allow-system cannot be set by test metadata"
    if case == ANGLE_INCLUDE:
        fixture = path.parent / "angle_include_search"
        shutil.copytree(fixture / "working", tmp, dirs_exist_ok=True)
        include_dirs = [fixture / "user"]
        options.append(f"--isystem={fixture / 'standard'}")
    elif option:
        if option == "--code-coverage=fsm":
            args.remove("--fsm-coverage")
        options.append(option)
    try:
        if case == DEFAULT_KEYWORDS:
            control = subprocess.run([kirimasim, "--keywords=1800-2023", str(path)],
                                     capture_output=True, text=True, errors="replace", cwd=tmp,
                                     timeout=RUN_TIMEOUT)
            if control.returncode != 2 or not re.search(
                    re.escape(test.name) + r":\d+:\d+: error:", control.stderr):
                return "fail", "SystemVerilog keyword control did not reject the identifier"
        r = subprocess.run([kirimasim, *[f"+incdir+{d}" for d in include_dirs],
                            *[f"+define+{d}" for d in suite_results.defines(test)],
                            *options, *libraries,
                            *([f"--top={top}"] if top else []),
                            *map(str, sources), str(path),
                            *args],
                           capture_output=True, text=True, errors="replace", cwd=tmp,
                           timeout=RUN_TIMEOUT)
    except subprocess.TimeoutExpired:
        return "fail", "timed out"
    # A run that a signal ended is a failure whatever it printed before, and
    # it did not reject an illegal design.
    if r.returncode < 0:
        return "fail", f"crashed (signal {-r.returncode})"
    unsupported = UNSUPPORTED.search(r.stderr)
    missing_solver = MISSING_SOLVER.search(r.stderr)
    if header_field(test, "should_fail_because") is not None:
        if r.returncode == 2 and missing_solver:
            return "fail", "illegal design reached a randomization call that requires the solver"
        if r.returncode == 2 and unsupported:
            return "unsupported", unsupported.group(1).strip()
        # kirimasim rejects a design with exit code 2.
        if r.returncode not in (0, 2):
            return "fail", f"exit code {r.returncode}, expected 2"
        ok, why = suite_results.judge_illegal(test, r.returncode == 0, r.stderr)
        return ("pass" if ok else "fail"), why
    norm = subprocess.run([sys.executable, str(NORMALIZE)], input=r.stdout,
                          capture_output=True, text=True).stdout
    unavailable = unsupported or missing_solver
    if r.returncode == 2 and unavailable:
        return "unsupported", unavailable.group(1).strip()
    if r.returncode == 2 and fields.get("requires_vectored_select") == "yes":
        errors = re.findall(r"(?im)(?:^|:\s*)error:\s*([^\n]+)", r.stderr)
        if errors and all(error.strip() == "bit-selects and part-selects of vectored nets are disallowed"
                          for error in errors):
            return "unsupported", "simulator restricts selection on vectored nets"
    errors = re.findall(r"(?m)^(?:[^\n]*: )?(?:error|fatal): ([^\n]+)", r.stderr)
    if r.returncode == 0 and not errors:
        if case in SDF_LABEL_PROBES and SDF_LABEL_WARNING.search(r.stderr):
            return "unsupported", "SDF LABEL annotation of specparams"
        if case == "ch32/test_sdf_port_delay" and SDF_PORT_WARNING.search(r.stderr):
            return "unsupported", "SDF PORT annotation to a load driven by a variable"
    if (case == "ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one"
            and r.returncode == 2 and len(errors) == 1 and SDF_CONFIG_ERROR.fullmatch(errors[0])):
        return "unsupported", "SDF annotation with a named configuration file"
    want = expected_output(test)
    if want is None:
        other = expectation_of_other_simulator(test)
        if other is not None:
            return "known", f"the expected output is recorded with {other}"
        return "fail", "no :expected_stdout:"
    if stacktrace_case := STACKTRACE_TESTS.get(path):
        if r.returncode != 0 or re.search(r": (?:error|fatal): ", r.stderr):
            return "fail", "stacktrace simulation emitted an error or exited unsuccessfully"
        try:
            observations = run_stacktrace.observe(
                stacktrace_case, norm, decode_frames=functools.partial(stacktrace_frames, test.stem))
        except ValueError as error:
            return "fail", str(error)
        norm = "\n".join(observations) + "\n"
    if norm == want:
        why = suite_results.judge_run(test, r.returncode, r.stderr)
        return ("fail" if why else "pass"), why
    err = [l for l in r.stderr.splitlines() if ": error: " in l or ": fatal: " in l]
    # The directories are replaced before the lines are compared and cut
    # short, so that no part of one stays in the reason.
    return "fail", "output differs" + (f" (exit {r.returncode})" if r.returncode else "") + (
        f": {err[0].split(': ', 1)[-1]}" if err
        else ": " + suite_results.first_difference(neutral(norm, tmp, prefix),
                                                   neutral(want, tmp, prefix)))


def main() -> int:
    if sys.version_info < (3, 12):
        raise SystemExit("Python 3.12 or later is required")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    ap.add_argument("--kirimasim", default="kirimasim", help="kirimasim executable")
    ap.add_argument("--allow-system", action="store_true",
                    help="permit the two reviewed $system tests on a trusted isolated host")
    ap.add_argument("--include", type=Path, default=None,
                    help="directory of kirimasim's svdpi.h and vpi_user.h (default: found from "
                         "the executable)")
    ap.add_argument("-j", "--jobs", type=int, default=1, help="number of tests run at once")
    ap.add_argument("--json", type=Path, default=None, help="also write the results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()

    exe = shutil.which(args.kirimasim)
    if exe is None:
        ap.error(f"cannot find {args.kirimasim}")
    exe = str(Path(exe).resolve())   # the tests run in other directories

    tests = simulation_tests(args.tests or suite_results.find_tests())
    include = args.include.resolve() if args.include else c_headers(exe)
    if (any(header_field(t, field) is not None for t in tests for field in C_FIELDS)
            and not (include and all((include / name).is_file() for name in C_HEADERS))):
        ap.error("cannot find kirimasim's svdpi.h, vpi_user.h and sv_vpi_user.h; name their "
                 "directory with --include")
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("kirimasim") if args.json else None
    prefix = install_prefix(exe)
    negative_timing = ()
    if (any(header_field(t, "negative_timing") == "enabled" for t in tests)
            and qualify_negative_timing(exe)):
        negative_timing = (NEGATIVE_TIMING_OPTION,)
    failed = unsupported = known = 0
    statuses = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(
            lambda t: run(t, exe, prefix, negative_timing, include, args.allow_system), tests)
        for t, (status, why) in zip(tests, results):
            name = t.relative_to(ROOT) if t.is_absolute() else t
            if status == "unsupported":
                unsupported += 1
                print(f"UNSUPPORTED {name}: {why}", flush=True)
            elif status == "known":
                known += 1
                print(f"KNOWN {name}: {why}", flush=True)
            elif status == "fail":
                failed += 1
                print(f"FAIL {name}: {why}", flush=True)
            statuses[suite_results.test_id(t)] = (status, why)
    print(f"{len(tests) - failed - unsupported - known}/{len(tests) - known} tests match"
          + (f"; {known} known differences not counted" if known else "")
          + (f"; {unsupported} unsupported by the simulator or runner" if unsupported else ""))
    if args.json:
        suite_results.write(args.json, "kirimasim", "kirimasim",
                            suite_results.tool_version([exe, "--version"]), statuses,
                            inputs=inputs, runner_sha256=runner_hash,
                            configuration={"negative_timing_qualified": bool(negative_timing),
                                           "allow_system": args.allow_system})
    return 1 if failed or unsupported else 0


if __name__ == "__main__":
    sys.exit(main())
