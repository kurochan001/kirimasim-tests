"""Checks of tools/matching_kit against the current ledgers: a proposal that
validate() would refuse is refused when it is proposed, and the partitions
keep each section in one file."""

import json
import sys
import unittest
from copy import copy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "matching_kit"))
import partition  # noqa: E402
import propose  # noqa: E402


class ProposeChecks(unittest.TestCase):
    UNMAPPED = "test-unmapped-string-length"

    @classmethod
    def setUpClass(cls):
        cls.state = propose.State()

    def unmapped_state(self):
        state = copy(self.state)
        state.rows = {self.UNMAPPED: {"clause": "6.16", "kind": "normal", "checks": []}}
        return state

    def proposal(self, rid: str, test: str, evidence: list) -> dict:
        return {"requirement_id": rid, "test": test, "evidence": evidence,
                "observation": "the stimulus and the values the expected output compares",
                "rationale": "a wrong implementation prints another value on that line"}

    def test_mapped_requirement_is_refused(self):
        row = next(r for r in self.state.rows.values() if r["checks"])
        p = self.proposal(row["id"], row["checks"][0]["test"], row["checks"][0]["evidence"])
        with self.assertRaisesRegex(propose.Rejected, "already mapped"):
            propose.check_record(self.state, p)

    def test_missing_anchor_is_refused(self):
        test = "tests/ch6/test_string_len.sv"
        state = self.unmapped_state()
        anchors = [{"file": test, "contains": "if (s1.len() == 5)"},
                   {"file": str(Path(test).with_suffix(".expected")), "contains": "Test 1 PASS"}]
        proposal = self.proposal(self.UNMAPPED, test, anchors)
        self.assertEqual(propose.check_record(state, proposal)["test"], test)
        anchors[0]["contains"] = "no such text in the test"
        with self.assertRaisesRegex(propose.Rejected, "not found verbatim"):
            propose.check_record(state, proposal)

    def test_missing_clause_citation_is_refused(self):
        proposal = self.proposal(self.UNMAPPED, "tests/ch3/test_timescale_replaced_by_next.sv", [])
        with self.assertRaisesRegex(propose.Rejected, "does not cite clause"):
            propose.check_record(self.unmapped_state(), proposal)

    def test_hold_needs_a_known_disposition(self):
        test = next(iter(self.state.tests))
        rid = next(iter(self.state.rows))
        p = {"test": test, "requirement_ids": [rid], "disposition": "maybe",
             "explanation": "a concrete missing observation of the requirement",
             "evidence": [{"file": test, "contains": "module"}]}
        with self.assertRaisesRegex(propose.Rejected, "disposition"):
            propose.hold_record(self.state, p)

    def test_withdrawn_links_are_known(self):
        withdrawn = json.loads(propose.WITHDRAWN.read_text(encoding="utf-8"))
        self.assertTrue(withdrawn)
        self.assertTrue({(c["test"], rid) for rid, c in withdrawn} <= self.state.withdrawn)


class PartitionChunks(unittest.TestCase):
    def test_sections_stay_whole(self):
        clause_of = {f"r{i}": c for i, c in enumerate(["1.1"] * 3 + ["1.2"] * 5 + ["2.1"] * 4)}
        groups = partition.chunks(sorted(clause_of), clause_of, target=4)
        self.assertEqual(sorted(i for g in groups for i in g), sorted(clause_of))
        for g in groups:
            for clause in {clause_of[i] for i in g}:
                self.assertTrue(all(clause_of[i] != clause for h in groups if h is not g for i in h))


if __name__ == "__main__":
    unittest.main()
