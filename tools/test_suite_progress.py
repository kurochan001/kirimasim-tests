"""Test the README Nightly progress chart."""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

import suite_progress


class SuiteProgressTests(unittest.TestCase):
    def setUp(self):
        self.url = "https://github.com/example/suite/actions/runs/123"
        self.run = {
            "run_url": self.url, "time": "2026-12-10T19:30:00Z",
            "suite_commit": "abcdef1234567890", "tests": 12, "chapters": {"6": 12},
            "simulators": {
                "kirimasim": {"counts": {"pass": 6, "fail": 1, "known": 1, "unsupported": 2}},
                "ghost": {"counts": {"pass": 10, "fail": 0, "known": 0, "unsupported": 0}},
            },
        }
        self.coverage = {
            "source_url": "https://github.com/example/suite/blob/" + self.run["suite_commit"],
            "test_mapping": {"suite_test_files": 12},
            "registered": 8, "mapped": 7, "executed": 5,
        }
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.history = Path(directory.name)

    def write(self):
        (self.history / "history.json").write_text(
            json.dumps({"runs": [self.run]}), encoding="utf-8")
        (self.history / "behavior-summary.json").write_text(
            json.dumps(self.coverage), encoding="utf-8")

    def test_current_attempt_only_and_bilingual_svg(self):
        self.write()
        run, coverage, rows = suite_progress.snapshot(self.history, self.url, {"kirimasim"})
        self.assertEqual(set(rows), {"kirimasim"})
        for lang, missing in (("en", "No result in this run"), ("ja", "今回の結果なし")):
            with self.subTest(lang=lang):
                svg = suite_progress.render(run, coverage, rows, lang)
                ET.fromstring(svg)
                self.assertIn("2026-12-11 04:30 JST", svg)
                self.assertIn("6/10", svg)
                self.assertIn("60.00%", svg)
                self.assertIn("62.50%", svg)
                self.assertIn(missing, svg)
                self.assertNotIn("10/10", svg)

    def test_mismatched_coverage_is_rejected(self):
        self.coverage["source_url"] = "https://github.com/example/suite/blob/old"
        self.write()
        with self.assertRaises(ValueError):
            suite_progress.snapshot(self.history, self.url, {"kirimasim"})

    def test_missing_run_or_invalid_counts_are_rejected(self):
        self.write()
        with self.assertRaises(ValueError):
            suite_progress.snapshot(self.history, self.url + "4", {"kirimasim"})
        self.run["simulators"]["kirimasim"]["counts"]["pass"] = -1
        self.write()
        with self.assertRaises(ValueError):
            suite_progress.snapshot(self.history, self.url, {"kirimasim"})

    def test_empty_denominator_and_different_simulator_totals(self):
        self.coverage.update(registered=0, mapped=0, executed=0)
        self.run["simulators"]["ghost"]["counts"]["pass"] = 9
        self.write()
        run, coverage, rows = suite_progress.snapshot(self.history, self.url, {"kirimasim", "ghost"})
        svg = suite_progress.render(run, coverage, rows, "en")
        ET.fromstring(svg)
        self.assertIn("—", svg)
        self.assertIn("6/10", svg)
        self.assertIn("9/9", svg)

    def test_versions_commits_and_results_times(self):
        cases = {
            "Icarus Verilog version 14.0 (devel) (s20260301-1493-ga784aa38)":
                "14.0 (devel) · commit a784aa38",
            "Verilator 5.055 devel rev v5.054-597-gd1a2eb2c": "5.055 devel · commit d1a2eb2c",
            "kirimasim 0.6.1 (commit da750929b696), built with GNU 13.3.0":
                "0.6.1 · commit da750929b696",
            "Lyra (commit e24a87f628dd)": "commit e24a87f628dd",
            "private build f369fbcfe717461037662fcee853d64e772348a8a6147df3eaff503bb651ee16":
                "private build f369fbcfe717",
            "xezim version 0.11.7 (commit d79a26a4fd0f)": "0.11.7 · commit d79a26a4fd0f",
            "Some Simulator build 7": "Some Simulator build 7",
        }
        for version, line in cases.items():
            with self.subTest(version=version):
                self.assertEqual(suite_progress.describe(version, None, "en"), line)
        self.assertEqual(
            suite_progress.describe("Lyra (commit e24a87f628dd)", "2026-12-11 19:32 JST", "ja"),
            "コミット e24a87f628dd · 結果の更新 2026-12-11 19:32 JST")

    def test_rows_show_each_artifacts_version_and_time(self):
        self.run["simulators"]["kirimasim"]["version"] = "kirimasim 0.6.1 (commit da750929b696)"
        self.write()
        artifact = self.history / "kirimasim.json"
        artifact.write_text(json.dumps({
            "simulator": "kirimasim", "version": "kirimasim 0.6.2 (commit 0123456789ab)",
            "generated_at": "2026-12-10T10:55:18.288897+00:00", "tests": {}}), encoding="utf-8")
        run, coverage, rows = suite_progress.snapshot(self.history, self.url, {"kirimasim"})
        info = suite_progress.details([artifact], run)
        svg = suite_progress.render(run, coverage, rows, "en", info)
        ET.fromstring(svg)
        self.assertIn("0.6.2 · commit 0123456789ab · results updated 2026-12-10 19:55 JST", svg)
        self.assertNotIn("da750929b696", svg)
        # Without the artifact's time, the run's time stands in for it.
        info = suite_progress.details([], run)
        svg = suite_progress.render(run, coverage, rows, "ja", info)
        self.assertIn("0.6.1 · コミット da750929b696 · 結果の更新 2026-12-11 04:30 JST", svg)


if __name__ == "__main__":
    unittest.main()
