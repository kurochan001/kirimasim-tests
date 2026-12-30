"""Exercise the build step of the private simulator without building it."""

from itertools import takewhile
import os
from pathlib import Path
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
CANARY = "fixture-private-source/parser.cpp"


class PrivateBuildStepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        workflow = (ROOT / ".github/workflows/nightly.yml").read_text(encoding="utf-8")
        step = workflow.split("      - name: Build the private simulator\n", 1)[1]
        # The build can be the final step. Stop at the end of the YAML
        # block even when the next item is another job.
        lines = step.split("        run: |\n", 1)[1].splitlines(keepends=True)
        block = takewhile(lambda line: not line.strip() or line.startswith(" " * 10), lines)
        cls.script = textwrap.dedent("".join(block))

    def run_build(self, log: str, status: int) -> subprocess.CompletedProcess:
        """Run the step with a cmake that prints the given log and exits with the status."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bin_dir = root / "bin"
            bin_dir.mkdir()
            cmake = bin_dir / "cmake"
            cmake.write_text("#!/bin/sh\nprintf '%s\\n' \"$FAKE_LOG\"\nexit \"$FAKE_STATUS\"\n")
            cmake.chmod(0o755)
            (root / "simulator").mkdir()
            (root / "temp").mkdir()
            env = {**os.environ, "PATH": f"{bin_dir}:{os.environ['PATH']}",
                   "RUNNER_TEMP": str(root / "temp"), "BUILD_TARGET": "fixture-target",
                   "FAKE_LOG": log, "FAKE_STATUS": str(status)}
            return subprocess.run(["bash", "-e", "-c", self.script], cwd=root / "simulator",
                                  env=env, capture_output=True, text=True)

    def assert_reason(self, log: str, reason: str):
        result = self.run_build(f"{CANARY}:1:2: note: context\n{log}", 1)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"did not build ({reason}); its build log stays private", result.stdout)
        self.assertNotIn(CANARY, result.stdout + result.stderr)

    def test_success_prints_nothing(self):
        result = self.run_build(f"{CANARY}: built", 0)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout + result.stderr, "")

    def test_out_of_memory(self):
        self.assert_reason("c++: fatal error: Killed signal terminated program cc1plus",
                           "the compiler ran out of memory")

    def test_full_disk(self):
        self.assert_reason("fatal error: cannot write: No space left on device", "the disk is full")

    def test_configuration(self):
        self.assert_reason("CMake Error at CMakeLists.txt:198 (message):", "CMake configuration failed")

    def test_link_error(self):
        self.assert_reason("/usr/bin/ld: a.o: undefined reference to `f'\n"
                           "collect2: error: ld returned 1 exit status", "a link error")

    def test_compiler_error(self):
        self.assert_reason(f"{CANARY}:16393:20: error: ambiguous overload for 'operator-'",
                           "a compiler error")

    def test_unclassified(self):
        self.assert_reason("ninja: build stopped: subcommand failed.", "unclassified failure")


if __name__ == "__main__":
    unittest.main()
