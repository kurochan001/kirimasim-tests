"""Verilator may emit untagged queue diagnostics on standard output."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import run_verilator


WARNING = ("%Warning: Bounded queue [$:3] overflow, attempted size 5 exceeds maximum size 4, "
           "discarding out-of-bounds elements (IEEE 1800-2023 7.10.5)")


class VerilatorTests(unittest.TestCase):
    def judge(self, stdout, fields=""):
        with tempfile.TemporaryDirectory() as tmp:
            test = Path(tmp) / "test_queue.sv"
            test.write_text("/*\n:expected_stdout: size=4\n" + fields + "\n*/\n")
            real_run = subprocess.run

            def execute(command, **kwargs):
                if command[0] == sys.executable:
                    return real_run(command, **kwargs)
                return subprocess.CompletedProcess(command, 0, stdout, "")

            with mock.patch.object(run_verilator, "execute", return_value=subprocess.CompletedProcess(
                    [], 0, "", "")) as build, mock.patch.object(subprocess, "run", execute):
                verdict = run_verilator.judge(test, "verilator", 1, tmp)
                return verdict, build.call_args.args[0]

    def test_queue_warning_remains_available_to_diagnostics(self):
        fields = r":expected_stderr_regex: ^%Warning: Bounded queue"
        self.assertEqual(self.judge(WARNING + "\nsize=4\n" + WARNING, fields)[0], (True, ""))
        self.assertFalse(self.judge("size=4\n", fields)[0][0])

    def test_user_output_and_wrong_queue_values_remain_visible(self):
        for extra in ("%Warning: user text", "%Warning: Bounded queue example", WARNING + " extra"):
            with self.subTest(extra=extra):
                self.assertFalse(self.judge(extra + "\nsize=4\n")[0][0])
        self.assertFalse(self.judge(WARNING + "\nsize=5\n")[0][0])

    def test_dpi_and_vpi_share_one_translation_unit(self):
        _, command = self.judge("size=4\n", ":dpi_c: @both.c\n:vpi_c: @both.c")
        self.assertEqual(sum(Path(arg).name == "both.c" for arg in command), 1)
        self.assertIn("--vpi", command)
        self.assertIn("--public-flat-rw", command)
