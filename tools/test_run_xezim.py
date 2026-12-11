"""The Xezim runner removes only the lines that Xezim prints itself, passes
the options a test needs and translates kirimasim's options of :args:. A run
that a signal ends is a failure whatever it printed, a run that hangs times
out, and no reason names a directory of the machine."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_xezim

XEZIM = "/opt/xezim/bin/xezim"
BANNER = "=== xezim 0.11.7 ===\ngit d79a26a4 (2026-12-11T11:56:05-08:00)\n"


class XezimRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.test = Path(self.temp.name).resolve() / "test_sample.sv"
        self.write(":expected_stdout: TEST PASSED")

    def write(self, fields, body="module m; endmodule\n"):
        self.test.write_text("/*\n" + fields + "\n*/\n" + body, encoding="utf-8")

    def run_result(self, stdout=BANNER + "TEST PASSED\nSimulation finished at time 0\n",
                   stderr="", code=0, include=None):
        """The status and reason, and the commands that the runner ran. Without
        a code, Xezim takes longer than the runner allows."""
        commands = []

        def execute(command, timeout, cwd, env=None):
            commands.append(command)
            if command[0] != XEZIM:
                return subprocess.CompletedProcess(command, 0, "", "")
            if code is None:
                raise subprocess.TimeoutExpired(command, timeout)
            return subprocess.CompletedProcess(command, code, stdout, stderr)

        with mock.patch.object(run_xezim, "execute", side_effect=execute):
            verdict = run_xezim.run(self.test, XEZIM, include)
        return verdict, commands

    def test_the_lines_xezim_prints_itself_are_removed(self):
        stdout = (BANNER + "[xezim] seed: 1\nTEST PASSED\n** Warning: careful\n"
                  "   Time: 0  Scope: m\n** Error\n   Time: 0  Scope: m\n"
                  "Simulation finished at time 0 ($finish called)\n")
        verdict, commands = self.run_result(stdout)
        self.assertEqual(verdict, ("pass", ""))
        command = commands[0]
        self.assertEqual(command[command.index("--max-time") + 1], run_xezim.MAX_TIME)
        self.assertIn("--no-cache", command)
        self.assertNotIn("--wave", command)

    def test_a_design_line_like_a_banner_is_kept_after_the_banner(self):
        self.write(":expected_stdout: @out.expected")
        (self.test.parent / "out.expected").write_text("=== xezim 0.11.7 ===\n", encoding="utf-8")
        verdict, _ = self.run_result(BANNER + "=== xezim 0.11.7 ===\n")
        self.assertEqual(verdict, ("pass", ""))

    def test_own_messages_still_reach_the_diagnostic_check(self):
        self.write(":expected_stdout: TEST PASSED\n:expected_stderr_regex: null object")
        stdout = BANNER + "TEST PASSED\n[xezim][error] null object dereference\n"
        verdict, _ = self.run_result(stdout)
        self.assertEqual(verdict, ("pass", ""))

    def test_a_run_ended_by_a_signal_fails(self):
        verdict, _ = self.run_result(code=-11)
        self.assertEqual(verdict, ("fail", "crashed (signal 11)"))

    def test_a_run_that_hangs_times_out(self):
        verdict, _ = self.run_result(code=None)
        self.assertEqual(verdict, ("fail", "timed out"))

    def test_a_compile_error_names_the_first_error(self):
        stderr = f"{self.test}:3:1: error: expected expression\n"
        verdict, _ = self.run_result(BANNER, stderr, 1)
        self.assertEqual(verdict[0], "fail")
        self.assertTrue(verdict[1].startswith("compile failed: <tmp>"), verdict[1])
        self.assertTrue(verdict[1].endswith("test_sample.sv:3:1: error: expected expression"))
        self.assertNotIn(self.temp.name, verdict[1])

    def test_an_error_that_says_not_supported_is_unsupported(self):
        stderr = f"{self.test}:3:1: error: `always [m:n]` of a property is not supported\n"
        verdict, _ = self.run_result(BANNER, stderr, 1)
        self.assertEqual(verdict[0], "unsupported")

    def test_an_illegal_design_needs_the_place_of_the_error(self):
        self.write(":should_fail_because: bad\n:expected_stderr_regex: test_sample\\.sv:3:")
        verdict, _ = self.run_result(BANNER, f"{self.test}:3:5: error: bad\n", 1)
        self.assertEqual(verdict, ("pass", ""))
        verdict, _ = self.run_result(BANNER, "Simulation error: bad\n", 1)
        self.assertEqual(verdict[0], "fail")
        verdict, _ = self.run_result(BANNER + "Simulation finished at time 0\n")
        self.assertEqual(verdict, ("fail", "the design was accepted, but it is illegal"))

    def test_kirimasim_options_are_translated(self):
        self.write(":expected_stdout: TEST PASSED\n"
                   ":args: --compilation-unit=single --logfile run.log +nonce=1")
        verdict, commands = self.run_result()
        self.assertEqual(verdict, ("pass", ""))
        self.assertEqual(commands[0][-3:], ["--tee", "run.log", "+nonce=1"])
        self.assertNotIn("--compilation-unit=single", commands[0])

    def test_tests_xezim_cannot_run_are_unsupported_without_running(self):
        for fields in (":expected_stdout: x\n:args: --compilation-unit=per-file",
                       ":expected_stdout: x\n:compilation_unit: per-file",
                       ":expected_stdout: x\n:negative_timing: enabled",
                       ":expected_stdout_icarus: x"):
            self.write(fields)
            verdict, commands = self.run_result()
            self.assertEqual(verdict[0], "unsupported", fields)
            self.assertEqual(commands, [], fields)

    def test_a_waveform_dump_turns_on_wave_support(self):
        self.write(":expected_stdout: TEST PASSED",
                   "module m; initial $dumpvars; endmodule\n")
        _, commands = self.run_result()
        self.assertIn("--wave", commands[0])

    def test_dpi_and_vpi_sources(self):
        (self.test.parent / "dpi.c").write_text("int f(void) { return 1; }\n", encoding="utf-8")
        self.write(":expected_stdout: TEST PASSED\n:dpi_c: @dpi.c")
        _, commands = self.run_result()
        self.assertIn(str(self.test.parent / "dpi.c"), commands[0])
        self.write(":expected_stdout: TEST PASSED\n:vpi_c: @dpi.c")
        verdict, _ = self.run_result()
        self.assertEqual(verdict[0], "fail")
        self.assertIn("--include", verdict[1])
        verdict, commands = self.run_result(include=Path("/opt/xezim/include"))
        self.assertEqual(verdict, ("pass", ""))
        self.assertIn("-I/opt/xezim/include", commands[0])
        self.assertIn("--vpi-lib", commands[1])

    def test_the_version_names_the_commit(self):
        script = Path(self.temp.name) / "xezim"
        script.write_text("#!/bin/sh\necho 'xezim version 0.11.7'\n"
                          "echo 'git d79a26a4 (2026-12-11T11:56:05-08:00)'\n", encoding="utf-8")
        os.chmod(script, 0o755)
        self.assertEqual(run_xezim.xezim_version(str(script)),
                         "xezim version 0.11.7 (commit d79a26a4)")
        self.assertEqual(run_xezim.xezim_version(str(script), "d79a26a4fd0f7a2b"),
                         "xezim version 0.11.7 (commit d79a26a4fd0f)")


if __name__ == "__main__":
    unittest.main()
