"""Prevent diagnostic-location fixes from accepting unrelated frontend errors."""

import json
import tempfile
import unittest
from pathlib import Path

import suite_results
import lint_metadata


class NightlyDiagnosticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.examples = json.loads((Path(__file__).parent / "fixtures" /
                                   "nightly_diagnostics_20261027.json").read_text(encoding="utf-8"))

    def test_reviewed_diagnostics_match(self):
        for row in self.examples:
            with self.subTest(test=row["test"]):
                self.assertTrue(suite_results.judge_illegal(
                    suite_results.ROOT / row["test"], False, row["diagnostic"])[0])

    def test_unrelated_error_at_same_location_is_rejected(self):
        for row in self.examples:
            with self.subTest(test=row["test"]):
                unrelated = row["diagnostic"].split("error:")[0] + "error: unrelated declaration"
                self.assertFalse(suite_results.judge_illegal(
                    suite_results.ROOT / row["test"], False, unrelated)[0])

    def test_unsupported_rule_words_are_not_success_evidence(self):
        for row in self.examples:
            with self.subTest(test=row["test"]):
                # Preserve the intended rule's words and location: an unsupported
                # diagnostic must not become successful conformance evidence.
                unsupported = row["diagnostic"].replace("error:", "error: unsupported:", 1)
                self.assertFalse(suite_results.judge_illegal(
                    suite_results.ROOT / row["test"], False, unsupported)[0])

    def test_recorded_frontend_failures_are_rejected(self):
        for row in self.examples:
            for failure in row.get("rejected_diagnostics", []):
                with self.subTest(test=row["test"], source=failure["source"]):
                    self.assertFalse(suite_results.judge_illegal(
                        suite_results.ROOT / row["test"], False, failure["message"])[0])

    def test_negative_cycle_delay_requires_reason_and_location_on_the_error_line(self):
        path = (suite_results.ROOT / "tests/ch14" /
                "test_illegal_clocking_cycle_delay_negative_integer.sv")
        location = f"{path.name}:28:5"
        reason = "cycle delay must be non-negative"
        self.assertTrue(suite_results.judge_illegal(path, False, f"{location}: error: {reason}")[0])
        self.assertTrue(suite_results.judge_illegal(path, False, f"error: {reason} ({location})")[0])
        # The diagnostic can name the value instead of the rule.
        for value in ("count of a cycle delay is below zero", "cycle delay is less than zero"):
            with self.subTest(value=value):
                self.assertTrue(suite_results.judge_illegal(path, False, f"{location}: error: {value}")[0])
        for diagnostic in (
            f"error: {reason} ({path.name}:29:5)",
            f"error: unrelated declaration ({location})",
            f"error: negative cycle delay is not implemented ({location})",
            f"error: {reason}\n{location}",
            f"warning: {reason} ({location})",
        ):
            with self.subTest(diagnostic=diagnostic):
                self.assertFalse(suite_results.judge_illegal(path, False, diagnostic)[0])

    def test_declared_configuration_can_be_selected_as_top(self):
        for name in ("test_illegal_config_design_is_config",
                     "test_illegal_config_instance_inside_other_config"):
            with self.subTest(test=name):
                path = suite_results.ROOT / "tests/ch33" / (name + ".sv")
                self.assertNotIn("top-module", [rule for rule, _ in lint_metadata.check(path)])

    def test_unknown_configuration_top_is_rejected(self):
        path = suite_results.ROOT / "tests/ch33/test_illegal_config_design_is_config.sv"
        with tempfile.TemporaryDirectory() as directory:
            copy = Path(directory) / path.name
            copy.write_text(path.read_text(encoding="utf-8").replace(":top_module: cfgdc",
                                                     ":top_module: cfgdc_missing"), encoding="utf-8")
            self.assertIn("top-module", [rule for rule, _ in lint_metadata.check(copy)])


if __name__ == "__main__":
    unittest.main()
