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


if __name__ == "__main__":
    unittest.main()
