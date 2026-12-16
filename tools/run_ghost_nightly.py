#!/usr/bin/env python3
"""Run the full Ghost Nightly, including fixtures requiring special setup.

The generic runner remains unchanged for existing saved evidence. This
extension handles special setup, timeouts and interpretation checks, and
records its own provenance alongside the base runner hash. Never publish the
private executable path, diagnostic text or profile.
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import run_config_precompiled_cells
import run_ghost as generic
import run_stacktrace
import suite_results
from run_ghost import (ANSI, COMPILER_ERROR, NAME, ROOT, SIMULATION_TIMEOUT_OVERRIDES,
                       expected_output, normalize, qualify_negative_timing, simulation_tests)

# Public reason identifiers distinguish these from ordinary known/unsupported.
CONTESTED = "contested standard reading: verified alternative"
NOT_APPLICABLE = "not applicable: simulator-specific expectation"
# These cases intermittently hit 90 s on parallel Nightly runs. Revisit the
# extra time once solver performance on the CI runners is stable.
NIGHTLY_TIMEOUTS = {
    "ch18/test_constraint_block_all_forms": 180,
    "gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail": 180,
}
CONTESTED_CASES = {
    "ch37/test_vpi_program_scalar_interface_port_relation",
    "ch37/test_vpi_program_array_interface_port_relation",
}
CONTROL_CASES = {
    "ch20/test_control_diagnostic_argument_defaults_to_one",
    "ch20/test_stop_suspends_each_call_and_resumes_same_tick",
}
ANGLE_INCLUDE = "ch22/test_angle_include_search_uses_only_standard_files"
DEFAULT_KEYWORDS = "ch22/test_selected_default_keyword_set_controls_bit"
LIBRARY_CELLS = "ch3/test_library_contains_all_seven_cell_categories"
MAP_BOUNDARY = "ch33/test_annex_library_map_source_boundary"
MAP_PATHS = "ch33/test_annex_library_map_path_lists"
# :files: inventories every dependency, not necessarily every root map.
# Do not also load included maps, or the valid control of a negative test.
MAP_ROOTS = {
    "ch33/test_library_map_include_preserves_its_own_relative_paths":
        ("libmap_relative/maps/main.map",),
    "ch33/test_nested_library_map_includes_restore_the_containing_directory":
        ("libmap_nested/maps/root.map",),
    "ch33/test_library_map_grammar_binds_config_and_local_include_lists":
        ("libmap_grammar/maps/main.map",),
    MAP_PATHS: ("annex_library_map/layout.map",),
    "ch33/test_illegal_library_map_same_priority_file_match":
        ("libmap_ambiguity/conflicting.map",),
    "ch33/test_library_map_reversed_order_changes_selected_cell":
        ("libmap_order/blue.map", "libmap_order/red.map"),
}
LIBLIST_SINGLE = "ch33/test_library_search_option_overrides_map_default_order"
LIBLIST_PAIR = "ch33/test_library_search_option_follows_two_names_in_order"


def invoke(simulator, profile, cwd, arguments, commands=None):
    """Capture diagnostics privately; callers return only public verdicts."""
    return subprocess.run(
        [simulator, *profile["arguments"], *map(str, arguments)],
        cwd=cwd, env={**os.environ, **profile["environment"]},
        input=commands, capture_output=True, text=True, errors="replace", timeout=90)


def check_output(test, result, profile, expected=None):
    """Dedicated positive runs must complete normally, not just print a prefix."""
    if result.returncode != 0:
        return "fail", "dedicated run exited unsuccessfully"
    want = expected_output(test) if expected is None else expected
    if want is None or normalize(result.stdout, profile) != want:
        return "fail", "dedicated run output differs"
    if suite_results.judge_run(test, result.returncode, result.stdout + "\n" + result.stderr):
        return "fail", "dedicated run diagnostic differs"
    return "pass", ""


def map_arguments(test, case):
    fields = suite_results.header(test)
    declared = fields.get("files", "").split()
    names = MAP_ROOTS.get(case, tuple(n for n in declared if Path(n).suffix == ".map"))
    if not names or any(n not in declared for n in names):
        raise ValueError("invalid library map setup")
    sources, _ = suite_results.files(test)
    # Only ordinary include files and explicit include paths are global.
    # Map-local -incdir and nested-map paths must be interpreted by the tool.
    includes = list(dict.fromkeys(
        [(test.parent / n).resolve().parent for n in declared
         if Path(n).suffix in (".vh", ".svh")] +
        [(test.parent / n).resolve() for n in fields.get("incdirs", "").split()
         if case != MAP_PATHS]))
    maps = [arg for n in names for arg in ("--libmap", str((test.parent / n).resolve()))]
    return maps, [*(f"+incdir+{d}" for d in includes),
                  *(f"+define+{d}" for d in suite_results.defines(test)),
                  *map(str, sources), str(test.resolve()), *suite_results.run_args(test)]


def run_maps(test, case, simulator, profile, work):
    maps, sources = map_arguments(test, case)
    base = ["--timescale", "1ns/1ns"]
    top = suite_results.top_module(test)
    top_args = ["-top", top] if top else []
    if case == LIBRARY_CELLS:
        # Exercise the map itself, not a manually translated -v invocation.
        for name, expected in (("mappedProvider", expected_output(test)),
                               ("work", "selected work instead\n")):
            result = invoke(simulator, profile, work,
                            [*base, *maps, "--config", name + ".provider_cfg", *sources])
            verdict = check_output(test, result, profile, expected)
            if verdict[0] != "pass":
                return verdict
        return "pass", ""
    if case == MAP_BOUNDARY:
        for options in ([], *[maps[i:i+2] for i in range(0, len(maps), 2)]):
            verdict = check_output(test, invoke(simulator, profile, work,
                                                [*base, *options, *top_args, *sources]), profile)
            if verdict[0] != "pass":
                return verdict
        return "pass", ""
    if case == MAP_PATHS:
        top_args = ["--config", "work.annex_layout"]
    if case in (LIBLIST_SINGLE, LIBLIST_PAIR):
        # Map order is fixed. Exercise both permutations of the library names.
        orders = [("blueLib", "selected=29 supplemental=61\n")]
        if case == LIBLIST_PAIR:
            orders = [("redLib,blueLib", expected_output(test)),
                      ("blueLib,redLib", "selected=29 supplemental=61\n")]
        for names, expected in orders:
            verdict = check_output(test, invoke(simulator, profile, work,
                                  [*base, *maps, "--liblist", names, *top_args, *sources]),
                                  profile, expected)
            if verdict[0] != "pass":
                return verdict
        return "pass", ""
    result = invoke(simulator, profile, work, [*base, *maps, *top_args, *sources])
    if "should_fail_because" in suite_results.header(test):
        if result.returncode < 0:
            return "fail", "library-map run crashed"
        ok, _ = suite_results.judge_illegal(test, result.returncode == 0,
                                           ANSI.sub("", result.stdout + "\n" + result.stderr))
        return ("pass", "") if ok else ("fail", "required library-map diagnostic absent")
    return check_output(test, result, profile)


def run_precompiled(test, case, simulator, profile, work):
    """Create independent archives, withhold every source, and bind in fresh processes."""
    directory = Path(work)
    fixture_dir = ("precompiled_cells" if case == run_config_precompiled_cells.CASE
                   else "precompiled_transitive")
    mapping = run_config_precompiled_cells.source_libraries(
        test.parent / fixture_dir / "libraries.map")
    base = ["--timescale", "1ns/1ns"]
    archives = []
    copied = []
    for i, (source, library) in enumerate(mapping.items()):
        copy = directory / f"provider{i}.sv"
        shutil.copyfile(source, copy)
        copied.append(copy)
        archive = directory / f"provider{i}.slib"
        result = invoke(simulator, profile, work,
                        [*base, "--compile-only", "--write-library", archive,
                         "-v", f"{library}={copy}"])
        if result.returncode or not archive.is_file() or not archive.stat().st_size:
            return "fail", "separate library compilation failed"
        archives.append(archive)
        copy.unlink()
    top = directory / test.name
    config = directory / "configurations.sv"
    shutil.copyfile(test, top)
    shutil.copyfile(test.parent / fixture_dir / "configurations.sv", config)
    top_archive = directory / "top.slib"
    result = invoke(simulator, profile, work,
                    [*base, "--compile-only", "--write-library", top_archive, top, config])
    if result.returncode or not top_archive.is_file() or not top_archive.stat().st_size:
        return "fail", "separate top/configuration compilation failed"
    top.unlink()
    config.unlink()
    loads = [arg for archive in [*archives, top_archive] for arg in ("--load-library", archive)]
    for name, expected in (("precompiled_crossed", expected_output(test)),
                           ("precompiled_local", "west=a1 east=a2\n")):
        result = invoke(simulator, profile, work, [*base, *loads, "--config", "work." + name])
        verdict = check_output(test, result, profile, expected)
        if verdict[0] != "pass":
            return verdict
    # Omitting a necessary provider, or the configuration archive, must reject.
    for incomplete in (loads[2:], loads[:-2]):
        result = invoke(simulator, profile, work,
                        [*base, *incomplete, "--config", "work.precompiled_crossed"])
        if result.returncode <= 0:
            return "fail", "missing archive control did not reject normally"
    return "pass", ""


def control_events(stdout, expected, simulator):
    """Map debugger-specific markers to the public fixture's abstract records."""
    events = []
    # With piped commands the prompt can share a line with the first $display.
    prompt = Path(simulator).name + "> "
    for line in ANSI.sub("", stdout).splitlines():
        line = line.removeprefix(prompt)
        if line.strip() in expected:
            events.append(line.strip())
        elif re.search(r"Simulation time:\s*(?:7|11|17)\s*ns\b", line):
            tick = re.search(r"Simulation time:\s*(\d+)", line)[1]
            events.append(tick + " ticks")
        elif re.search(r"Continuing simulation", line, re.IGNORECASE):
            events.append("** Continue **")
    return events


def diagnostic_signature(result, task, test, level):
    """Check time, source location and level-two statistics, without publishing them."""
    raw = ANSI.sub("", result.stdout + "\n" + result.stderr)
    notices = [line for line in raw.splitlines() if re.search(r"\$" + task + r"\s+called", line)]
    memory = bool(re.search(r"(?im)^\s*Peak resident memory:", raw))
    cpu = bool(re.search(r"(?im)^\s*CPU time:", raw))
    if memory != (level == 2) or cpu != (level == 2):
        return False, None
    if level == 0:
        return not notices, None
    if len(notices) != 1:
        return False, None
    notice = notices[0]
    # Default and explicit level one must report their own, distinct call sites.
    call = f"${task}" + (";" if level is None else "(level);")
    sites = [i for i, line in enumerate(test.read_text(encoding="utf-8").splitlines(), 1)
             if line.rstrip().endswith(call)]
    location = re.search(r"(?<![\w.])" + re.escape(test.name) + r":(\d+)\b", notice)
    if (not re.search(r"\btime\s+17\b", notice) or not location
            or sites != [int(location[1])]):
        return False, None
    return True, (notice[:location.start(1)] + notice[location.end(1):]).strip()


def run_control(test, case, simulator, profile, work):
    expected = expected_output(test).splitlines()
    base = [str(test.resolve())]
    if case.endswith("test_stop_suspends_each_call_and_resumes_same_tick"):
        options = ["--interactive", "--quiet-all", *base]
        result = invoke(simulator, profile, work, options,
                        "run 100ns\ntime\ncontinue\ntime\ncontinue\n")
        if result.returncode or control_events(result.stdout, expected, simulator) != expected:
            return "fail", "interactive stop/resume sequence differs"
        # Stop the debugger after the second pause without continuing.
        partial = invoke(simulator, profile, work, options,
                         "run 100ns\ntime\ncontinue\ntime\nquit\n")
        if partial.returncode != 0 or control_events(partial.stdout, expected, simulator) != expected[:6]:
            return "fail", "second stop did not suspend independently"
        return "pass", ""
    # --quiet-all suppresses the default $finish notice we need to measure.
    profile = {**profile, "arguments": [a for a in profile["arguments"] if a != "--quiet-all"]}
    for task in ("stop", "finish"):
        notices = {}
        for level in (None, 0, 1, 2):
            options = (["--interactive", *base] if task == "stop"
                       else [*base, "+finish-control"])
            if level is not None:
                options.append(f"+level={level}")
            commands = "run 100ns\ntime\ncontinue\n" if task == "stop" else None
            result = invoke(simulator, profile, work, options, commands)
            want = ([expected[0], "17 ticks", "** Continue **", *expected[1:]]
                    if task == "stop" else expected[:1])
            if result.returncode or control_events(result.stdout, expected, simulator) != want:
                return "fail", "control diagnostic execution sequence differs"
            valid, notice = diagnostic_signature(result, task, test, level)
            if not valid:
                return "fail", "control diagnostic level differs"
            notices[level] = notice
        if notices[None] != notices[1]:
            return "fail", "default diagnostic differs from explicit level one"
    return "pass", ""


def run_special(test, case, simulator, profile):
    with tempfile.TemporaryDirectory() as work:
        try:
            if case in CONTROL_CASES:
                return run_control(test, case, simulator, profile, work)
            if case in run_config_precompiled_cells.CASES:
                return run_precompiled(test, case, simulator, profile, work)
            if case == ANGLE_INCLUDE:
                fixture = test.parent / "angle_include_search"
                # Copy the current-directory marker only; never merge user/standard paths.
                shutil.copytree(fixture / "working", Path(work), dirs_exist_ok=True)
                source = Path(work) / test.name
                shutil.copyfile(test, source)
                result = invoke(simulator, profile, work,
                                ["--isystem", fixture / "standard",
                                 f"+incdir+{fixture / 'user'}", "-top", "include_search_top", source])
                return check_output(test, result, profile)
            if case == DEFAULT_KEYWORDS:
                result = invoke(simulator, profile, work,
                                ["--default-keywords", "1364-2005", "--timescale", "1ns/1ns", test.resolve()])
                verdict = check_output(test, result, profile)
                if verdict[0] != "pass":
                    return verdict
                rejected = invoke(simulator, profile, work,
                                  ["--default-keywords", "1800-2023", test.resolve()])
                return ("pass", "") if rejected.returncode > 0 else ("fail", "current keyword set control did not reject")
            return run_maps(test, case, simulator, profile, work)
        except subprocess.TimeoutExpired:
            return "fail", "dedicated run timed out"
        except (OSError, ValueError):
            return "fail", "dedicated setup or invocation failed"


def contested_alternative(case, want, got, result, test):
    """Never hide crashes, unrelated differences or a resolved interpretation."""
    if case not in CONTESTED_CASES or result.returncode != 0:
        return False
    ledger = json.loads((ROOT / "coverage/interpretation-splits.json").read_text(encoding="utf-8"))
    if not any(e["test"] == case and e["kind"] == "contested"
               and e["status"] == "unresolved" and e["expectation_follows"] == "a"
               for e in ledger["entries"]):
        return False
    marker = "associated interface objects=1 with program owner=1"
    if want.count(marker) != 1 or got != want.replace(marker, "associated interface objects=0 with program owner=0"):
        return False
    return not suite_results.judge_run(test, result.returncode, result.stdout + "\n" + result.stderr)


def run(test: Path, simulator: str, include: Path | None,
        profile: dict, negative_timing: tuple[str, ...] = ()) -> tuple[str, str]:
    """Return a verdict without exposing private compiler or simulator output."""
    fields = suite_results.header(test)
    try:
        case = suite_results.test_id(test)
    except ValueError:
        case = None
    if (case in CONTROL_CASES or case in (ANGLE_INCLUDE, DEFAULT_KEYWORDS)
            or case in run_config_precompiled_cells.CASES
            or any(Path(name).suffix == ".map" for name in fields.get("files", "").split())):
        return run_special(test, case, simulator, profile)
    if ("should_fail_because" not in fields and suite_results.EXPECTED not in fields
            and any(field in fields for field in suite_results.EXPECTED_FIELDS[1:])):
        return "unsupported", NOT_APPLICABLE
    if case in NIGHTLY_TIMEOUTS:
        timeout = NIGHTLY_TIMEOUTS[case]
    elif case in CONTESTED_CASES:
        timeout = SIMULATION_TIMEOUT_OVERRIDES.get(test.resolve(), 90)
    else:
        return generic.run(test, simulator, include, profile, negative_timing)
    options = ()
    if fields.get("negative_timing") == "enabled":
        if not negative_timing:
            return "unsupported", "requires a qualified negative timing option"
        options = negative_timing
    with tempfile.TemporaryDirectory() as tmp:
        lib = []
        source = fields.get("dpi_c") or fields.get("vpi_c")
        if source is not None:
            if include is None:
                return "fail", "C build failed: no include directory (see --include)"
            (Path(tmp) / "sv_vpi_user.h").write_text('#include "vpi_user.h"\n')
            shared = Path(tmp) / "libtest.so"
            undefined = ["-undefined", "dynamic_lookup"] if sys.platform == "darwin" else []
            try:
                build = subprocess.run(
                    [os.environ.get("CC", "cc"), "-shared", "-fPIC", *undefined,
                     "-o", str(shared), str((test.parent / source.removeprefix("@")).resolve()),
                     f"-I{include}", *[f"-I{include / d}" for d in profile["include_subdirs"]],
                     f"-I{tmp}"], capture_output=True, text=True, timeout=60)
            except (OSError, subprocess.TimeoutExpired):
                return "fail", "C build failed or timed out"
            if build.returncode != 0:
                return "fail", "C build failed"
            lib = ["--lib", str(shared)]
        sources, include_dirs = suite_results.files(test)
        top = suite_results.top_module(test)
        try:
            result = subprocess.run(
                [simulator, *profile["arguments"], *options, *lib,
                 *[f"+incdir+{d}" for d in include_dirs],
                 *[f"+define+{d}" for d in suite_results.defines(test)],
                 *(["-top", top] if top else []), *map(str, sources),
                 str(test.resolve()), *suite_results.run_args(test)],
                capture_output=True, text=True, errors="replace", cwd=tmp,
                env={**os.environ, **profile["environment"]}, timeout=timeout)
        except subprocess.TimeoutExpired:
            return "fail", "timed out"
        except OSError:
            return "fail", "could not start the simulator"
    # A matching prefix of output must never turn a crash into a pass.
    if result.returncode < 0:
        return "fail", f"crashed (signal {-result.returncode})"
    messages = ANSI.sub("", result.stdout + result.stderr)
    if result.returncode and fields.get("requires_vectored_select") == "yes":
        errors = COMPILER_ERROR.findall(messages)
        if errors and all("SelectOfVectoredNet" in error and test.name in error for error in errors):
            return "unsupported", "simulator restricts selection on vectored nets"
    if "should_fail_because" in fields:
        ok, why = suite_results.judge_illegal(test, result.returncode == 0, messages)
        # judge_illegal appends the first actual diagnostic for other runners.
        # The regexp comes from the public test; the diagnostic stays private.
        return ("pass" if ok else "fail"), why.split("; the first is:", 1)[0]
    want = expected_output(test)
    if want is None:
        return "fail", "no :expected_stdout:"
    got = normalize(result.stdout, profile)
    if case in run_stacktrace.CASES:
        if run_stacktrace.simulation_failed(result):
            return "fail", "simulation emitted an error or exited unsuccessfully"
        try:
            got = "\n".join(run_stacktrace.observe(case, got)) + "\n"
        except ValueError as error:
            return "fail", str(error)
    if got != want:
        if contested_alternative(case, want, got, result, test):
            return "known", CONTESTED
        return "fail", "output differs" + (
            f" (exit {result.returncode})" if result.returncode else "")
    why = suite_results.judge_run(test, result.returncode, messages)
    return ("fail" if why else "pass"), why


def nightly_digest() -> str:
    """Fingerprint the extension and every additional interpretation/setup input."""
    digest = hashlib.sha256()
    for name in ("tools/run_ghost_nightly.py", "tools/run_config_precompiled_cells.py",
                 "coverage/interpretation-splits.json"):
        digest.update(name.encode() + b"\0")
        digest.update((ROOT / name).read_bytes())
    return digest.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--simulator", required=True, help="private simulator executable")
    ap.add_argument("--profile", required=True, type=Path, help="private runtime profile")
    ap.add_argument("--include", type=Path, help="C API include directory")
    ap.add_argument("-j", "--jobs", type=int, default=1)
    ap.add_argument("--json", type=Path, help="also write public results to this file")
    ap.add_argument("tests", nargs="*", type=Path)
    args = ap.parse_args()
    if args.jobs < 1:
        ap.error("--jobs must be at least 1")
    exe = shutil.which(args.simulator)
    if exe is None:
        ap.error("cannot find the private simulator executable")
    exe = str(Path(exe).resolve())
    try:
        profile_bytes = args.profile.read_bytes()
        profile = json.loads(profile_bytes)
        for key in ("arguments", "environment", "include_subdirs", "trailer",
                    "banner_pattern", "severity_pattern"):
            profile[key]
        re.compile(profile["banner_pattern"])
        re.compile(profile["severity_pattern"])
        if not profile["trailer"]:
            raise ValueError("empty trailer")
        options = profile.get("negative_timing_arguments", [])
        if not isinstance(options, list) or any(not isinstance(option, str) or not option for option in options):
            raise ValueError("invalid negative timing arguments")
    except (OSError, ValueError, KeyError, TypeError):
        ap.error("cannot read a valid private runtime profile")
    include = args.include.resolve() if args.include else None
    tests = simulation_tests(args.tests or suite_results.find_tests())
    inputs = suite_results.fingerprints(tests) if args.json else None
    runner_hash = suite_results.runner_digest("ghost") if args.json else None
    extension_hash = nightly_digest()
    binary_hash = hashlib.sha256(Path(exe).read_bytes()).hexdigest()
    profile_hash = hashlib.sha256(profile_bytes).hexdigest()
    negative_timing = ()
    if options and any(suite_results.header(t).get("negative_timing") == "enabled" for t in tests):
        candidate = tuple(options)
        if qualify_negative_timing(exe, profile, candidate):
            negative_timing = candidate
    failed, unsupported, contested, not_applicable, statuses = 0, 0, 0, 0, {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = pool.map(lambda t: run(t, exe, include, profile, negative_timing), tests)
        for test, (status, why) in zip(tests, results):
            if status == "fail":
                failed += 1
                print(f"FAIL {suite_results.test_id(test)}: {why}", flush=True)
            if status == "known" and why == CONTESTED:
                contested += 1
                print(f"CONTESTED {suite_results.test_id(test)}: {why}", flush=True)
            if status == "unsupported":
                if why == NOT_APPLICABLE:
                    not_applicable += 1
                    print(f"NOT APPLICABLE {suite_results.test_id(test)}: {why}", flush=True)
                else:
                    unsupported += 1
                    print(f"UNSUPPORTED {suite_results.test_id(test)}: {why}", flush=True)
            statuses[suite_results.test_id(test)] = (status, why)
    print(f"{sum(status == 'pass' for status, _ in statuses.values())}/{len(tests)} tests match, "
          f"{unsupported} unsupported, {contested} contested, {not_applicable} not applicable", flush=True)
    if args.json:
        changed = (hashlib.sha256(Path(exe).read_bytes()).hexdigest() != binary_hash
                   or hashlib.sha256(args.profile.read_bytes()).hexdigest() != profile_hash
                   or nightly_digest() != extension_hash
                   or suite_results.runner_digest("ghost") != runner_hash)
        if changed:
            print("Private build or profile changed during execution; results discarded.",
                  file=sys.stderr)
            return 2
        suite_results.write(
            args.json, "ghost", NAME, f"private build {binary_hash[:12]}", statuses,
            inputs=inputs, runner_sha256=runner_hash,
            configuration={"binary_sha256": binary_hash, "profile_sha256": profile_hash,
                           "nightly_runner_sha256": extension_hash,
                           "negative_timing_qualified": bool(negative_timing)})
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
