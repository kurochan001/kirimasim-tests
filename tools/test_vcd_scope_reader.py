"""Exercise the scope reader with headers that a working dumper never writes."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


TEST = Path(__file__).resolve().parents[1] / "tests/ch21/test_vcd_scope_commands_begin_fork_task.sv"
HEADER = """\
$scope module test_vcd_scope_commands_begin_fork_task $end
$scope begin named_begin $end
$var reg 4 ! nib [3:0] $end
$scope fork named_fork $end
$upscope $end
$upscope $end
$scope task named_task $end
$upscope $end
$upscope $end
$enddefinitions $end
"""


@unittest.skipUnless(os.environ.get("IVERILOG_BIN"), "set IVERILOG_BIN to the Icarus bin directory")
class ScopeReader(unittest.TestCase):
    def test_scope_and_identifier_controls(self):
        binaries = Path(os.environ["IVERILOG_BIN"]).resolve()
        expected = TEST.with_suffix(".expected").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            # Redirect just the read. The live dump must never overwrite our fixture.
            source = TEST.read_text(encoding="utf-8")
            self.assertEqual(source.count('$fopen("scopes.vcd"'), 1)
            (directory / TEST.name).write_text(
                source.replace('$fopen("scopes.vcd"', '$fopen("input.vcd"'), encoding="utf-8"
            )
            subprocess.run([binaries / "iverilog", "-g2012", "-o", "run", TEST.name],
                           cwd=tmp, timeout=30, check=True)

            def read(header, *, valid=False):
                (directory / "input.vcd").write_text(header, encoding="ascii")
                result = subprocess.run([binaries / "vvp", "run"], cwd=tmp,
                                        capture_output=True, text=True, timeout=5)
                if valid:
                    self.assertEqual(result.returncode, 0, result.stderr)
                else:
                    self.assertGreaterEqual(result.returncode, 0, result.stderr)
                return result.stdout

            for reference in ("nib", "nib[3:0]", "nib [3:0]"):
                with self.subTest(reference=reference):
                    self.assertIn(expected, read(HEADER.replace("nib [3:0]", reference), valid=True))

            up = "$upscope $end\n"
            fork = "$scope fork named_fork $end\n"
            task = "$scope task named_task $end\n"
            var = "$var reg 4 ! nib [3:0] $end\n"
            for name, header, diagnostic in [
                ("underflow", up + HEADER.replace(up, "", 1), "$upscope without a parent"),
                ("open scope", HEADER.replace(up, "", 1), "one upscope for every scope: 0"),
                ("sibling fork", HEADER.replace(fork + up, up + fork),
                 "the named fork block is a fork scope: 0"),
                ("nested task", HEADER.replace(up + task + up, task + up + up),
                 "the task is a task scope: 0"),
                ("misplaced var", HEADER.replace(var + fork, fork + var),
                 "the vector var: missing"),
                ("reversed range", HEADER.replace("[3:0]", "[0:3]"), "range 0:3, want 3:0"),
                ("control byte", HEADER.replace("! nib", "\x01 nib"), "invalid VCD identifier code"),
                ("truncated end", HEADER.rsplit("$end", 1)[0], "truncated declaration"),
                ("truncated comment", "$comment missing", "truncated header"),
            ]:
                with self.subTest(case=name):
                    output = read(header)
                    self.assertIn(diagnostic, output)
                    self.assertNotIn(expected, output)
