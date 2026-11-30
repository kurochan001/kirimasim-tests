"""Exercise the waveform runner with a fake simulator and the FST fixture."""

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_wave
import suite_results
import test_wave_reader
import wave_reader

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tools" / "fixtures" / "fst" / "simple.fst"


class WaveRunnerTests(unittest.TestCase):
    def setUp(self):
        if wave_reader.pywellen is None:
            self.skipTest("pywellen is not installed")
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.test = self.root / "tests/ch21/test_fake_wave.sv"
        self.test.parent.mkdir(parents=True)
        self.expected = self.test.parent / "test_fake_wave.wave.expected"
        self.expected.write_text(test_wave_reader.SIMPLE, encoding="utf-8")
        self.vcd = self.root / "simple.vcd"
        self.vcd.write_text(test_wave_reader.SIMPLE_VCD, encoding="ascii")
        self.write_test()
        self.write_simulator()

    def write_simulator(self, code: int = 0, fst_source: Path | None = None):
        """A kirimasim stand-in: VCD for the design's own dump, the FST fixture
        for --wave=<file>.fst."""
        self.simulator = self.root / "fake-kirimasim"
        self.simulator.write_text(
            f"#!{sys.executable}\n"
            "import shutil, sys\n"
            "if '--version' in sys.argv:\n"
            "    sys.exit(print('fake kirimasim'))\n"
            "wave = [a[7:] for a in sys.argv if a.startswith('--wave=')]\n"
            f"shutil.copy({str(fst_source or FIXTURE)!r} if wave else {str(self.vcd)!r},"
            " wave[0] if wave else 'wave.vcd')\n"
            f"sys.exit({code})\n", encoding="utf-8")
        self.simulator.chmod(0o755)

    def write_test(self, *more: str):
        fields = "\n".join([
            ":name: test_fake_wave",
            ":description: fake waveform runner test",
            ":tags: ch21",
            ":type: simulation",
            ":lrm: 1800-2023 21.7.1",
            ":oracle: spec",
            ":spec_check: ai",
            ":fourstate: no",
            ":nondeterministic: no",
            ":expected_stdout: done",
            ":wave_expected: @test_fake_wave.wave.expected",
            *more,
        ])
        self.test.write_text(f"/*\n{fields}\n*/\nmodule test_fake_wave; endmodule\n",
                             encoding="utf-8")

    def run_test(self, formats=run_wave.FORMATS):
        return run_wave.run("kirimasim", str(self.simulator), self.test, formats)

    def test_one_expectation_checks_the_vcd_and_the_fst_file(self):
        self.assertEqual(self.run_test(), ("pass", ""))

    def test_each_format_that_differs_is_reported(self):
        self.expected.write_text("nope\n", encoding="utf-8")
        status, reason = self.run_test()
        self.assertEqual(status, "fail")
        self.assertRegex(reason, r"^VCD: differs: .*; FST: differs: ")

    def test_a_file_of_the_other_format_fails(self):
        self.write_simulator(fst_source=self.vcd)
        self.assertEqual(self.run_test(), ("fail", "FST: wrote VCD, not FST"))

    def test_wave_formats_limits_the_formats(self):
        self.write_simulator(fst_source=self.vcd)
        self.write_test(":wave_formats: vcd")
        self.assertEqual(self.run_test(), ("pass", ""))
        self.assertEqual(self.run_test(("fst",)),
                         ("unsupported", "no format of :wave_formats: was asked for"))
        self.write_test(":wave_formats: lxt")
        self.assertEqual(self.run_test()[0], "fail")

    def test_a_missing_file_fails(self):
        # The design names other.vcd, but the stand-in writes wave.vcd; for FST
        # the runner asks kirimasim for other.fst, which it writes.
        self.write_test(":wave_file: other.vcd")
        self.assertEqual(self.run_test(), ("fail", "VCD: no file other.vcd"))

    def test_a_nonzero_exit_code_fails_unless_the_test_expects_it(self):
        self.write_simulator(3)
        self.assertEqual(self.run_test(("vcd",)), ("fail", "VCD: exit code 3, expected 0"))
        self.write_test(":expected_exit: 3")
        self.assertEqual(self.run_test(("vcd",)), ("pass", ""))

    def test_json_records_the_fingerprints_and_the_expectation(self):
        out = self.root / "wave.json"
        argv = ["run_wave.py", "--simulator", "kirimasim", "--exe", str(self.simulator),
                "--json", str(out), str(self.test)]
        with mock.patch.object(suite_results, "ROOT", self.root), \
                mock.patch.object(suite_results, "runner_digest", return_value="r" * 64), \
                mock.patch("sys.argv", argv), mock.patch("sys.stdout", io.StringIO()):
            self.assertEqual(run_wave.main(), 0)
        data = json.loads(out.read_text(encoding="utf-8"))
        record = data["tests"]["ch21/test_fake_wave"]
        self.assertEqual(record["status"], "pass")
        self.assertRegex(record["inputs_sha256"], r"^[0-9a-f]{64}$")
        self.assertRegex(record["wave_expected_sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(data["simulator"], "wave")
        self.assertEqual(data["runner_sha256"], "r" * 64)
        configuration = data["configuration"]
        self.assertEqual(configuration["simulator"], "kirimasim")
        self.assertEqual(configuration["formats"], ["vcd", "fst"])
        self.assertEqual(configuration["wave_reader_sha256"], run_wave.reader_digest())
        self.assertFalse(configuration["wave_reader_changed"])
        self.assertEqual(configuration["pywellen"], wave_reader.version())

    def test_ghost_reasons_and_records_keep_its_output_private(self):
        profile = self.root / "profile.json"
        profile.write_text(json.dumps({"arguments": ["--quiet"], "environment": {"X": "1"}}),
                           encoding="utf-8")
        ghost = self.root / "fake-ghost"
        ghost.write_text(
            f"#!{sys.executable}\n"
            "import os, shutil, sys\n"
            "assert sys.argv[1] == '--quiet' and os.environ['X'] == '1'\n"
            "fst = sys.argv[sys.argv.index('--fst') + 1] if '--fst' in sys.argv else None\n"
            f"shutil.copy({str(FIXTURE)!r} if fst else {str(self.vcd)!r}, fst or 'wave.vcd')\n",
            encoding="utf-8")
        ghost.chmod(0o755)
        loaded = json.loads(profile.read_text(encoding="utf-8"))
        self.assertEqual(run_wave.run("ghost", str(ghost), self.test, run_wave.FORMATS, loaded),
                         ("pass", ""))
        self.expected.write_text(test_wave_reader.SIMPLE.replace("top.b=1", "top.b=0"),
                                 encoding="utf-8")
        self.assertEqual(run_wave.run("ghost", str(ghost), self.test, run_wave.FORMATS, loaded),
                         ("fail", "VCD: differs at line 6; FST: differs at line 6"))
        out = self.root / "ghost.json"
        argv = ["run_wave.py", "--simulator", "ghost", "--exe", str(ghost), "--profile",
                str(profile), "--json", str(out), str(self.test)]
        with mock.patch.object(suite_results, "ROOT", self.root), \
                mock.patch.object(suite_results, "runner_digest", return_value="r" * 64), \
                mock.patch("sys.argv", argv), mock.patch("sys.stdout", io.StringIO()):
            self.assertEqual(run_wave.main(), 1)
        data = json.loads(out.read_text(encoding="utf-8"))
        self.assertRegex(data["version"], r"^private build [0-9a-f]{12}$")
        self.assertRegex(data["configuration"]["binary_sha256"], r"^[0-9a-f]{64}$")
        self.assertRegex(data["configuration"]["profile_sha256"], r"^[0-9a-f]{64}$")
        self.assertNotIn("top.b", json.dumps(data))

    def test_selection_requires_wave_expected(self):
        other = self.test.parent / "test_other.sv"
        other.write_text("/*\n:name: test_other\n*/\n", encoding="utf-8")
        self.assertEqual(run_wave.wave_tests([self.test, other]), [self.test])


if __name__ == "__main__":
    unittest.main()
