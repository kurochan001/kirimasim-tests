"""Special kirimasim invocations must not change ordinary simulations."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import run_kirimasim as runner


def fixture(case):
    return runner.ROOT / "tests" / (case + ".sv")


class Options(unittest.TestCase):
    def simulate(self, test, check, stderr="", **kwargs):
        def execute(argv, **kw):
            if argv[0] == runner.sys.executable:
                return subprocess.CompletedProcess(argv, 0, kw["input"], "")
            if "--keywords=1800-2023" in argv:
                return subprocess.CompletedProcess(argv, 2, "", f"{test.name}:16:12: error: identifier")
            check(argv, Path(kw["cwd"]))
            return subprocess.CompletedProcess(argv, 0, runner.expected_output(test), stderr)

        with patch.object(runner, "supports", return_value=True), \
                patch.object(runner, "c_libraries", return_value=([], "")), \
                patch.object(runner.subprocess, "run", side_effect=execute):
            self.assertEqual(runner.run(test, "sim", **kwargs), ("pass", ""))

    def test_system_requires_opt_in_and_reviewed_source(self):
        for case in runner.SYSTEM_SOURCES:
            test = fixture(case)
            with patch.object(runner.subprocess, "run") as process:
                self.assertEqual(runner.run(test, "sim")[0], "unsupported")
                with patch.dict(runner.SYSTEM_SOURCES, {case: "stale"}):
                    self.assertEqual(runner.run(test, "sim", allow_system=True)[0], "fail")
                process.assert_not_called()

            def check(argv, work):
                self.assertIn("--allow-system", argv)
                self.assertEqual(Path(argv[-1]).parent, work)
                self.assertEqual(Path(argv[-1]).read_bytes(), test.read_bytes())
            self.simulate(test, check, allow_system=True)

    def test_arguments_cannot_grant_permission(self):
        with tempfile.TemporaryDirectory() as tmp:
            design = Path(tmp) / "test_other.sv"
            design.write_text("/*\n:args: --allow-system\n*/\nmodule m; endmodule\n")
            with patch.object(runner.subprocess, "run") as process:
                self.assertEqual(runner.run(design, "sim", allow_system=True)[0], "fail")
                process.assert_not_called()

    def test_other_design_has_no_special_options(self):
        def check(argv, work):
            self.assertFalse(any(a.startswith(("--code-coverage", "--allow-system", "--stop",
                                               "--keywords", "--isystem", "--vpi-delays")) for a in argv))
        self.simulate(fixture("ch37/test_vpi_scope_lifetimes"), check, allow_system=True)

    def test_missing_capability_prevents_execution(self):
        with patch.object(runner, "option_help", return_value="--stop=finish|ignore --vpi-delays-extra"), \
                patch.object(runner.subprocess, "run") as process:
            for case in runner.SPECIAL_OPTIONS:
                with self.subTest(case=case):
                    self.assertEqual(runner.run(fixture(case), "old", allow_system=True)[0], "unsupported")
            process.assert_not_called()

    def test_coverage_delays_and_language(self):
        for case, option in runner.SPECIAL_OPTIONS.items():
            if case in runner.SYSTEM_SOURCES or option == "--stop=suspend":
                continue

            def check(argv, work):
                if case == runner.ANGLE_INCLUDE:
                    base = fixture(case).parent / "angle_include_search"
                    self.assertEqual([a for a in argv if a.startswith("+incdir+")], [f"+incdir+{base / 'user'}"])
                    self.assertIn(f"--isystem={base / 'standard'}", argv)
                    self.assertIn("11", (work / "markers/search_value.svh").read_text())
                else:
                    self.assertEqual(argv.count(option), 1)
                self.assertNotIn("--fsm-coverage", argv)
            with self.subTest(case=case):
                self.simulate(fixture(case), check)

    def test_udp_error_is_observed_through_vpi(self):
        for case in ("ch38/test_vpi_put_value_udp_array_errors",
                     "ch38/test_vpi_udp_no_delay_put_is_visible_in_next_state_transition"):
            for diagnostic in ("", "sim: error: vpi_put_value UDP requires vpiNoDelay\n"):
                with self.subTest(case=case, diagnostic=diagnostic):
                    self.simulate(fixture(case), lambda argv, work: None, stderr=diagnostic)

    def test_cannot_ignore_a_stop(self):
        test = fixture(runner.REPEATED_STOP)
        full = "first stop at 7\nfirst resume at 7\nsecond stop at 11\nsecond resume at 11\nfinish at 14\n"

        def execute(argv, **kw):
            output = "first stop at 7\n" if kw["input"] == "finish\n" else full
            return subprocess.CompletedProcess(argv, 0, output, "")
        with patch.object(runner.subprocess, "run", side_effect=execute):
            self.assertEqual(runner.run_control(test, "sim", ".", runner.REPEATED_STOP)[0], "fail")

    def test_missing_explicit_level_one_diagnostic_fails(self):
        test = fixture(runner.DEFAULT_LEVEL)

        def execute(argv, **kw):
            notice = "" if any(a.startswith("+level") for a in argv) else f"{test.name}:26: $stop at 17 ns"
            return subprocess.CompletedProcess(argv, 0, runner.expected_output(test), notice)
        with patch.object(runner.subprocess, "run", side_effect=execute) as calls:
            self.assertEqual(runner.run_control(test, "sim", ".", runner.DEFAULT_LEVEL)[0], "fail")
            self.assertIn("+level=1", calls.call_args.args[0])
