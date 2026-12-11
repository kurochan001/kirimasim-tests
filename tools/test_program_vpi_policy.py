"""Regression tests for neutral program/interface VPI scoring."""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import unittest
import xml.etree.ElementTree as ET
import program_vpi_policy as p
import results_history as history
import suite_progress
import suite_results


class ProgramVpiPolicy(unittest.TestCase):
    def test_both_profiles_are_exact_and_require_normal_exit(self):
        for case, entry in p.policy().items():
            test = p.ROOT / "tests" / (case + ".sv")
            for name, lines in entry["observations"].items():
                output = "\n".join(lines) + "\n"
                with self.subTest(case=case, name=name):
                    self.assertEqual(p.observation(test, output, 0, ""), name)
                    self.assertEqual(p.observation(test, output, -11, ""), "unexpected")
                    self.assertEqual(p.observation(test, output, 1, ""), "unexpected")
                    self.assertEqual(p.observation(test, output, 0, "ERROR: broken"), "unexpected")
                    self.assertEqual(p.observation(test, output + "wrong\n", 0, ""), "unexpected")
                    self.assertEqual(p.observation(test, output.replace("has module owner=1",
                                                                         "has module owner=0"), 0, ""),
                                     "unexpected")

    def test_normative_companion_not_masked_by_alternative(self):
        for case in p.companions():
            test = p.ROOT / "tests" / (case + ".sv")
            want = suite_results.expected_output(test)
            self.assertEqual(p.result_for_probe(test, want, 0, "")[0], "pass")
            self.assertEqual(p.result_for_probe(test, want, -11, "")[0], "fail")
            self.assertEqual(p.result_for_probe(test, want.replace("actual same=1", "actual same=0"), 0, "")[0], "fail")
            unavailable = want.splitlines()[0] + "\nprogram VPI declarations unavailable\n"
            self.assertEqual(p.result_for_probe(test, unavailable, 0, "")[0], "unsupported")

    def test_neutral_denominator_raw_counts_and_missing(self):
        entries = p.policy()
        a, b = sorted(entries)
        companion = entries[a]["normative_test"]
        other = entries[b]["normative_test"]
        inventory = {case: {} for case in (a, b, companion, other, "ch6/ordinary")}
        inventory["ch5/tool"] = {"expected_stdout_icarus": "only"}
        for raw, reason in (("pass", p.D_REASON), ("known", p.O_REASON)):
            data = {"simulator": "verilator", "name": "Verilator", "version": "v",
                    "tests": {a: {"status": raw, "reason": reason},
                              b: {"status": "fail", "reason": "crashed"},
                              companion: {"status": "known", "reason": p.FAILURE + "bad actual"},
                              "ch6/ordinary": {"status": "pass"},
                              "ch5/tool": {"status": "known"}}}
            scope = p.scope(data, entries, inventory)
            self.assertEqual((scope["match"], scope["total"], scope["missing"]), (1, 3, 1))
            self.assertEqual(scope["normative_counts"]["fail"], 1)
            self.assertEqual(scope["normative_checks"][companion], "fail")
            self.assertEqual(scope["normative_checks"][other], "missing")
            self.assertEqual(scope["interpretation"][b]["observation"], "unexpected")
            info = history.summarize(data, None)
            info["normative_scope"] = scope
            run = {"simulators": {"verilator": info}}
            display = suite_progress.display_counts(run, "verilator", info["counts"])
            self.assertEqual(sum(display.values()), 5)
            self.assertEqual(display["contested"], 1)
            self.assertEqual(display["not_applicable"], 1)
            self.assertEqual(display["fail"], 1)
            self.assertIn("1/3", history.normative_table([info], "en"))
            self.assertIn("1/3", history.normative_table([info], "ja"))
        # A missing probe is not unsupported and is not a fabricated observation.
        data["tests"].pop(b)
        self.assertEqual(p.scope(data, entries, inventory)["interpretation"][b]["observation"], "missing")

    def test_svg_and_legacy_snapshot(self):
        entries = p.policy()
        case = next(iter(entries))
        data = {"simulator": "ghost", "name": "Ghost", "version": "private build",
                "tests": {case: {"status": "pass", "reason": p.D_REASON}}}
        info = history.summarize(data, None)
        self.assertEqual(history.normative_table([info]), "")
        info["normative_scope"] = p.scope(data, entries, {case: {}})
        run = {"suite_commit": "a" * 40, "run_url": "https://example.test/123",
               "time": "2026-12-11T01:00:00Z", "tests": 1, "chapters": {"37": 1},
               "simulators": {"ghost": info}}
        coverage = {"registered": 1, "mapped": 0, "executed": 0}
        for lang in ("en", "ja"):
            svg = suite_progress.render(run, coverage, {"ghost": info["counts"]}, lang)
            ET.fromstring(svg)
            self.assertIn("1/1", svg)  # raw match
            self.assertIn("0/0", svg)  # no applicable normative result
            self.assertIn("D=1", svg)


if __name__ == "__main__":
    unittest.main()
