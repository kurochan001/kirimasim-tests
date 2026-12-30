"""Guard the publication boundary using synthetic data only."""

import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import behavior_coverage
import interaction_coverage
import results_history as history
import review_candidates
import review_sample
import suite_progress
import sv2023_features


class PublicationPolicyTests(unittest.TestCase):
    def test_nightly_has_no_private_result_producer(self):
        workflow = (history.ROOT / ".github/workflows/nightly.yml").read_text()
        self.assertNotIn("run_ghost", workflow)
        self.assertNotIn("results-ghost", workflow)
        self.assertNotIn("results/ghost", workflow)
        self.assertNotIn("--simulator ghost", workflow)
        self.assertNotIn("ghost", workflow.split("\n  publish:\n", 1)[1].split("runs-on:")[0])

    def test_local_runner_does_not_enable_publication(self):
        self.assertFalse(history.kept("ghost"))
        for module in (interaction_coverage, review_candidates, review_sample,
                       suite_progress, sv2023_features):
            with self.subTest(module=module.__name__):
                self.assertNotIn("ghost", module.SIMULATORS)
        self.assertIn("ghost", behavior_coverage.EXCLUDED_SIMULATORS)

    def test_rerender_and_reimport_remove_private_only_runs_and_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            history.save_json(root / "history.json", {"runs": [
                {"simulators": {"ghost": {}}, "time": "2020-01-01T00:00:00Z",
                 "run_url": "https://example.invalid/excluded"}
            ]})
            for folder in (root / "latest", root / "latest/previous"):
                history.save_json(folder / "ghost.json", {})
            artifact = root / "unrelated-name.json"
            history.save_json(artifact, {"simulator": "ghost"})
            with mock.patch.object(history.suite_stats, "collect",
                                   return_value={"totals": {"tests": 1}, "chapters": {}}):
                history.update(root, [artifact], "a" * 40, "", "2020-01-02T00:00:00Z")
            self.assertEqual(json.loads((root / "history.json").read_text()), {"runs": []})
            self.assertFalse(list((root / "latest").rglob("*.json")))

    def test_committed_snapshots_exclude_private_simulator(self):
        for directory in ("results", "interaction-results", "wave"):
            for path in (history.ROOT / "coverage" / directory).glob("*.json"):
                data = json.loads(path.read_text())
                self.assertNotEqual(data.get("simulator"), "ghost", path)
                if directory == "wave":
                    self.assertNotIn("ghost", str(data.get("configuration")).lower(), path)
