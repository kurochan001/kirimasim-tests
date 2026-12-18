"""A simulation runner must not judge a formal test, and a test whose expected
output is recorded only with another simulator is a known difference rather
than a failure (issues #13 and #14 of 2026-10-28). Ghost's runner selects
the same way (issue #22).

A run or a compiler that a signal ends is a failure whatever it printed, a
build that hangs times out, no test ends the run of the others, and no reason
names a directory of the machine (2026-11-12)."""

import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import run_ghost
import run_icarus
import run_kirimasim
import run_lyra
import run_verilator
import run_xezim


RUNNERS = (run_ghost, run_icarus, run_kirimasim, run_lyra, run_verilator, run_xezim)


def fake_tool(path, stdout="", stderr="", code=0, signal=None, sleep=0, before=""):
    """An executable that stands for a simulator: it runs the Python lines of
    `before`, waits `sleep` seconds, prints `stdout` and `stderr`, in which
    {test} is its last argument, {home} the home directory and {cwd} the
    directory it runs in, and then ends with `code`, or by `signal`."""
    end = f"os.kill(os.getpid(), {signal})" if signal else f"sys.exit({code})"
    path.write_text(f"#!{sys.executable}\n"
                    "import os, sys, time\nfrom pathlib import Path\n"
                    f"{before}\ntime.sleep({sleep})\n"
                    "places = dict(test=sys.argv[-1], home=Path.home(), cwd=os.getcwd())\n"
                    f"sys.stdout.write({stdout!r}.format(**places))\n"
                    f"sys.stderr.write({stderr!r}.format(**places))\n"
                    f"sys.stdout.flush()\nsys.stderr.flush()\n{end}\n", encoding="utf-8")
    path.chmod(0o755)
    return str(path)


def machine_directories():
    """The directories that no reason may name."""
    temp = tempfile.gettempdir()
    return {str(Path.home()), temp, os.path.realpath(temp)}


class SimulationSelectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def make_test(self, name, fields):
        path = self.root / "tests/ch6" / f"{name}.sv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("/*\n" + fields + "\n*/\nmodule test_sample; endmodule\n", encoding="utf-8")
        return path

    def test_every_simulation_runner_skips_formal_tests(self):
        simulation = self.make_test("test_sim", ":type: simulation")
        formal = self.make_test("test_formal", ":type: formal")
        elaboration = self.make_test("test_elaboration", ":type: elaboration")
        for runner in RUNNERS:
            with self.subTest(runner=runner.__name__):
                self.assertEqual(runner.simulation_tests([simulation, formal, elaboration]),
                                 [simulation, elaboration])

    def test_every_simulation_runner_keeps_the_order_of_named_tests(self):
        first = self.make_test("test_first", ":type: simulation")
        second = self.make_test("test_second", ":type: elaboration")
        for runner in RUNNERS:
            with self.subTest(runner=runner.__name__):
                self.assertEqual(runner.simulation_tests([second, first]), [second, first])

    def c_test(self, name, **fields):
        """A test whose C code is named by the fields, and the environment
        of a compiler that only makes the library."""
        compiler = fake_tool(self.root / "cc", before=(
            "source = Path(sys.argv[-1])\n"
            "assert source.is_file() and f'-I{Path(sys.argv[0]).parent}' in sys.argv\n"
            "library = Path(sys.argv[sys.argv.index('-o') + 1])\n"
            "library.write_text(source.name)"))
        test = self.make_test(name, ":type: simulation\n:expected_stdout: {loaded}\n"
                              + "\n".join(f":{field}: @{file}" for field, file in fields.items()))
        for file in fields.values():
            (test.parent / file).touch()
        return test, mock.patch.dict(os.environ, CC=compiler, CXX=compiler)

    def test_kirimasim_builds_and_loads_c_fixtures(self):
        """The simulator prints which library each option loads, by the name of
        the source in it."""
        suffix = run_kirimasim.LIBRARY_SUFFIX
        simulator = fake_tool(self.root / "kirimasim", before=(
            "loaded = []\n"
            "for option, value in zip(sys.argv, sys.argv[1:] + ['']):\n"
            "    if option.startswith('--vpi='): loaded.append('vpi ' + Path(option[6:]).read_text())\n"
            f"    if option == '-sv_lib': loaded.append('dpi ' + Path(value + {suffix!r}).read_text())\n"
            "print(*loaded, sep=', ')"))
        for fields, want in (({"dpi_c": "a.c"}, "dpi a.c"), ({"vpi_c": "a.c"}, "vpi a.c"),
                             ({"dpi_c": "a.cpp"}, "dpi a.cpp"),
                             ({"dpi_c": "a.c", "vpi_c": "a.c"}, "vpi a.c, dpi a.c"),
                             ({"dpi_c": "a.c", "vpi_c": "b.c"}, "vpi b.c, dpi a.c")):
            test, compiler = self.c_test("test_c", **fields)
            test.write_text(test.read_text(encoding="utf-8").replace("{loaded}", want), encoding="utf-8")
            with self.subTest(fields=fields), compiler:
                self.assertEqual(run_kirimasim.run(test, simulator, include=self.root), ("pass", ""))

    def test_kirimasim_c_code_that_does_not_build_fails_without_a_run(self):
        test, _ = self.c_test("test_broken", vpi_c="broken.c")
        simulator = fake_tool(self.root / "kirimasim", before=f"Path({str(self.root / 'ran')!r}).touch()")
        error = "{test}:7:3: error: use of undeclared identifier 'vpiPackage'\n"
        broken = fake_tool(self.root / "broken", stderr="{test}:7:3: note: first\n" + error, code=1)
        silent = fake_tool(self.root / "silent", code=1)
        slow = fake_tool(self.root / "slow", sleep=30)
        for compiler, include, why in (
            (broken, self.root, "C build failed: broken.c:7: use of undeclared identifier 'vpiPackage'"),
            (silent, self.root, "C build failed"),
            (slow, self.root, "timed out (C build)"),
            (broken, None, "C build failed: no include directory (see --include)"),
        ):
            with (self.subTest(why=why), mock.patch.dict(os.environ, CC=compiler),
                  mock.patch.object(run_kirimasim, "C_BUILD_TIMEOUT", 1 if compiler == slow else 60)):
                self.assertEqual(run_kirimasim.run(test, simulator, include=include), ("fail", why))
        self.assertFalse((self.root / "ran").exists())

    def test_kirimasim_finds_its_c_headers(self):
        """In an installation and in the source tree of a build, only when all
        the headers are there."""
        for number, (executable, headers) in enumerate((
                ("bin/kirimasim", "include"),
                ("build/release/src/driver/kirimasim", "src/kernel/include"))):
            tree = self.root / f"tree{number}"
            (tree / executable).parent.mkdir(parents=True)
            exe = fake_tool(tree / executable)
            (tree / headers).mkdir(parents=True)
            for name in run_kirimasim.C_HEADERS:
                run_kirimasim.c_headers.cache_clear()
                self.assertIsNone(run_kirimasim.c_headers(exe))
                (tree / headers / name).touch()
            run_kirimasim.c_headers.cache_clear()
            self.assertEqual(run_kirimasim.c_headers(exe), tree / headers)
        self.assertIsNone(run_kirimasim.c_headers(str(self.root / "absent")))

    def test_kirimasim_vectored_selection_restriction_is_scoped(self):
        fields = ":type: simulation\n:expected_stdout: matches"
        optional = self.make_test("test_optional", fields + "\n:requires_vectored_select: yes")
        required = self.make_test("test_required", fields)
        diagnostic = "{test}:3:1: error: bit-selects and part-selects of vectored nets are disallowed\n"
        restricted = fake_tool(self.root / "restricted", stderr=diagnostic, code=2)
        mixed_errors = fake_tool(self.root / "mixed", stderr=diagnostic + "error: syntax\n", code=2)
        self.assertEqual(run_kirimasim.run(optional, restricted)[0], "unsupported")
        self.assertEqual(run_kirimasim.run(required, restricted)[0], "fail")
        self.assertEqual(run_kirimasim.run(optional, mixed_errors)[0], "fail")


class OtherSimulatorExpectationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def make_test(self, name, fields):
        path = self.root / "tests/ch6" / f"{name}.sv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("/*\n" + fields + "\n*/\nmodule test_sample; endmodule\n", encoding="utf-8")
        return path

    def test_other_simulator_expectation_is_named(self):
        test = self.make_test("test_other",
                              ":type: simulation\n:expected_stdout_verilator: value")
        self.assertEqual(run_kirimasim.expectation_of_other_simulator(test), "verilator")
        self.assertIsNone(run_kirimasim.expectation_of_other_simulator(
            self.make_test("test_own", ":type: simulation\n:expected_stdout_kirimasim: mine")))

    def test_generic_expectation_leaves_no_other_simulator(self):
        test = self.make_test("test_generic",
                              ":type: simulation\n:expected_stdout: value")
        self.assertIsNone(run_kirimasim.expectation_of_other_simulator(test))

    def test_own_expectation_wins_over_another_simulator(self):
        test = self.make_test("test_both",
                              ":type: simulation\n:expected_stdout_kirimasim: mine\n"
                              ":expected_stdout_verilator: theirs")
        self.assertIsNone(run_kirimasim.expectation_of_other_simulator(test))


class GhostSetupTests(unittest.TestCase):
    def test_generic_runner_reports_missing_prerequisites_without_invoking_ghost(self):
        for case, explanation in (
            ("ch33/test_config_precompiled_cells", "requires separate library compilation and binding"),
            ("ch33/test_illegal_library_map_same_priority_file_match", "requires ordered library maps"),
            ("ch20/test_stop_suspends_each_call_and_resumes_same_tick", "requires interactive resume"),
            ("ch22/test_angle_include_search_uses_only_standard_files", "requires staged standard include paths"),
            ("ch22/test_selected_default_keyword_set_controls_bit", "requires a selected default keyword set"),
            ("ch5/test_tool_system_function_raw_simulation_time", "has an expected output specific to another simulator"),
        ):
            test = run_ghost.ROOT / "tests" / (case + ".sv")
            with (self.subTest(test=case),
                  mock.patch.object(run_ghost.subprocess, "run") as simulation):
                self.assertEqual(run_ghost.run(test, "ghost", None, {}),
                                 ("unsupported", explanation))
                simulation.assert_not_called()


class KirimasimClassificationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def make_test(self, name, fields):
        path = self.root / "tests/ch6" / f"{name}.sv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("/*\n:type: simulation\n" + fields + "\n*/\n"
                        "module test_sample; endmodule\n", encoding="utf-8")
        return path

    def simulator(self, **result):
        return fake_tool(self.root / "kirimasim", **result)

    def run_test(self, test, **result):
        return run_kirimasim.run(test, self.simulator(**result))

    def test_unsupported_is_reported_before_a_missing_expectation(self):
        test = self.make_test("test_unsupported", "")
        self.assertEqual(self.run_test(test, stderr="error: unsupported: later\n", code=2),
                         ("unsupported", "later"))

    def test_unsupported_is_not_hidden_by_matching_output(self):
        test = self.make_test("test_unsupported_match", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, stdout="value\n",
                                       stderr="error: unsupported: later\n", code=2),
                         ("unsupported", "later"))

    def test_sdf_capability_diagnostics_are_scoped_to_the_probe(self):
        label_warning = ("label.sdf:3:18: warning: LABEL D: specparams are not annotated "
                         "(IEEE 1800-2023 32.4.3) [test @ 0ns]\n")
        parse_error = "label.sdf:3:18: error: expected a delay value\n"
        config_error = ('{test}:1: error: $sdf_annotate: config_file "empty_config.cfg": '
                        'kirimasim reads no configuration file '
                        '[test_sdf_empty_config_file_annotates_like_an_omitted_one @ 0ns]\n')
        port_warning = ("test_sdf_port_delay.sdf:4:7: warning: PORT u2.i: "
                        "test_sdf_port_delay.u2 has no load point i: only an input port between nets "
                        "with no driver inside is one (IEEE 1800-2023 32.4.4); not annotated\n")
        for case, code, stderr, status in (
                ("ch32/test_sdf_label_specparam", 0, label_warning, "unsupported"),
                ("ch32/test_sdf_label_specparam", 2, label_warning + parse_error, "fail"),
                ("ch32/test_sdf_label_specparam", 2, parse_error, "fail"),
                ("ch32/test_sdf_iopath_absolute", 0, label_warning, "fail"),
                ("ch32/test_sdf_port_delay", 0, port_warning, "unsupported"),
                ("ch32/test_sdf_port_delay", 0,
                 port_warning.replace("input port", "input or inout port"), "unsupported"),
                ("ch32/test_sdf_port_delay_net_to_net", 0, port_warning, "fail"),
                ("ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one",
                 2, config_error, "unsupported"),
                ("ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one",
                 2, config_error + parse_error, "fail")):
            with self.subTest(case=case, stderr=stderr):
                test = run_kirimasim.ROOT / "tests" / (case + ".sv")
                self.assertEqual(self.run_test(test, code=code, stderr=stderr)[0], status)

    def test_negative_timing_tests_are_unsupported_without_running(self):
        enabled = self.make_test("test_negative", ":expected_stdout: value\n"
                                 ":negative_timing: enabled")
        plain = self.make_test("test_plain", ":expected_stdout: value")
        marker = self.root / "ran"
        before = f"Path({str(marker)!r}).write_text('x')"
        self.assertEqual(self.run_test(enabled, stdout="value\n", before=before),
                         ("unsupported", "requires a negative timing check option"))
        self.assertFalse(marker.exists())
        self.assertEqual(self.run_test(plain, stdout="value\n")[0], "pass")

    def test_negative_timing_tests_run_with_a_qualified_option(self):
        enabled = self.make_test("test_negative", ":expected_stdout: value\n"
                                 ":negative_timing: enabled")
        plain = self.make_test("test_plain", ":expected_stdout: value")
        option = run_kirimasim.NEGATIVE_TIMING_OPTION
        simulator = self.simulator(stdout="value\n", before=(
            f"Path({str(self.root / 'args')!r}).open('a').write(repr(sys.argv[1:]) + '\\n')"))
        for test in (enabled, plain):
            self.assertEqual(run_kirimasim.run(test, simulator, negative_timing=(option,))[0], "pass")
        enabled_args, plain_args = map(eval, (self.root / "args").read_text().splitlines())
        self.assertIn(option, enabled_args)
        self.assertNotIn(option, plain_args)

    def test_negative_timing_option_is_qualified_by_both_controls(self):
        option = run_kirimasim.NEGATIVE_TIMING_OPTION
        for default, delayed, qualified in (
                ("setup=10 recovery=10", "setup=13 recovery=14", True),   # kirimasim
                ("setup=10 recovery=10", "setup=12 recovery=13", True),   # one unit less
                ("setup=10 recovery=10", "setup=10 recovery=10", False),  # option ignored
                ("setup=13 recovery=14", "setup=13 recovery=14", False),  # delays by default
                ("setup=10 recovery=10", "setup=14 recovery=13", False),  # wrong order
                ("setup=10 recovery=10", "", False)):                     # option rejected
            with self.subTest(default=default, delayed=delayed):
                simulator = fake_tool(self.root / f"kirimasim_{len(delayed)}_{qualified}", before=(
                    f"print({delayed!r} if {option!r} in sys.argv else {default!r}); "
                    f"sys.exit(0 if {delayed!r} or {option!r} not in sys.argv else 2)"))
                self.assertEqual(run_kirimasim.qualify_negative_timing(simulator), qualified)

    def test_dedicated_setup_tests_are_unsupported_without_running(self):
        self.assertEqual(len(run_kirimasim.DEDICATED_SETUP), 21)
        for case, explanation in run_kirimasim.DEDICATED_SETUP.items():
            test = run_kirimasim.ROOT / "tests" / (case + ".sv")
            self.assertTrue(test.is_file(), case)
            with (self.subTest(test=case),
                  mock.patch.object(run_kirimasim.subprocess, "run") as simulation):
                self.assertEqual(run_kirimasim.run(test, "kirimasim"), ("unsupported", explanation))
                simulation.assert_not_called()

    def test_library_map_tests_that_do_not_depend_on_the_maps_still_run(self):
        for case in ("ch33/test_annex_library_map_path_lists",
                     "ch33/test_annex_library_map_source_boundary"):
            test = run_kirimasim.ROOT / "tests" / (case + ".sv")
            self.assertIn(".map", run_kirimasim.suite_results.header(test)["files"])
            self.assertNotIn(case, run_kirimasim.DEDICATED_SETUP)

    def test_legal_run_reports_a_missing_randomization_solver(self):
        test = self.make_test("test_wide_randomize", ":expected_stdout: value")
        marker = "[kirima-randomize-no-solver]"
        self.assertEqual(self.run_test(
            test, stderr="{test}:4: error: randomization needs the solver " + marker + "\n", code=2),
            ("unsupported", "randomization needs the solver"))
        status, _ = self.run_test(test, stderr="warning: " + marker + "\n", code=2)
        self.assertEqual(status, "fail")

    def test_missing_solver_cannot_satisfy_an_illegal_design_check(self):
        test = self.make_test("test_bad_constraint", ":should_fail_because: invalid constraint\n"
                                                   ":expected_stderr_regex: test_bad_constraint\\.sv:4:")
        self.assertEqual(self.run_test(
            test, stderr="{test}:4: error: solver missing [kirima-randomize-no-solver]\n", code=2),
            ("fail", "illegal design reached a randomization call that requires the solver"))

    def test_expectation_of_another_simulator_is_a_known_difference(self):
        test = self.make_test("test_other", ":expected_stdout_verilator: value")
        self.assertEqual(self.run_test(test),
                         ("known", "the expected output is recorded with verilator"))

    def test_missing_expectation_remains_a_failure(self):
        test = self.make_test("test_missing", "")
        self.assertEqual(self.run_test(test), ("fail", "no :expected_stdout:"))

    def test_generic_expectation_passes(self):
        test = self.make_test("test_pass", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, stdout="value\n"), ("pass", ""))

    def test_difference_is_a_failure(self):
        test = self.make_test("test_difference", ":expected_stdout: value")
        status, reason = self.run_test(test, stdout="other\n")
        self.assertEqual(status, "fail")
        self.assertTrue(reason.startswith("output differs"))

    def test_a_crash_after_the_expected_output_is_a_failure(self):
        test = self.make_test("test_crash", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, stdout="value\n", signal=9),
                         ("fail", "crashed (signal 9)"))

    def test_a_crash_on_an_illegal_design_is_a_failure(self):
        test = self.make_test("test_illegal", ":should_fail_because: bad\n"
                                              ":expected_stderr_regex: test_illegal\\.sv:3:")
        self.assertEqual(self.run_test(test, stderr="{test}:3:1: error: bad\n", signal=9),
                         ("fail", "crashed (signal 9)"))
        self.assertEqual(self.run_test(test, stderr="{test}:3:1: error: bad\n", code=2),
                         ("pass", ""))

    def test_a_reason_names_no_directory_of_the_machine(self):
        test = self.make_test("test_places", ":expected_stdout: value")
        status, reason = self.run_test(
            test, stdout="other\n", stderr="{test}:3:1: error: no {home}/a.svh in {cwd}\n", code=1)
        self.assertEqual(status, "fail")
        self.assertIn("<home>/a.svh in <tmp>", reason)
        for directory in machine_directories():
            self.assertNotIn(directory, reason)

    def test_a_path_in_the_output_is_replaced_before_the_line_is_cut(self):
        test = self.make_test("test_long", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, stdout="{home}/" + "d/" * 40 + "a.sv:3\n"),
                         ("fail", "output differs: line 1 is '<home>/" + "d/" * 25
                                  + "...', expected 'value'"))

    def test_an_error_of_the_runner_fails_only_that_test(self):
        test = self.make_test("test_error", ":expected_stdout: value")
        with mock.patch.object(run_kirimasim, "judge",
                               side_effect=RuntimeError(f"cannot read {Path.home()}/x")):
            self.assertEqual(run_kirimasim.run(test, self.simulator()),
                             ("fail", "runner error: RuntimeError: cannot read <home>/x"))


class IcarusJudgingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.bin = self.root / "bin"
        self.bin.mkdir()

    def make_test(self, name, fields):
        path = self.root / "tests/ch6" / f"{name}.sv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("/*\n:type: simulation\n" + fields + "\n*/\n"
                        "module test_sample; endmodule\n", encoding="utf-8")
        return path

    def run_test(self, test, compiler=None, simulation=None):
        fake_tool(self.bin / "iverilog", **(compiler or {}))
        fake_tool(self.bin / "vvp", **(simulation or {}))
        return run_icarus.run(test, self.bin, run_icarus.install_prefix(self.bin))

    def test_the_expected_output_passes(self):
        test = self.make_test("test_pass", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, simulation=dict(stdout="value\n")), (True, ""))

    def test_a_crash_after_the_expected_output_is_a_failure(self):
        test = self.make_test("test_crash", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, simulation=dict(stdout="value\n", signal=9)),
                         (False, "crashed (signal 9)"))

    def test_a_compiler_that_crashes_does_not_reject_an_illegal_design(self):
        test = self.make_test("test_illegal", ":should_fail_because: bad\n"
                                              ":expected_stderr_regex: test_illegal\\.sv:3:")
        message = "{test}:3: error: bad\n"
        self.assertEqual(self.run_test(test, compiler=dict(stderr=message, signal=9)),
                         (False, "compiler crashed (signal 9)"))
        self.assertEqual(self.run_test(test, compiler=dict(stderr=message, code=1)), (True, ""))

    def test_a_compiler_that_fails_without_a_message_is_a_failure(self):
        test = self.make_test("test_silent", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, compiler=dict(code=1)), (False, "compile failed: "))

    def test_a_compiler_that_hangs_times_out(self):
        test = self.make_test("test_hang", ":expected_stdout: value")
        start = time.monotonic()
        with mock.patch.object(run_icarus, "COMPILE_TIMEOUT", 1):
            self.assertEqual(self.run_test(test, compiler=dict(sleep=60)),
                             (False, "timed out (compile)"))
        self.assertLess(time.monotonic() - start, 30)

    def test_a_reason_names_no_directory_of_the_machine(self):
        test = self.make_test("test_places", ":expected_stdout: value")
        ok, reason = self.run_test(
            test, compiler=dict(stderr="{test}:3: error: no {home}/a.svh in {cwd}\n", code=1))
        self.assertFalse(ok)
        self.assertIn("test_places.sv:3: error: no <home>/a.svh in ", reason)
        for directory in machine_directories():
            self.assertNotIn(directory, reason)

    def test_a_path_in_the_output_is_replaced_before_the_line_is_cut(self):
        test = self.make_test("test_long", ":expected_stdout: value")
        ok, reason = self.run_test(
            test, simulation=dict(stdout="SORRY: {home}/" + "d/" * 40 + "a.sv:3: no\n"))
        self.assertEqual((ok, reason), (False, "output differs: line 1 is 'SORRY: <home>/"
                                               + "d/" * 21 + "d...', expected 'value'"))

    def test_a_path_that_the_simulator_cut_short_is_replaced(self):
        root = str(run_icarus.ROOT)
        for runner in (run_icarus, run_verilator, run_kirimasim, run_lyra):
            with self.subTest(runner=runner.__name__):
                # The repository may lie in the home directory, as on a CI
                # runner, where the home directory is replaced first.
                with mock.patch.object(Path, "home", return_value=Path("/no-such-home")):
                    self.assertEqual(runner.neutral(f"WARNING: {root[:len(root) - 3]} Invalid value"),
                                     "WARNING: <path> Invalid value")
                cut = runner.neutral(f"WARNING: {root[:len(root) - 3]} Invalid value")
                self.assertNotIn(str(Path.home()), cut)
                self.assertNotIn(root[:len(root) - 3], cut)
                self.assertEqual(runner.neutral(f"is '{str(Path.home())[:9]}...', expected"),
                                 "is '<path>...', expected")
                self.assertEqual(runner.neutral(f"{root}/tests/a.sv {root[:7]} /usr/lib"),
                                 f"tests/a.sv {root[:7]} /usr/lib")

    def test_the_directories_of_the_test_and_of_the_simulator_are_replaced(self):
        prefix = Path("/opt/simulator/1.0")
        text = run_icarus.neutral(f"{run_icarus.ROOT}/tests/ch6/a.sv:3: {prefix}/lib/b.v /scratch/t/a",
                                  "/scratch/t", prefix)
        self.assertEqual(text, "tests/ch6/a.sv:3: <icarus>/lib/b.v <tmp>/a")

    def test_an_error_of_the_runner_fails_only_that_test(self):
        test = self.make_test("test_error", ":expected_stdout: value")
        with mock.patch.object(run_icarus, "judge", side_effect=IndexError("list index")):
            self.assertEqual(run_icarus.run(test, self.bin),
                             (False, "runner error: IndexError: list index"))


class VerilatorJudgingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def make_test(self, name, fields):
        path = self.root / "tests/ch6" / f"{name}.sv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("/*\n:type: simulation\n" + fields + "\n*/\n"
                        "module test_sample; endmodule\n", encoding="utf-8")
        return path

    def run_test(self, test, build=None, model=None):
        """The fake verilator leaves the fake model where -Mdir says."""
        model_path = fake_tool(self.root / "Vt", **(model or {}))
        copy = ("import shutil\n"
                "obj = Path(sys.argv[sys.argv.index('-Mdir') + 1])\nobj.mkdir()\n"
                f"shutil.copy({model_path!r}, obj / 'Vt')")
        verilator = fake_tool(self.root / "verilator", before=copy, **(build or {}))
        return run_verilator.run(test, verilator, 1)

    def test_the_expected_output_passes(self):
        test = self.make_test("test_pass", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, model=dict(stdout="value\n")), (True, ""))

    def test_a_crash_after_the_expected_output_is_a_failure(self):
        test = self.make_test("test_crash", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, model=dict(stdout="value\n", signal=9)),
                         (False, "crashed (signal 9)"))

    def test_a_compiler_that_crashes_does_not_reject_an_illegal_design(self):
        test = self.make_test("test_illegal", ":should_fail_because: bad\n"
                                              ":expected_stderr_regex: test_illegal\\.sv:3:")
        message = "%Error: {test}:3:1: bad\n"
        self.assertEqual(self.run_test(test, build=dict(stderr=message, signal=9)),
                         (False, "build crashed (signal 9)"))
        self.assertEqual(self.run_test(test, build=dict(stderr=message, code=1)), (True, ""))

    def test_a_build_that_fails_without_a_message_is_a_failure(self):
        test = self.make_test("test_silent", ":expected_stdout: value")
        self.assertEqual(self.run_test(test, build=dict(code=1)), (False, "build failed: "))

    def test_a_build_that_hangs_times_out(self):
        test = self.make_test("test_hang", ":expected_stdout: value")
        start = time.monotonic()
        with mock.patch.object(run_verilator, "BUILD_TIMEOUT", 1):
            self.assertEqual(self.run_test(test, build=dict(sleep=60)),
                             (False, "timed out (build)"))
        self.assertLess(time.monotonic() - start, 30)

    def test_a_model_that_hangs_times_out(self):
        test = self.make_test("test_loop", ":expected_stdout: value")
        with mock.patch.object(run_verilator, "RUN_TIMEOUT", 1):
            self.assertEqual(self.run_test(test, model=dict(sleep=60)), (False, "timed out"))

    def test_a_reason_names_no_directory_of_the_machine(self):
        test = self.make_test("test_places", ":expected_stdout: value")
        ok, reason = self.run_test(
            test, build=dict(stderr="%Error: {test}:3:1: no {home}/a.svh in {cwd}\n", code=1))
        self.assertFalse(ok)
        self.assertIn("test_places.sv:3:1: no <home>/a.svh in ", reason)
        for directory in machine_directories():
            self.assertNotIn(directory, reason)

    def test_a_path_in_the_output_is_replaced_before_the_line_is_cut(self):
        test = self.make_test("test_long", ":expected_stdout: value")
        ok, reason = self.run_test(test, model=dict(stdout="{home}/" + "d/" * 40 + "a.sv:3\n"))
        self.assertEqual((ok, reason), (False, "output differs: line 1 is '<home>/"
                                               + "d/" * 25 + "...', expected 'value'"))

    def test_an_error_of_the_runner_fails_only_that_test(self):
        test = self.make_test("test_error", ":expected_stdout: value")
        with mock.patch.object(run_verilator, "judge", side_effect=IndexError("list index")):
            self.assertEqual(run_verilator.run(test, "verilator", 1),
                             (False, "runner error: IndexError: list index"))


if __name__ == "__main__":
    unittest.main()
