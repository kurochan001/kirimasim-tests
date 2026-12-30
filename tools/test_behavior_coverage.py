"""Regression tests against inflated behavioral coverage or stale pass evidence."""

import copy
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import behavior_coverage as coverage
import doc_localization
import run_dpi_binary_compatibility
import run_ghost_coverage_database
import run_ghost_dpi_load
import run_ghost_evcd
import run_ghost_library_cells
import run_icarus_control
import run_language_diagnostics
import run_mailbox_bound_domain
import run_protect_encryption
import run_protect_pragma_syntax
import run_slang_source_checks
import run_verilator_dpi_context
import run_verilator_libmap
import run_vpi_compatibility_headers
import suite_results


class BehaviorCoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((coverage.DATA / "standard-sections.json").read_text(encoding="utf-8"))
        cls.registry = json.loads((coverage.DATA / "behaviors.json").read_text(encoding="utf-8"))

    def setUp(self):
        self.inv = copy.deepcopy(self.inventory)
        # A small requirements fixture; don't accidentally certify other sections.
        for s in self.inv["sections"]:
            if s["review"] == "complete":
                s["review"] = "in_progress"
        first = next(r for r in self.registry["requirements"] if r["id"] == "SV2023-4.9.3-RHS-SAMPLED")
        self.reg = {"schema": 1, "requirements": [copy.deepcopy(first)]}

    def validated(self):
        return coverage.validate(self.inv, self.reg)

    def assert_invalid(self, text):
        with self.assertRaisesRegex(coverage.InvalidCoverage, text):
            self.validated()

    def result(self, status="pass", simulator="icarus", row=None):
        r = row or self.reg["requirements"][0]
        check = r["checks"][0]
        test = coverage.ROOT / check["test"]
        return {"simulator": simulator, "name": simulator,
                "version": "Icarus Verilog version 13.0 (stable) (v13_0)",
                "generated_at": "2026-10-22T00:00:00+00:00",
                "runner_sha256": suite_results.runner_digest(simulator),
                "tests": {suite_results.test_id(test): {
                    "status": status, "inputs_sha256": suite_results.input_digest(test)}}}

    def execute(self, result, rows=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "result.json"
            path.write_text(json.dumps(result), encoding="utf-8")
            # Exercise profile validation on synthetic inputs, independently of
            # the publication policy for actual result files.
            with mock.patch.object(coverage, "EXCLUDED_SIMULATORS", set()):
                return coverage.execution(rows or self.validated()[1], [path])

    def test_excluded_simulator_is_never_published_even_with_fresh_provenance(self):
        result = self.result(simulator="ghost")
        result["name"] = "Ghost"
        result["version"] = "private build 123456789abc"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "renamed.json"
            path.write_text(json.dumps(result), encoding="utf-8")
            execution, ignored = coverage.execution(self.validated()[1], [path])
        self.assertEqual(ignored, [])
        self.assertEqual(execution["executed"], [])
        self.assertEqual(execution["snapshots"], [])

    def test_evcd_file_evidence_requires_matching_profile_and_fresh_checker(self):
        row = copy.deepcopy(next(r for r in self.registry["requirements"]
                                 if r["id"] == "SV2023-21.7.3.6.1-EXTRACT-VCDCLOSE"))
        self.reg["requirements"] = [row]
        _, rows = self.validated()
        regular = {**rows[0], "id": "regular", "checks": [
            {k: v for k, v in check.items() if k != "evidence_profile"} for check in row["checks"]
        ]}
        rows.append(regular)
        result = self.result(simulator="ghost")
        for check in row["checks"]:
            test = coverage.ROOT / check["test"]
            result["tests"][suite_results.test_id(test)] = {
                "status": "pass", "inputs_sha256": suite_results.input_digest(test),
            }

        runs, ignored = self.execute(result, rows)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["executed"], ["regular"])
        result["configuration"] = {"evidence_profile": run_ghost_evcd.PROFILE,
                                   "checker_sha256": run_ghost_evcd.checker_digest()}
        runs, ignored = self.execute(result, rows)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["executed"], [row["id"]])

        for change in ("checker", "unexpected fixture"):
            with self.subTest(change=change):
                invalid = copy.deepcopy(result)
                if change == "checker":
                    invalid["configuration"]["checker_sha256"] = "stale"
                else:
                    invalid["tests"]["ch21/not_a_waveform_fixture"] = {"status": "pass"}
                runs, ignored = self.execute(invalid, rows)
                self.assertEqual(runs["executed"], [])
                self.assertIn("unknown or stale evidence profile", ignored[0])

    def test_evcd_mapping_requires_an_anchor_in_the_file_checker(self):
        row = copy.deepcopy(next(r for r in self.registry["requirements"]
                                 if r["id"] == "SV2023-21.7.3.6.1-EXTRACT-VCDCLOSE"))
        self.reg["requirements"] = [row]
        check = row["checks"][0]
        check["evidence"] = [a for a in check["evidence"] if a["file"] != run_ghost_evcd.CHECKER]
        self.assert_invalid("mapping must identify the evidence checker")

    def test_coverage_database_results_apply_only_to_the_selected_operation(self):
        requirements = {
            "set-name": "SV2023-19.9-EXTRACT-SET-DATABASE-NAME",
            "load": "SV2023-19.9-EXTRACT-LOAD-DATABASE",
        }
        self.reg["requirements"] = [copy.deepcopy(row) for row in self.registry["requirements"]
                                    if row["id"] in requirements.values()]
        result = self.result(simulator="ghost")
        runs, ignored = self.execute(result)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["executed"], [])

        checker = run_ghost_coverage_database
        for scenario, requirement in requirements.items():
            with self.subTest(scenario=scenario):
                result["configuration"] = {"evidence_profile": checker.SCENARIOS[scenario][0],
                                           "checker_sha256": checker.checker_digest()}
                runs, ignored = self.execute(result)
                self.assertEqual(ignored, [])
                self.assertEqual(runs["executed"], [requirement])

    def test_advisory_coverage_needs_a_qualified_diagnostic_result(self):
        rid = "SV2023-9.2.2.2-EXTRACT-COMBINATIONAL-CHECK"
        row = next(r for r in self.registry["requirements"] if r["id"] == rid)
        self.reg["requirements"] = [copy.deepcopy(row)]
        result = self.result(simulator="verilator")
        result["version"] = "Verilator 5.054"
        runs, ignored = self.execute(result)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["executed"], [])

        checker = run_language_diagnostics
        result["configuration"] = {"evidence_profile": checker.PROFILES["verilator"],
                                   "checker_sha256": checker.checker_digest()}
        runs, ignored = self.execute(result)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["executed_reproducible"], [rid])

    def test_profile_excludes_ordinary_and_wrong_simulator_results(self):
        cases = (
            ("SV2023-3.10-EXTRACT-LIBRARY-CELL-CATEGORIES", "ghost", run_ghost_library_cells),
            ("SV2023-H.4-EXTRACT-PORTABLE", "ghost", run_dpi_binary_compatibility),
            ("SV2023-H.9.3-EXTRACT-UNIQUE-KEY", "ghost", run_dpi_binary_compatibility),
            ("SV2023-J.4-EXTRACT-STAGES", "ghost", run_ghost_dpi_load),
            ("SV2023-20.2-EXTRACT-STOP", "icarus", run_icarus_control),
            ("SV2023-33.3.1.1-EXTRACT-PATH-SPEC-PRIORITY", "verilator", run_verilator_libmap),
            ("SV2023-33.3.1.1-EXTRACT-PATH-LIBRARY-AMBIGUITY", "verilator", run_verilator_libmap),
        )
        for requirement, simulator, checker in cases:
            with self.subTest(requirement=requirement, profile=checker.PROFILE):
                row = copy.deepcopy(next(r for r in self.registry["requirements"] if r["id"] == requirement))
                self.reg["requirements"] = [row]
                result = self.result(simulator=simulator)
                runs, ignored = self.execute(result)
                self.assertEqual(ignored, [])
                self.assertEqual(runs["executed"], [])

                result["configuration"] = {"evidence_profile": checker.PROFILE,
                                           "checker_sha256": checker.checker_digest()}
                runs, ignored = self.execute(result)
                self.assertEqual(ignored, [])
                if row["kind"] == "error":
                    self.assertEqual(runs["executed_reproducible"], [])
                    self.assertEqual(runs["snapshots"][0]["outcomes"][requirement], "unreviewed_oracle")
                else:
                    self.assertEqual(runs["executed"], [requirement])
                    self.assertEqual(runs["executed_reproducible"],
                                     [requirement] if simulator != "ghost" else [])

                failing = copy.deepcopy(result)
                next(iter(failing["tests"].values()))["status"] = "fail"
                runs, ignored = self.execute(failing)
                self.assertEqual(ignored, [])
                self.assertEqual(runs["executed"], [])

                wrong_simulator = "icarus" if simulator == "ghost" else "ghost"
                result["simulator"] = wrong_simulator
                result["runner_sha256"] = suite_results.runner_digest(wrong_simulator)
                runs, ignored = self.execute(result)
                self.assertEqual(runs["executed"], [])
                self.assertIn("unknown or stale evidence profile", ignored[0])

    def test_diagnostic_only_mapping_requires_the_exact_regex_anchor(self):
        row = next(r for r in self.registry["requirements"]
                   if r["id"] == "SV2023-20.10.1-EXTRACT-ELABORATION-ERROR")
        self.reg["requirements"] = [copy.deepcopy(row)]
        self.validated()
        check = self.reg["requirements"][0]["checks"][0]
        check["evidence"] = [anchor for anchor in check["evidence"]
                             if not anchor["contains"].startswith(":expected_stderr_regex:")]
        self.assert_invalid("mapping must identify the checked output/diagnostic")

    def test_standalone_qualifications_do_not_count_as_simulation(self):
        for requirement, simulator, checker in (
            ("SV2023-34.5.9.1-EXTRACT-KEYWORD-SYNTAX", "slang", run_protect_pragma_syntax),
            ("SV2023-34.2-EXTRACT-PROTECT-SEQUENCE", "slang", run_slang_source_checks),
            ("SV2023-34.3.1-EXTRACT-SESSION-KEY-OPTION", "hdl-encrypt", run_protect_encryption),
            ("SV2023-H.6.5-EXTRACT-INSTRUMENT", "verilator-codegen", run_verilator_dpi_context),
            ("SV2023-36.12.2.1-EXTRACT-ONE-CONSISTENT-MODE", "vpi-header-compiler", run_vpi_compatibility_headers),
        ):
            with self.subTest(requirement=requirement):
                row = copy.deepcopy(next(r for r in self.registry["requirements"] if r["id"] == requirement))
                self.reg["requirements"] = [row]
                result = self.result(simulator="verilator")
                execution, ignored = self.execute(result)
                self.assertEqual((execution["executed"], ignored), ([], []))

                result["configuration"] = {"evidence_profile": checker.PROFILE,
                                           "checker_sha256": checker.checker_digest()}
                result["simulator"] = simulator
                execution, ignored = self.execute(result)
                self.assertEqual(execution["executed"], [])
                self.assertIn("legacy, unknown, or stale runner provenance", ignored[0])

    def test_header_error_mapping_requires_its_compiler_diagnostic(self):
        rid = "SV2023-36.12.2.1-EXTRACT-ONE-CONSISTENT-MODE"
        row = next(r for r in self.registry["requirements"] if r["id"] == rid)
        self.reg["requirements"] = [copy.deepcopy(row)]
        check = self.reg["requirements"][0]["checks"][0]
        self.validated()
        profile = check.pop("evidence_profile")
        self.assert_invalid("negative/positive case mismatch")
        check["evidence_profile"] = profile
        check["evidence"] = [a for a in check["evidence"]
                             if run_vpi_compatibility_headers.DIAGNOSTIC_ANCHOR not in a["contains"]]
        self.assert_invalid("mapping must identify the checked output/diagnostic")

    def test_vpi_errors_need_the_application_check_and_observed_error(self):
        row = next(r for r in self.registry["requirements"]
                   if r["id"] == "SV2023-38.36.2-EXTRACT-TIME-CALLBACK-STRUCTURE")
        self.reg["requirements"] = [copy.deepcopy(row)]
        self.validated()
        check = self.reg["requirements"][0]["checks"][0]
        evidence = check["evidence"]
        for token in ("vpi_chk_error", "vpi-error=1"):
            with self.subTest(missing=token):
                check["evidence"] = [a for a in evidence if token not in a["contains"]]
                self.assert_invalid("negative/positive case mismatch")

    def test_runtime_error_mapping_requires_output_and_exact_diagnostic_anchors(self):
        row = next(r for r in self.registry["requirements"]
                   if r["id"] == "SV2023-21.4-EXTRACT-FILE-ADDRESS-RANGE-ERROR")
        self.reg["requirements"] = [copy.deepcopy(row)]
        self.validated()
        check = self.reg["requirements"][0]["checks"][0]
        evidence = check["evidence"]
        for missing in ("expected output", "diagnostic"):
            with self.subTest(missing=missing):
                check["evidence"] = [
                    anchor for anchor in evidence
                    if not (anchor["file"].endswith(".expected") if missing == "expected output"
                            else anchor["contains"].startswith(":expected_stderr_regex:"))
                ]
                self.assert_invalid("mapping must identify the checked output/diagnostic")

    def test_undefined_input_observation_requires_its_own_profile_and_entry_anchor(self):
        checker = run_mailbox_bound_domain
        rid, = checker.UNDEFINED_INPUT_REQUIREMENTS
        row = copy.deepcopy(next(r for r in self.registry["requirements"] if r["id"] == rid))
        self.reg["requirements"] = [row]
        _, rows = self.validated()
        check = row["checks"][0]

        result = self.result(simulator="ghost")
        result["version"] = "private build 123456789abc"
        execution, ignored = self.execute(result, rows)
        self.assertEqual((execution["executed"], ignored), ([], []))
        result["configuration"] = {"evidence_profile": checker.PROFILE,
                                   "checker_sha256": checker.checker_digest()}
        execution, ignored = self.execute(result, rows)
        self.assertEqual((execution["executed"], ignored), ([rid], []))

        profile = check.pop("evidence_profile")
        self.assert_invalid("negative/positive case mismatch")
        check["evidence_profile"] = profile
        check["evidence"] = [a for a in check["evidence"] if checker.UNDEFINED_INPUT_ANCHOR not in a["contains"]]
        self.assert_invalid("mapping must identify the checked output/diagnostic")

    def test_runtime_error_simulation_pass_counts_with_fresh_provenance(self):
        row = next(r for r in self.registry["requirements"]
                   if r["id"] == "SV2023-21.4-EXTRACT-FILE-ADDRESS-RANGE-ERROR")
        self.reg["requirements"] = [copy.deepcopy(row)]
        result = self.result(simulator="ghost")
        result["version"] = "private build 123456789abc"
        runs, ignored = self.execute(result)
        self.assertEqual(ignored, [])
        self.assertEqual(runs["snapshots"][0]["outcomes"][row["id"]], "pass")
        next(iter(result["tests"].values()))["status"] = "fail"
        runs, _ = self.execute(result)
        self.assertNotIn(row["id"], runs["executed"])

    def test_error_group_requires_a_diagnostic_or_rejection_member(self):
        row = copy.deepcopy(next(r for r in self.registry["requirements"]
                                 if r["id"] == "SV2023-29.3.5-EXTRACT-UDP-NO-Z-TABLE"))
        self.reg["requirements"] = [row]
        self.validated()
        row["checks"] = [check for check in row["checks"]
                         if check["test"].endswith("uses_explicit_unknown_rows.sv")]
        row["check_groups"][0]["tests"] = [check["test"] for check in row["checks"]]
        self.assert_invalid("error check group needs a diagnostic or rejection witness")

    def test_error_group_combines_simulated_output_and_pinned_rejection(self):
        row = next(r for r in self.registry["requirements"]
                   if r["id"] == "SV2023-29.3.5-EXTRACT-UDP-NO-Z-TABLE")
        self.reg["requirements"] = [copy.deepcopy(row)]
        result = self.result(simulator="verilator")
        result["version"] = "Verilator 5.052 release v5.052"
        for check in row["checks"]:
            test = coverage.ROOT / check["test"]
            result["tests"][suite_results.test_id(test)] = {
                "status": "pass", "inputs_sha256": suite_results.input_digest(test),
            }
        execution, _ = self.execute(result)
        self.assertIn(row["id"], execution["executed"])
        result["version"] = "Verilator 5.054 release v5.054"
        execution, _ = self.execute(result)
        self.assertEqual(execution["snapshots"][0]["outcomes"][row["id"]], "unreviewed_oracle")

    def test_history_drops_snapshots_of_unknown_simulators_and_counts_them(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history.json"
            old = {"executed": 3, "execution": {"snapshots": [
                {"simulator": "icarus"}, {"simulator": "nvc"}, {"simulator": "other"}]}}
            path.write_text(json.dumps({"schema": 1, "runs": [old]}), encoding="utf-8")
            coverage.append_history(path, {"executed": 4, "execution": {"snapshots": []}})
            runs = json.loads(path.read_text(encoding="utf-8"))["runs"]
        self.assertEqual([s["simulator"] for s in runs[0]["execution"]["snapshots"]],
                         ["icarus", "nvc"])
        self.assertEqual((runs[0]["executed"], runs[0]["dropped_snapshots"]), (3, 1))
        self.assertEqual(len(runs), 2)

    def test_a_rerun_replaces_the_entry_of_its_run(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history.json"
            for executed, url in ((3, "https://example.test/runs/1"), (4, "https://example.test/runs/2"),
                                  (5, "https://example.test/runs/2"), (6, None)):
                entry = {"executed": executed, "execution": {"snapshots": []}}
                if url:
                    entry["run_url"] = url
                coverage.append_history(path, entry)
            runs = json.loads(path.read_text(encoding="utf-8"))["runs"]
        self.assertEqual([(r["executed"], r.get("run_url")) for r in runs],
                         [(3, "https://example.test/runs/1"), (5, "https://example.test/runs/2"),
                          (6, None)])

    def test_a_history_directory_keeps_one_file_per_day_with_references_across_files(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history"
            same, changed = ["SV2023-A", "SV2023-B"], ["SV2023-A"]
            for day, executed in (("2026-11-20", same), ("2026-11-21", same), ("2026-11-21", changed),
                                  ("2026-11-19", same)):
                coverage.append_history(path, {"generated_at": day + "T01:00:00+00:00", "execution": {
                    "snapshots": [{"simulator": "icarus", "executed": list(executed)}]}})
            self.assertEqual(sorted(p.name for p in path.iterdir()), ["2026-11-20.json", "2026-11-21.json"])
            second = json.loads((path / "2026-11-21.json").read_text(encoding="utf-8"))["runs"]
            # The run measured with an earlier date stays after the runs before it.
            self.assertEqual(len(second), 3)
            self.assertEqual(second[0]["execution"]["snapshots"][0]["executed"],
                             {"same_as_sha256": coverage.executed_digest(same)})
            data = coverage.read_history(path)
            coverage.expand_history_lists(data)
            self.assertEqual([r["execution"]["snapshots"][0]["executed"] for r in data["runs"]],
                             [same, same, changed, same])

    def test_a_history_directory_takes_over_the_single_file_once(self):
        with tempfile.TemporaryDirectory() as directory:
            legacy = Path(directory) / "behavior-history.json"
            for day in ("2026-11-18", "2026-11-19"):
                coverage.append_history(legacy, {"generated_at": day + "T00:00:00+00:00", "executed": day,
                                                 "execution": {"snapshots": []}})
            before = coverage.read_history(legacy)
            path = Path(directory) / "behavior-history"
            coverage.append_history(path, {"generated_at": "2026-11-21T00:00:00+00:00", "executed": "new",
                                           "execution": {"snapshots": []}})
            self.assertFalse(legacy.exists())
            self.assertEqual([r["executed"] for r in coverage.read_history(path)["runs"]],
                             [r["executed"] for r in before["runs"]] + ["new"])
            unexpected = path / "notes.json"
            unexpected.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(coverage.InvalidCoverage, "unexpected file"):
                coverage.read_history(path)

    def test_history_keeps_a_repeated_executed_list_once(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history.json"
            same, changed = ["SV2023-A", "SV2023-B"], ["SV2023-A"]
            for executed in (same, same, changed):
                coverage.append_history(path, {"execution": {"snapshots": [
                    {"simulator": "icarus", "executed": list(executed)}]}})
            data = json.loads(path.read_text(encoding="utf-8"))
            lists = [run["execution"]["snapshots"][0]["executed"] for run in data["runs"]]
            self.assertEqual(lists, [same, {"same_as_sha256": coverage.executed_digest(same)}, changed])
            coverage.expand_history_lists(data)
            self.assertEqual([run["execution"]["snapshots"][0]["executed"] for run in data["runs"]],
                             [same, same, changed])

    def test_history_keeps_a_list_whose_first_copy_is_dropped(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history.json"
            listed = ["SV2023-A"]
            reference = {"same_as_sha256": coverage.executed_digest(listed)}
            old = {"execution": {"snapshots": [{"simulator": "other", "executed": list(listed)},
                                               {"simulator": "icarus", "executed": reference}]}}
            path.write_text(json.dumps({"schema": 1, "runs": [old]}), encoding="utf-8")
            coverage.append_history(path, {"execution": {"snapshots": []}})
            runs = json.loads(path.read_text(encoding="utf-8"))["runs"]
        self.assertEqual(runs[0]["execution"]["snapshots"], [{"simulator": "icarus", "executed": listed}])

    def test_history_rejects_an_unknown_list_reference_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "behavior-history.json"
            data = {"schema": 1, "runs": [{"execution": {"snapshots": [
                {"simulator": "icarus", "executed": {"same_as_sha256": "0" * 64}}]}}]}
            original = json.dumps(data).encode("utf-8")
            path.write_bytes(original)
            with self.assertRaisesRegex(coverage.InvalidCoverage, "unknown executed list"):
                coverage.append_history(path, {"execution": {"snapshots": []}})
            self.assertEqual(path.read_bytes(), original)

    def test_reproducible_execution_counts_only_icarus_verilator_and_sby(self):
        rid = self.reg["requirements"][0]["id"]
        for simulator, counted in (("icarus", True), ("verilator", True), ("sby", True),
                                   ("ghost", False), ("kirimasim", False), ("lyra", False),
                                   ("xezim", False)):
            with self.subTest(simulator=simulator):
                execution, ignored = self.execute(self.result(simulator=simulator))
                self.assertEqual(ignored, [])
                self.assertIn(rid, execution["executed"])
                self.assertEqual(rid in execution["executed_reproducible"], counted)

    def test_no_requirement_inferred_from_thousands_of_citations(self):
        self.reg["requirements"] = []
        sections, rows = self.validated()
        stats = coverage.summarize(sections, rows, {"executed": []})
        self.assertEqual(stats["registered"], 0)
        self.assertIsNone(stats["registered_percent"])
        self.assertIsNone(stats["whole_standard_percent"])

    def test_registered_full_coverage_does_not_mean_standard_full_coverage(self):
        sections, rows = self.validated()
        stats = coverage.summarize(sections, rows, {"executed": [rows[0]["id"]]})
        self.assertEqual(stats["registered_percent"], 100)
        self.assertIsNone(stats["whole_standard_percent"])
        self.assertIsNone(stats["whole_standard_executed_percent"])

    def test_complete_audit_can_still_have_unmapped_obligations(self):
        self.reg["requirements"][0]["checks"] = []
        sections, rows = self.validated()
        small = {"4.9.3": {"kind": "normative", "review": "complete"},
                 "P": {"kind": "informative", "review": "unreviewed"}}
        stats = coverage.summarize(small, rows, {"executed": []}, denominator_reviewed=True)
        self.assertEqual(stats["whole_standard_percent"], 0)
        self.assertEqual(stats["unmapped"], 1)

    def test_complete_design_coverage_can_still_lack_execution_evidence(self):
        _, rows = self.validated()
        stats = coverage.summarize({"4.9.3": {"kind": "normative", "review": "complete"}},
                                   rows, {"executed": []}, denominator_reviewed=True)
        self.assertEqual(stats["whole_standard_percent"], 100)
        self.assertEqual(stats["whole_standard_executed_percent"], 0)

    def test_reading_all_source_does_not_approve_overlapping_requirement_units(self):
        _, rows = self.validated()
        stats = coverage.summarize({"4.9.3": {"kind": "normative", "review": "complete"}},
                                   rows, {"executed": [rows[0]["id"]]})
        self.assertEqual(stats["extraction_progress_percent"], 100)
        self.assertEqual(stats["registered_percent"], 100)
        self.assertIsNone(stats["whole_standard_percent"])

    def test_source_review_evidence_cannot_be_removed_from_baseline(self):
        sections, rows = self.validated()
        before = coverage.baseline(sections, rows)
        before["source_reviewed_sections"] = ["4.9.3"]
        after = {**before, "source_reviewed_sections": []}
        with self.assertRaisesRegex(coverage.InvalidCoverage, "source review regression"):
            coverage.check_baseline(before, after)

    def measured(self, rows=None, source_complete=True, reviewed=False, executed=None):
        sections, fixture = self.validated()
        return coverage.measurement(sections, rows or fixture,
                                    {"executed": executed or []},
                                    {"source_review_complete": source_complete}, reviewed, "inventory")

    def test_provisional_denominator_keeps_holds_and_unmapped_rows(self):
        _, rows = self.validated()
        held = {**rows[0], "id": "HELD", "mapped": False, "checks": [],
                "interpretation_issue": "CONFLICT"}
        missing = {**held, "id": "MISSING"}
        missing.pop("interpretation_issue")
        stats = self.measured(rows + [held, missing], executed=[rows[0]["id"]])
        self.assertAlmostEqual(stats["provisional_design_percent"], 100 / 3)
        self.assertAlmostEqual(stats["provisional_execution_percent"], 100 / 3)
        self.assertEqual(stats["whole_standard_status"], "provisional")
        self.assertEqual(stats["requirement_status_counts"], {
            "pass": 1, "mapped_without_pass": 0, "unmapped": 1, "interpretation_pending": 1})

    def test_partial_source_cannot_be_reported_as_provisional_full_scope(self):
        result = self.measured(source_complete=False)
        self.assertEqual(result["whole_standard_status"], "source_incomplete")
        self.assertIsNone(result["provisional_design_percent"])
        self.assertIsNone(result["provisional_execution_percent"])

    def test_compact_report_drops_provisional_wording_once_confirmed(self):
        snapshot = json.loads((coverage.DATA / "behavior-summary.json").read_text(encoding="utf-8"))
        for status, heading in (("confirmed", "## 全規格の要求台帳に対する値"),
                                ("provisional", "## 全規格の要求台帳に対する暫定値")):
            with self.subTest(status=status):
                text = coverage.compact_report({**snapshot, "whole_standard_status": status})
                self.assertIn(heading + "\n", text)
                self.assertEqual("意味の重複整理前" in text, status != "confirmed")

    def test_bilingual_reports_preserve_unseen_build_versions_and_timestamps(self):
        sections, rows = self.validated()
        for version, timestamp in (
                ("Verilator 5.055 devel rev v5.054-25-g1b275150",
                 "2026-11-01T23:50:27.425685+00:00"),
                ("Future build `candidate` (custom label: 日本語)",
                 "2026-12-03T04:05:06.789123-09:30")):
            with self.subTest(version=version), tempfile.TemporaryDirectory() as directory:
                result = self.result()
                result.update(version=version, generated_at=timestamp)
                runs, ignored = self.execute(result)
                original = copy.deepcopy(runs)
                snapshot = json.loads((coverage.DATA / "behavior-summary.json").read_text(encoding="utf-8"))
                snapshot["execution"] = runs
                full = coverage.report(self.inv, sections, rows, runs, ignored)
                # Isolate execution evidence from unrelated fixture-only prose.
                evidence = full.split("## 実行証跡\n", 1)[1].split("\n## 章・附属書別", 1)[0]
                for canonical, text in (
                        (coverage.REPORT, "# IEEE 1800-2023 要求カバレッジ\n\n" + evidence),
                        (coverage.SUMMARY_REPORT, coverage.compact_report(snapshot))):
                    target = Path(directory) / canonical.name
                    outputs = doc_localization.export_versions(target, text, canonical)
                    self.assertEqual(len(outputs), 2)
                    if canonical == coverage.SUMMARY_REPORT:
                        self.assertIn("Icarus Verilog・Verilator・SymbiYosysによる実行確認率", outputs[target])
                        self.assertIn("Execution coverage for Icarus Verilog, Verilator and SymbiYosys",
                                      outputs[target.with_suffix(".en.md")])
                        for output in outputs.values():
                            self.assertNotRegex(output, "Ghostを除く|without Ghost")
                    for output in outputs.values():
                        self.assertIn(version, output)
                        self.assertIn(timestamp, output)
                        self.assertNotRegex(output, r"ZXQPH\d+QXZ")
                self.assertEqual(runs, original)

    def test_an_illegal_test_counts_only_with_the_release_it_names(self):
        # A test recorded with Verilator 5.054 counts with a 5.054 run and not
        # with a 5.052 run, and one recorded with 5.052 the other way round.
        row = next(r for r in self.registry["requirements"]
                   if r["kind"] == "error" and r["checks"] and not r.get("check_groups"))
        test = coverage.ROOT / row["checks"][0]["test"]
        tokens = coverage.suite_results.header(test).get("oracle", "").split()
        for release in ("5.052", "5.054"):
            for version in ("Verilator 5.052 2026-09-05 rev v5.052", "Verilator 5.054 2026-11-01 rev v5.054"):
                with self.subTest(release=release, version=version):
                    self.reg["requirements"] = [copy.deepcopy(row)]
                    sections, rows = self.validated()
                    result = self.result(simulator="verilator", row=rows[0])
                    result["version"] = version
                    oracle = " ".join(["spec"] + [t for t in tokens if not t.startswith("verilator@")]
                                      + [f"verilator@{release}"])
                    with mock.patch.object(coverage.suite_results, "header",
                                           return_value={"oracle": oracle}):
                        runs, _ = self.execute(result, rows)
                    expected = "pass" if version.startswith(f"Verilator {release} ") else "unreviewed_oracle"
                    self.assertEqual(runs["snapshots"][0]["outcomes"][row["id"]], expected)

    def test_bilingual_annex_negative_with_unreviewed_development_oracle(self):
        row = next(r for r in self.registry["requirements"]
                   if r["clause"] == "B" and r["kind"] == "error" and r["checks"])
        self.reg["requirements"] = [copy.deepcopy(row)]
        sections, rows = self.validated()
        result = self.result(simulator="verilator", row=rows[0])
        result["version"] = "Verilator 5.055 devel rev v5.054-25-g1b275150"
        runs, ignored = self.execute(result, rows)
        self.assertEqual(runs["snapshots"][0]["outcomes"][row["id"]], "unreviewed_oracle")
        full = coverage.report(self.inv, sections, rows, runs, ignored)
        requirement = full.split("### " + row["id"] + "\n", 1)[1]
        with tempfile.TemporaryDirectory() as directory:
            outputs = doc_localization.export_versions(Path(directory)/"annex.md",
                "# IEEE 1800-2023 要求カバレッジ\n\n" + requirement, coverage.REPORT)
            self.assertIn("テスト対応あり・実行未確認", outputs[Path(directory)/"annex.md"])
            english = outputs[Path(directory)/"annex.en.md"]
            self.assertIn("execution unconfirmed", english)
            self.assertIn("`B` / `error`", english)
        self.assertEqual(runs["executed"], [])

    def test_linked_file_count_deduplicates_requirements_without_inferring_unlinked_tests(self):
        _, rows = self.validated()
        linked = coverage.ROOT / rows[0]["checks"][0]["test"]
        unlinked = coverage.ROOT / "tests/ch6/test_string_len.sv"
        second = {**rows[0], "id": "SECOND"}
        with mock.patch.object(suite_results, "find_tests", return_value=[linked, unlinked]):
            result = self.measured(rows + [second])
        self.assertEqual(result["test_mapping"], {
            "suite_test_files": 2, "linked_test_files": 1, "unlinked_test_files": 1})
        self.assertEqual(result["requirement_status_counts"]["mapped_without_pass"], 2)

    def test_denominator_identity_ignores_mapping_and_run_progress(self):
        _, rows = self.validated()
        original = self.measured(rows)["denominator"]["sha256"]
        rows[0]["mapped"] = False
        rows[0]["checks"] = []
        self.assertEqual(self.measured(rows, executed=[])["denominator"]["sha256"], original)
        rows[0]["acceptance"] += " An additional observable requirement."
        self.assertNotEqual(self.measured(rows)["denominator"]["sha256"], original)

    def test_outcome_partition_preserves_nonpassing_reasons(self):
        for status in ("pass", "fail", "known", "unsupported"):
            with self.subTest(status=status):
                runs, _ = self.execute(self.result(status))
                run = runs["snapshots"][0]
                self.assertEqual(run["status_counts"][status], 1)
                self.assertEqual(sum(run["status_counts"].values()), 1)

    def grouped_fixture(self):
        row = self.reg["requirements"][0]
        other = coverage.ROOT / "tests/ch4/test_sched_intra_assignment_target.sv"
        fields = suite_results.header(other)
        expected = other.parent / fields["expected_stdout"][1:]
        row["checks"].append({**row["checks"][0],
                              "test": other.relative_to(coverage.ROOT).as_posix(),
                              "inputs_sha256": suite_results.input_digest(other),
                              "evidence": [{"file": other.relative_to(coverage.ROOT).as_posix(),
                                            "contains": "module"},
                                           {"file": expected.relative_to(coverage.ROOT).as_posix(),
                                            "contains": expected.read_text(encoding="utf-8").strip()}]})
        row["check_groups"] = [{"id": "joint-observations",
                                "tests": [c["test"] for c in row["checks"]],
                                "reviewer": "unit-test fixture", "reviewed_on": "2026-10-22",
                                "observation": "Both fixture observations are required together."}]
        return row

    def test_collective_witness_requires_every_member_to_pass(self):
        row = self.grouped_fixture()
        second = coverage.ROOT / row["checks"][1]["test"]
        for state in (None, "known", "unsupported", "fail", "pass"):
            with self.subTest(state=state):
                result = self.result()
                if state:
                    result["tests"][suite_results.test_id(second)] = {
                        "status": state, "inputs_sha256": suite_results.input_digest(second)}
                runs, _ = self.execute(result)
                self.assertEqual(bool(runs["executed"]), state == "pass")
                self.assertEqual(runs["snapshots"][0]["outcomes"][row["id"]], state or "not_run")

    def test_one_complete_alternative_group_is_sufficient(self):
        # Several groups are alternatives (FAQ Q19): one group whose members
        # all pass executes the requirement, whatever the other group did.
        row = self.grouped_fixture()
        first, second = (c["test"] for c in row["checks"])
        group = row["check_groups"][0]
        row["check_groups"] = [{**group, "id": "alternative-1", "tests": [first]},
                               {**group, "id": "alternative-2", "tests": [second]}]
        runs, _ = self.execute(self.result())     # only the first test passed
        self.assertEqual(runs["executed"], [row["id"]])
        self.assertEqual(runs["snapshots"][0]["outcomes"][row["id"]], "pass")
        # No alternative is complete when its only member did not pass.
        row["check_groups"] = [{**group, "id": "alternative-1", "tests": [first, second]},
                               {**group, "id": "alternative-2", "tests": [second]}]
        runs, _ = self.execute(self.result())
        self.assertEqual(runs["executed"], [])

    def test_ungrouped_checks_remain_independent_alternatives(self):
        row = self.grouped_fixture()
        del row["check_groups"]
        self.assertEqual(len(self.execute(self.result())[0]["executed"]), 1)

    def test_collective_witness_cannot_merge_partial_runs(self):
        row = self.grouped_fixture()
        with tempfile.TemporaryDirectory() as directory:
            paths = []
            for index, check in enumerate(row["checks"]):
                result = self.result()
                test = coverage.ROOT / check["test"]
                result["tests"] = {suite_results.test_id(test): {
                    "status": "pass", "inputs_sha256": suite_results.input_digest(test)}}
                path = Path(directory) / f"partial-{index}.json"
                path.write_text(json.dumps(result), encoding="utf-8")
                paths.append(path)
            runs, _ = coverage.execution(self.validated()[1], paths)
        self.assertEqual(runs["executed"], [])

    def test_collective_review_rejects_missing_and_unknown_members(self):
        row = self.grouped_fixture()
        group = row["check_groups"][0]
        original = group["tests"][:]
        group["tests"] = original[:1]
        self.assert_invalid("ungrouped test")
        group["tests"] = original + ["tests/ch4/missing.sv"]
        self.assert_invalid("unknown/duplicate check group member")
        group["tests"] = original
        del group["observation"]
        self.assert_invalid("collective review")

    def test_baseline_prevents_dropping_collective_requirement(self):
        row = self.grouped_fixture()
        sections, rows = self.validated()
        previous = coverage.baseline(sections, rows)
        del row["check_groups"]
        sections, rows = self.validated()
        with self.assertRaisesRegex(coverage.InvalidCoverage, "collective witness changed"):
            coverage.check_baseline(previous, coverage.baseline(sections, rows))

    def test_stale_pass_and_absent_result_have_distinct_outcomes(self):
        stale = self.result()
        next(iter(stale["tests"].values()))["inputs_sha256"] = "old"
        absent = self.result()
        absent["tests"].clear()
        self.assertEqual(self.execute(stale)[0]["snapshots"][0]["status_counts"]["stale"], 1)
        self.assertEqual(self.execute(absent)[0]["snapshots"][0]["status_counts"]["not_run"], 1)

    def test_a_simulator_cannot_inherit_another_simulators_pass(self):
        _, rows = self.validated()
        other = copy.deepcopy(next(r for r in self.registry["requirements"]
                                   if r["id"] == "SV2023-6.19-EXTRACT-UNIQUE-NAMES"))
        other["mapped"] = True
        with tempfile.TemporaryDirectory() as directory:
            paths = []
            for simulator, version, passing in [
                    ("icarus", "Icarus Verilog version 13.0", rows[0]),
                    ("verilator", "Verilator 5.052", other)]:
                result = self.result(simulator=simulator, row=passing)
                result["version"] = version
                path = Path(directory) / (simulator + ".json")
                path.write_text(json.dumps(result), encoding="utf-8")
                paths.append(path)
            runs, _ = coverage.execution(rows + [other], paths)
        self.assertEqual(len(runs["executed"]), 2)
        self.assertEqual([len(s["executed"]) for s in runs["snapshots"]], [1, 1])

    def test_compact_artifacts_and_history_are_reproducible_and_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            data_folder = folder / "coverage"
            shutil.copytree(coverage.DATA, data_folder)
            common = ["--output", str(folder / "full.md"), "--summary-output", str(folder / "short.md"),
                      "--summary-json", str(folder / "short.json")]
            def run(args):
                with (mock.patch.object(coverage, "DATA", data_folder),
                      mock.patch.object(sys, "argv", ["coverage", *args, *common]),
                      contextlib.redirect_stdout(io.StringIO()),
                      contextlib.redirect_stderr(io.StringIO())):
                    return coverage.main()
            self.assertEqual(run(["--update", "--history", str(folder / "history.json")]), 0)
            self.assertEqual(run(["--check"]), 0)
            data = json.loads((folder / "short.json").read_text(encoding="utf-8"))
            history = json.loads((folder / "history.json").read_text(encoding="utf-8"))["runs"][0]
            self.assertNotIn("generated_at", data)
            self.assertIn("generated_at", history)
            self.assertEqual(data["denominator"], history["denominator"])
            self.assertNotIn("outcomes", history["execution"]["snapshots"][0])
            (folder / "short.md").write_text("stale\n", encoding="utf-8")
            self.assertEqual(run(["--check"]), 1)
            self.assertEqual(run(["--update"]), 0)
            (folder / "short.json").write_text("{}\n", encoding="utf-8")
            self.assertEqual(run(["--check"]), 1)

    def test_parent_introductions_are_not_completed_by_children(self):
        sections, rows = self.validated()
        small = {"4.9": {"kind": "normative", "review": "unreviewed"},
                 "4.9.3": {"kind": "normative", "review": "complete"}}
        self.assertIsNone(coverage.summarize(small, rows, {"executed": []})["whole_standard_percent"])

    def test_duplicate_requirement_id_is_rejected(self):
        self.reg["requirements"] *= 2
        self.assert_invalid("duplicate behavior")

    def test_missing_normative_annex_root_is_rejected(self):
        self.inv["sections"] = [s for s in self.inv["sections"] if s["id"] != "H"]
        self.assert_invalid("must include")

    def test_complete_section_without_decomposition_is_rejected(self):
        self.inv["sections"][0].update(review="complete", review_note="reviewed", reviewed_on="2026-10-22")
        self.assert_invalid("no decomposed obligations")

    def test_no_behavior_cannot_hide_a_registered_obligation(self):
        for s in self.inv["sections"]:
            if s["id"] == self.reg["requirements"][0]["clause"]:
                s.update(review="no_behavior", review_note="incorrect", reviewed_on="2026-10-22")
        self.assert_invalid("has a requirement")

    def test_stale_reviewed_inputs_are_rejected(self):
        self.reg["requirements"][0]["checks"][0]["inputs_sha256"] = "0" * 64
        self.assert_invalid("stale reviewed mapping")

    def test_missing_observation_anchor_is_rejected(self):
        self.reg["requirements"][0]["checks"][0]["evidence"][0]["contains"] = "not in source"
        self.assert_invalid("missing observation anchor")

    def test_citation_alone_is_not_evidence(self):
        check = self.reg["requirements"][0]["checks"][0]
        check["evidence"] = [{"file": check["test"], "contains": ":lrm:"}]
        self.assert_invalid("checked output")

    def test_output_alone_without_stimulus_is_rejected(self):
        check = self.reg["requirements"][0]["checks"][0]
        check["evidence"] = check["evidence"][1:]
        self.assert_invalid("stimulus")

    def test_non_input_file_cannot_supply_evidence(self):
        check = self.reg["requirements"][0]["checks"][0]
        check["evidence"].append({"file": "README.md", "contains": "SystemVerilog"})
        self.assert_invalid("not among test inputs")

    def test_outside_repository_path_is_rejected(self):
        self.reg["requirements"][0]["checks"][0]["test"] = "../outside.sv"
        self.assert_invalid("outside repository")

    def test_fresh_actual_pass_counts(self):
        runs, ignored = self.execute(self.result())
        self.assertEqual(runs["executed"], [self.reg["requirements"][0]["id"]])
        self.assertFalse(ignored)

    def test_known_fail_and_unsupported_do_not_count(self):
        for status in ("known", "unsupported", "fail"):
            with self.subTest(status=status):
                runs, ignored = self.execute(self.result(status))
                self.assertFalse(runs["executed"])

    def test_legacy_pass_does_not_count(self):
        result = self.result()
        result.pop("runner_sha256")
        runs, ignored = self.execute(result)
        self.assertFalse(runs["executed"])
        self.assertTrue(ignored)

    def test_changed_runner_pass_does_not_count(self):
        result = self.result()
        result["runner_changed"] = True
        runs, ignored = self.execute(result)
        self.assertFalse(runs["executed"])
        self.assertTrue(ignored)

    def test_stale_test_pass_does_not_count(self):
        result = self.result()
        next(iter(result["tests"].values()))["inputs_sha256"] = "old"
        runs, ignored = self.execute(result)
        self.assertFalse(runs["executed"])
        self.assertEqual(runs["snapshots"][0]["stale_links"], 1)

    def test_changed_during_execution_does_not_count(self):
        result = self.result()
        next(iter(result["tests"].values()))["inputs_changed"] = True
        runs, ignored = self.execute(result)
        self.assertFalse(runs["executed"])

    def test_spec_only_negative_cannot_count_accidental_rejection(self):
        row = copy.deepcopy(next(r for r in self.registry["requirements"]
                                 if r["id"] == "SV2023-7.8.5-NO-REAL-MEMBER"))
        row["mapped"] = True
        runs, _ = self.execute(self.result(row=row), [row])
        self.assertFalse(runs["executed"])

    def test_negative_requires_the_reviewed_simulator_version(self):
        row = copy.deepcopy(next(r for r in self.registry["requirements"]
                                 if r["id"] == "SV2023-6.22.5-NO-HANDLE-REAL"))
        row["mapped"] = True
        result = self.result(row=row)
        result["version"] = "Icarus Verilog version 14.0 (devel)"
        runs, _ = self.execute(result, [row])
        self.assertFalse(runs["executed"])

    def test_baseline_blocks_deletion_unmapping_and_rewording(self):
        sections, rows = self.validated()
        before = coverage.baseline(sections, rows)
        for change in ("delete", "unmap", "relax"):
            with self.subTest(change=change):
                new = copy.deepcopy(rows)
                if change == "delete":
                    new.clear()
                elif change == "unmap":
                    new[0]["mapped"] = False
                else:
                    new[0]["acceptance"] = "Anything is acceptable"
                with self.assertRaises(coverage.InvalidCoverage):
                    coverage.check_baseline(before, coverage.baseline(sections, new))

    def test_baseline_blocks_silent_scope_reduction(self):
        sections, rows = self.validated()
        before = coverage.baseline(sections, rows)
        sections["34"]["kind"] = "informative"
        with self.assertRaises(coverage.InvalidCoverage):
            coverage.check_baseline(before, coverage.baseline(sections, rows))

    def test_history_records_denominator_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "history.json"
            coverage.append_history(path, {"registered": 10, "registry_sha256": "first"})
            coverage.append_history(path, {"registered": 12, "registry_sha256": "second"})
            self.assertEqual([r["registered"] for r in json.loads(path.read_text(encoding="utf-8"))["runs"]], [10, 12])

    def test_update_locks_new_requirements_against_later_removal(self):
        for section in self.inv["sections"]:
            section["review"] = "in_progress"
        for rule in self.reg["requirements"]:
            rule.pop("source_spans", None)
        sections, rows = self.validated()
        initial = coverage.baseline(sections, rows, self.inv["source"])
        extra = copy.deepcopy(self.reg["requirements"][0])
        extra.update(id="SV2023-4.9.3-NEW-BOUNDARY", checks=[],
                     behavior="An additional boundary obligation in the fixture.")
        self.reg["requirements"].append(extra)
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "standard-sections.json").write_text(json.dumps(self.inv), encoding="utf-8")
            (folder / "requirement-source-index.json").write_bytes(
                (coverage.DATA / "requirement-source-index.json").read_bytes())
            (folder / "requirement-audit.json").write_text(json.dumps({
                "schema": 1, "pdf_sha256": self.inv["source"]["pdf_sha256"],
                "text_sha256": json.loads((coverage.DATA / "requirement-source-index.json").read_text(encoding="utf-8"))["text_sha256"],
                "sections": {}}), encoding="utf-8")
            registry_path = folder / "behaviors.json"
            registry_path.write_text(json.dumps(self.reg), encoding="utf-8")
            (folder / "behavior-baseline.json").write_text(json.dumps(initial), encoding="utf-8")
            def run(mode):
                with (mock.patch.object(coverage, "DATA", folder),
                      mock.patch.object(sys, "argv", ["coverage", mode, "--output", str(folder / "report.md")]),
                      contextlib.redirect_stdout(io.StringIO()),
                      contextlib.redirect_stderr(io.StringIO())):
                    return coverage.main()
            self.assertEqual(run("--check"), 1)
            self.assertEqual(run("--update"), 0)
            self.assertEqual(run("--check"), 0)
            self.reg["requirements"].pop()
            registry_path.write_text(json.dumps(self.reg), encoding="utf-8")
            self.assertEqual(run("--check"), 1)


class InputFingerprintTests(unittest.TestCase):
    def test_design_expected_include_c_helper_and_missing_files_affect_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            folder = root / "tests" / "ch1"
            folder.mkdir(parents=True)
            test = folder / "test_case.sv"
            test.write_text('/*\n:expected_stdout: @case.expected\n:vpi_c: @case.c\n'
                            ':dpi_c: bare.c\n:files: missing.dat\n*/\n'
                            '`include "case.svh"\nmodule m; endmodule\n', encoding="utf-8")
            files = [folder / n for n in ("case.expected", "case.c", "case.svh", "bare.c")]
            for path in files:
                path.write_text("original\n", encoding="utf-8")
            with mock.patch.object(suite_results, "ROOT", root):
                digest = suite_results.input_digest(test)
                for path in [test, *files]:
                    original = path.read_bytes()
                    path.write_bytes(original + b"changed\n")
                    self.assertNotEqual(suite_results.input_digest(test), digest)
                    path.write_bytes(original)
                (folder / "missing.dat").write_text("now exists", encoding="utf-8")
                self.assertNotEqual(suite_results.input_digest(test), digest)

    def test_snapshot_writer_detects_inputs_changed_while_running(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            folder = root / "tests" / "ch1"
            folder.mkdir(parents=True)
            test = folder / "test_case.sv"
            test.write_text("module m; endmodule\n", encoding="utf-8")
            with (mock.patch.object(suite_results, "ROOT", root),
                  mock.patch.object(suite_results, "runner_digest", return_value="runner")):
                before = suite_results.fingerprints([test])
                test.write_text("module changed; endmodule\n", encoding="utf-8")
                target = root / "result.json"
                suite_results.write(target, "icarus", "Icarus", "13.0",
                                    {"ch1/test_case": ("pass", "")},
                                    inputs=before, runner_sha256="runner")
                result = json.loads(target.read_text(encoding="utf-8"))["tests"]["ch1/test_case"]
                self.assertTrue(result["inputs_changed"])
                self.assertNotIn("inputs_sha256", result)


if __name__ == "__main__":
    unittest.main()
