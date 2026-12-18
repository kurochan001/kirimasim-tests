"""Test the policy, strict output classification and scope arithmetic."""
import argparse
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import program_vpi_scope as scope
import suite_results
import suite_progress
import results_history
import run_kirimasim
import run_program_vpi
from test_runner_selection import fake_tool


class ProgramVpiScopeTests(unittest.TestCase):
    def setUp(self):
        self.chosen = scope.policy()
        self.assertEqual(len(self.chosen), 2)
        self.scalar = next(c for c in self.chosen if "scalar" in c)
        self.array = next(c for c in self.chosen if "array" in c)
        self.other = "ch6/test_other"
        self.na = "ch5/test_tool_system_function_raw_simulation_time"
        self.core = {*self.chosen, self.other, self.na}

    def test_lyra_vpi_skip_requires_both_runner_diagnostics(self):
        primary = {"simulator": "lyra", "tests": {
            case: {"status": "unsupported", "reason": "Lyra has no VPI"} for case in self.chosen}}
        rows = run_program_vpi.skipped_by_base(primary, self.chosen)
        self.assertEqual(set(rows), set(self.chosen) | set(self.chosen.values()))
        self.assertTrue(all(row["status"] == "unsupported" for row in rows.values()))
        primary["tests"][self.array]["reason"] = "unrelated diagnostic"
        with self.assertRaisesRegex(ValueError, "base VPI capability changed"):
            run_program_vpi.skipped_by_base(primary, self.chosen)

    def test_kirimasim_probes_load_the_vpi_library(self):
        """kirimasim runs each probe with its own library; nothing is taken
        from the base result."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            compiler = fake_tool(root / "cc", before=(
                "Path(sys.argv[sys.argv.index('-o') + 1]).touch()"))
            broken = fake_tool(root / "broken-cc", stderr="probe.c:1:1: error: no name\n", code=1)
            for case in (*self.chosen, *self.chosen.values()):
                want = suite_results.expected_output(scope.fixture(case))
                loads = ("libraries = [a[6:] for a in sys.argv if a.startswith('--vpi=')]\n"
                         "assert len(libraries) == 1 and Path(libraries[0]).is_file()")
                simulator = fake_tool(root / "kirimasim", stdout=want, before=loads)
                unsupported = fake_tool(root / "limited", stderr="x.sv:1:1: error: unsupported: programs\n",
                                        code=2, before=loads)
                interpreted = case in self.chosen
                def probe(exe, cc):
                    args = argparse.Namespace(simulator="kirimasim", exe=Path(exe), include=root)
                    with mock.patch.dict("os.environ", CC=cc):
                        return run_program_vpi.run_case(case, args, None, interpreted)
                with self.subTest(case=case):
                    self.assertEqual(probe(simulator, compiler)["status"],
                                     "observed" if interpreted else "pass")
                    self.assertEqual(probe(unsupported, compiler)["status"], "unsupported")
                    self.assertEqual(probe(simulator, broken),
                                     {"status": "fail", "reason": "VPI build failed"})

    def test_nightly_runs_the_kirimasim_probes_before_the_rebuild(self):
        """The random cross step can build a newer kirimasim in the directory
        of the suite run, and the checker refuses another version."""
        job = (suite_results.ROOT / ".github/workflows/nightly.yml").read_text(
            encoding="utf-8").split("\n  kirimasim:\n", 1)[1]
        steps = [job.index(text) for text in (
            "python3 tools/run_kirimasim.py", "python3 tools/run_program_vpi.py --simulator kirimasim",
            "random_commit=$(git rev-parse FETCH_HEAD)", "python3 tools/run_random_cross.py")]
        self.assertEqual(steps, sorted(steps))

    def test_exact_observations_and_failures(self):
        for case in self.chosen:
            want = suite_results.expected_output(scope.fixture(case))
            alt = want.replace(scope.D_MARKER, scope.O_MARKER)
            self.assertEqual(scope.classify(case, want, 0, interpreted=True)["profile"], "D")
            self.assertEqual(scope.classify(case, alt, 0, interpreted=True)["profile"], "O")
            for output, rc in ((alt + "unexpected\n", 0), (alt, -11), (want, 1),
                               (alt.replace("module owner=1", "module owner=0"), 0)):
                self.assertEqual(scope.classify(case, output, rc, interpreted=True)["status"], "fail")
            self.assertEqual(scope.classify(case, want, 0, "ERROR: failure", interpreted=True)["status"], "fail")

    def test_normative_probe_never_accepts_missing_or_wrong_checks(self):
        for case in self.chosen.values():
            want = suite_results.expected_output(scope.fixture(case))
            self.assertEqual(scope.classify(case, want, 0)["status"], "pass")
            self.assertEqual(scope.classify(case, want.replace("port actual identity=1",
                                                              "port actual identity=0"), 0)["status"], "fail")
            missing = want.splitlines()[0] + "\nprogram-vpi header capability unavailable\n"
            self.assertEqual(scope.classify(case, missing, 0)["status"], "unsupported")
            self.assertEqual(scope.classify(case, missing, 1)["status"], "fail")

    def test_neutral_scoring_and_missing_scope(self):
        def run(sim, raw, profile):
            result = {"simulator": sim, "tests": {case: {"status": raw} for case in self.chosen}}
            result["tests"][self.other] = {"status": "unsupported"}
            result["tests"][self.na] = {"status": "known"}
            rows = {case: {"status": "observed", "profile": profile} for case in self.chosen}
            rows.update({case: {"status": "pass"} for case in self.chosen.values()})
            rows[self.chosen[self.array]] = {"status": "fail"}
            return scope.score(result, self.chosen, self.core, rows), result
        a, result = run("ghost", "known", "O")
        b, _ = run("verilator", "pass", "D")
        self.assertEqual((a["numerator"], a["denominator"]), (1, 3))
        self.assertEqual(a["counts"], b["counts"])
        self.assertEqual(a["counts"]["fail"], 1)
        self.assertEqual(a["counts"]["unsupported"], 1)
        self.assertTrue(a["complete"])
        self.assertEqual(scope.metrics(a), (0, 2, 0, 0, 0))
        self.assertEqual(scope.metrics(b), (2, 0, 0, 0, 0))
        missing = scope.score(result, self.chosen, self.core, {})
        self.assertFalse(missing["complete"])
        self.assertEqual(missing["counts"]["not_run"], 2)
        result["tests"].pop(self.other)
        missing = scope.score(result, self.chosen, self.core, {})
        self.assertEqual(missing["counts"]["not_run"], 3)

    def test_report_is_explicit_and_historical_data_is_unchanged(self):
        result = {"simulator": "ghost", "tests": {case: {"status": "pass"} for case in self.core}}
        s = scope.score(result, self.chosen, self.core, {})
        self.assertIn("—", results_history.normative_table([{"name": "Ghost", "normative_scope": s}], "en"))
        self.assertIn("規格適合", results_history.normative_table([{"name": "Ghost", "normative_scope": s}], "ja"))
        self.assertEqual(results_history.normative_table([{"name": "legacy"}], "en"), "")


if __name__ == "__main__":
    unittest.main()
