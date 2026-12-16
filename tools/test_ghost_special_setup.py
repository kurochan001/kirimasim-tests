"""Dedicated Ghost setup and classification checks, using only public fixtures."""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_ghost_nightly as run_ghost
import results_history
import suite_progress
import suite_results


ROOT = suite_results.ROOT
PROFILE = {"arguments": [], "environment": {}, "trailer": "[end]",
           "banner_pattern": r"^never$", "severity_pattern": r"^never$"}


def fixture(case):
    return ROOT / "tests" / (case + ".sv")


class SpecialSetupTests(unittest.TestCase):
    def test_ordinary_tests_delegate_to_the_unchanged_runner(self):
        case = "ch6/test_sample"
        with (mock.patch.object(suite_results, "header", return_value={}),
              mock.patch.object(run_ghost.generic, "run", return_value=("pass", "")) as generic):
            self.assertEqual(run_ghost.run(fixture(case), "private", None, PROFILE), ("pass", ""))
        generic.assert_called_once()

    def test_nightly_provenance_has_a_separate_fingerprint(self):
        self.assertRegex(run_ghost.nightly_digest(), r"^[0-9a-f]{64}$")
        self.assertNotEqual(run_ghost.nightly_digest(), suite_results.runner_digest("ghost"))

    def test_constraint_timeouts_are_scoped_to_the_runner_and_case(self):
        cases = (
            ("ch18/test_constraint_block_all_forms", 90, 180),
            ("gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail", 90, 180),
            ("gen/ch18/test_gen_cross_randreduce_33_signed_dynamic_sum_wide_2_sat_fail_sat", 90, 90),
            ("gen/ch18/test_gen_cross_randreduce_33_unsigned_dynamic_product_wide_3_fail_sat_fail", 180, 180),
        )
        for case, ordinary, nightly in cases:
            for runner, seconds in ((run_ghost.generic, ordinary), (run_ghost, nightly)):
                with self.subTest(case=case, runner=runner.__name__), mock.patch.object(
                        subprocess, "run", side_effect=subprocess.TimeoutExpired("private", seconds)) as execute:
                    self.assertEqual(runner.run(fixture(case), "private", None, PROFILE),
                                     ("fail", "timed out"))
                    execute.assert_called_once()
                    self.assertEqual(execute.call_args.kwargs["timeout"], seconds)

    def test_root_maps_and_order(self):
        for case, expected in run_ghost.MAP_ROOTS.items():
            with self.subTest(case=case):
                maps, _ = run_ghost.map_arguments(fixture(case), case)
                self.assertEqual(maps[::2], ["--libmap"] * len(expected))
                self.assertEqual(maps[1::2], [str(fixture(case).parent / name) for name in expected])

    def test_liblist_both_orders_are_executed(self):
        case = run_ghost.LIBLIST_PAIR
        results = [subprocess.CompletedProcess([], 0, out, "") for out in
                   ("selected=17 supplemental=61\n", "selected=29 supplemental=61\n")]
        with mock.patch.object(run_ghost, "invoke", side_effect=results) as invoke:
            self.assertEqual(run_ghost.run(fixture(case), "private", None, PROFILE), ("pass", ""))
        commands = [call.args[3] for call in invoke.call_args_list]
        self.assertEqual([cmd[cmd.index("--liblist") + 1] for cmd in commands],
                         ["redLib,blueLib", "blueLib,redLib"])

    def test_library_map_failure_is_not_a_skip(self):
        case = "ch33/test_library_map_order_selects_first_matching_cell"
        with mock.patch.object(run_ghost, "invoke",
                               return_value=subprocess.CompletedProcess([], 1, "", "private")):
            self.assertEqual(run_ghost.run(fixture(case), "private", None, PROFILE),
                             ("fail", "dedicated run exited unsuccessfully"))

    def test_precompiled_uses_archives_without_provider_sources(self):
        for case in run_ghost.run_config_precompiled_cells.CASES:
            calls = []
            def invoke(sim, profile, work, args, commands=None):
                calls.append(args)
                if "--write-library" in args:
                    Path(args[args.index("--write-library") + 1]).write_bytes(b"archive")
                    return subprocess.CompletedProcess([], 0, "", "")
                self.assertFalse(list(Path(work).glob("*.sv")))
                self.assertNotIn("--libmap", args)
                if len(calls) <= len(run_ghost.run_config_precompiled_cells.source_libraries(
                        fixture(case).parent / ("precompiled_cells" if case.endswith("precompiled_cells")
                                                 else "precompiled_transitive") / "libraries.map")) + 3:
                    out = ("west=a1 east=a2\n" if args[-1].endswith("local")
                           else suite_results.expected_output(fixture(case)))
                    return subprocess.CompletedProcess([], 0, out, "")
                return subprocess.CompletedProcess([], 1, "", "private")
            with self.subTest(case=case), mock.patch.object(run_ghost, "invoke", side_effect=invoke):
                self.assertEqual(run_ghost.run(fixture(case), "private", None, PROFILE), ("pass", ""))

    def test_control_events_keep_stop_order(self):
        case = "ch20/test_stop_suspends_each_call_and_resumes_same_tick"
        expected = suite_results.expected_output(fixture(case)).splitlines()
        output = "\n".join(expected).replace("7 ticks", "Simulation time: 7ns").replace(
            "11 ticks", "Simulation time: 11ns").replace("** Continue **", "Continuing simulation")

        def events(text):
            return run_ghost.control_events(text, expected, "/bin/debugger")

        self.assertEqual(events(output), expected)
        self.assertEqual(events("debugger> " + output), expected)
        self.assertEqual(events("\x1b[32mdebugger> \x1b[0m" + output), expected)
        self.assertNotEqual(events("other> " + output), expected)
        self.assertNotEqual(events("prefix debugger> " + output), expected)
        self.assertNotEqual(events(output.replace("Continuing simulation", "", 1)), expected)

    def test_second_stop_must_suspend_even_if_full_run_matches(self):
        case = "ch20/test_stop_suspends_each_call_and_resumes_same_tick"
        text = "debugger> " + suite_results.expected_output(fixture(case))
        full = subprocess.CompletedProcess([], 0, text, "")
        partial = subprocess.CompletedProcess([], 0, "\n".join(text.splitlines()[:6]), "")
        for second, status in ((partial, "pass"), (full, "fail")):
            with mock.patch.object(run_ghost, "invoke", side_effect=[full, second]) as invoke:
                self.assertEqual(run_ghost.run(fixture(case), "debugger", None, PROFILE)[0], status)
            self.assertTrue(invoke.call_args.args[-1].endswith("quit\n"))

    def test_control_notices_match_the_executed_call_and_diagnostic_level(self):
        case = "ch20/test_control_diagnostic_argument_defaults_to_one"
        test = fixture(case)
        memory = "Peak resident memory: 1 MB\n"
        cpu = "CPU time: 0.1 s\n"

        def signature(level, line, stats="", time=17):
            notice = f"$stop called at time {time} in top ({test.name}:{line})\n" if line else ""
            result = subprocess.CompletedProcess([], 0, "", notice + stats)
            return run_ghost.diagnostic_signature(result, "stop", test, level)

        self.assertTrue(signature(None, 26)[0])
        self.assertEqual(signature(None, 26), signature(1, 25))
        self.assertFalse(signature(None, 25)[0])
        self.assertFalse(signature(1, 26)[0])
        self.assertFalse(signature(1, 25, time=18)[0])
        self.assertTrue(signature(0, None)[0])
        self.assertFalse(signature(0, 25)[0])
        self.assertFalse(signature(1, 25, memory)[0])
        self.assertFalse(signature(2, 25, cpu)[0])
        self.assertTrue(signature(2, 25, memory + cpu)[0])

    def test_control_diagnostics_run_without_suppressing_default_finish(self):
        case = "ch20/test_control_diagnostic_argument_defaults_to_one"
        test = fixture(case)
        expected = suite_results.expected_output(test).splitlines()
        profile = {**PROFILE, "arguments": ["--quiet-all", "--quiet"]}

        def invoke(sim, settings, work, args, commands=None):
            self.assertEqual(settings["arguments"], ["--quiet"])
            self.assertNotIn("--quiet-all", args)
            task = "stop" if commands else "finish"
            output = ["debugger> " + expected[0], "Simulation time: 17 ns",
                      "Continuing simulation", *expected[1:]] if commands else expected[:1]
            line = 25 if commands else 22
            level = next((a[-1] for a in args if a.startswith("+level=")), None)
            if level is None:
                line += 1
            notice = "" if level == "0" else f"${task} called at time 17 ({test.name}:{line})\n"
            if level == "2":
                notice += "Peak resident memory: 1 MB\nCPU time: 0.1 s\n"
            return subprocess.CompletedProcess([], 0, "\n".join(output), notice)

        with mock.patch.object(run_ghost, "invoke", side_effect=invoke) as run:
            self.assertEqual(run_ghost.run(test, "debugger", None, profile), ("pass", ""))
        self.assertEqual(run.call_count, 8)
        self.assertIn("--quiet-all", profile["arguments"])

    def test_other_simulator_expectation_is_not_applicable(self):
        case = "ch5/test_tool_system_function_raw_simulation_time"
        self.assertEqual(run_ghost.run(fixture(case), "private", None, PROFILE),
                         ("unsupported", run_ghost.NOT_APPLICABLE))

    def test_contested_alternative_requires_exact_observation_and_success(self):
        for case in run_ghost.CONTESTED_CASES:
            test = fixture(case)
            want = suite_results.expected_output(test)
            got = want.replace("associated interface objects=1 with program owner=1",
                               "associated interface objects=0 with program owner=0")
            with self.subTest(case=case):
                result = subprocess.CompletedProcess([], 0, got, "")
                self.assertTrue(run_ghost.contested_alternative(case, want, got, result, test))
                self.assertFalse(run_ghost.contested_alternative(case, want, got + "wrong\n", result, test))
                result.returncode = -11
                self.assertFalse(run_ghost.contested_alternative(case, want, got, result, test))

    def test_scope_annotations_preserve_raw_counts_and_split_display(self):
        data = {"simulator": "ghost", "name": "Ghost", "version": "private build", "tests": {
            "ch37/a": {"status": "known", "reason": run_ghost.CONTESTED},
            "ch5/b": {"status": "unsupported", "reason": run_ghost.NOT_APPLICABLE},
            "ch6/c": {"status": "unsupported", "reason": "other"},
            "ch6/d": {"status": "fail"},
        }}
        info = results_history.summarize(data, None)
        self.assertEqual(info["special_results"], {"ch37/a": "contested", "ch5/b": "not_applicable"})
        self.assertEqual(results_history.ran(info), 4)
        display = suite_progress.display_counts({"simulators": {"ghost": info}}, "ghost", info["counts"])
        self.assertEqual(display, {"pass": 0, "fail": 1, "known": 0, "unsupported": 1,
                                   "contested": 1, "not_applicable": 1})
        self.assertIn("1 not-applicable", results_history.scope_note(info, "en"))


if __name__ == "__main__":
    unittest.main()
