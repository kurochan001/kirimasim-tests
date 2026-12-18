"""Simulator-neutral scoring for explicitly designated interpretation probes.

The main suite's historical status records and requirement evidence stay
untouched. Two independent supplemental normative VPI probes are included
only in the new test-count metric, not in the main suite inventory or
requirement registry. All counts are computed from current-attempt evidence.
"""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import hashlib
import json
from pathlib import Path

import suite_results

ROOT = suite_results.ROOT
LEDGER = ROOT / "coverage/interpretation-splits.json"
SIMULATORS = ("icarus", "verilator", "kirimasim", "lyra", "ghost", "xezim")
STATUSES = ("pass", "fail", "known", "unsupported")
NOT_APPLICABLE = {"ch5/test_tool_system_function_raw_simulation_time": {"icarus"}}
D_MARKER = "associated interface objects=1 with program owner=1"
O_MARKER = "associated interface objects=0 with program owner=0"


def policy():
    entries = json.loads(LEDGER.read_text(encoding="utf-8"))["entries"]
    chosen = {}
    for entry in entries:
        s = entry.get("scoring")
        if not s or entry["status"] != "unresolved":
            continue
        if (entry["kind"] != "contested" or entry["expectation_follows"] != "a"
                or s.get("policy") != "interpretation_only"
                or s.get("diagram_profile") != "D" or s.get("ownership_profile") != "O"):
            raise ValueError("invalid interpretation-only policy")
        name, companion = entry["test"], s["normative_probe"]
        if name in chosen or companion in chosen.values():
            raise ValueError("duplicate interpretation/companion probe")
        if not all(fixture(case).is_file() for case in (name, companion)):
            raise ValueError("missing interpretation/companion probe")
        chosen[name] = companion
    return chosen


def fixture(case):
    return ROOT / "tests" / (case + ".sv")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checker_digest():
    h = hashlib.sha256()
    for name in ("tools/program_vpi_scope.py", "tools/run_program_vpi.py",
                 "tools/run_icarus.py", "tools/run_verilator.py", "tools/run_ghost.py",
                 "tools/run_xezim.py", "tools/run_kirimasim.py",
                 "tools/suite_results.py", "tools/normalize_output.py",
                 "coverage/interpretation-splits.json"):
        h.update(name.encode() + b"\0")
        h.update((ROOT / name).read_bytes())
    return h.hexdigest()


def classify(case, output, returncode, diagnostics="", *, interpreted=False):
    """Exact observations only; no arbitrary stdout or diagnostics are published."""
    test = fixture(case)
    want = suite_results.expected_output(test)
    if returncode != 0:
        return {"status": "fail", "reason": "simulation exited unsuccessfully"}
    if suite_results.judge_run(test, returncode, diagnostics):
        return {"status": "fail", "reason": "simulation diagnostic differs"}
    # Do not accept a matching stdout after a fatal/runtime error.
    import re
    if re.search(r"(?im)(?:^|\n)\s*(?:\[\d+\]\s*)?(?:%?error|%?fatal)\b", diagnostics):
        return {"status": "fail", "reason": "simulation reported an error"}
    if interpreted:
        if want is None or want.count(D_MARKER) != 1:
            raise ValueError("diagram oracle no longer matches policy")
        if output == want:
            return {"status": "observed", "profile": "D"}
        if output == want.replace(D_MARKER, O_MARKER):
            return {"status": "observed", "profile": "O"}
        first = want.splitlines()[0]
        if output == first + "\nprogram or interface declarations unavailable\n":
            return {"status": "unsupported", "reason": "VPI header capability unavailable"}
    elif want is not None:
        if output == want:
            return {"status": "pass"}
        if output == want.splitlines()[0] + "\nprogram-vpi header capability unavailable\n":
            return {"status": "unsupported", "reason": "VPI header capability unavailable"}
        # Retain only the names of failed public Boolean assertions, never private output.
        checks = set(want.splitlines()[1:])
        failed = [line[:-2] for line in output.splitlines()
                  if line.endswith("=0") and line[:-2] + "=1" in checks]
        return {"status": "fail", "reason": "normative output differs", "failed_checks": failed}
    return {"status": "fail", "reason": "unexpected interpretation observation"}


def read_sidecar(path, primary_path, result, commit, chosen):
    if path is None or not path.is_file():
        return {}
    side = json.loads(path.read_text(encoding="utf-8"))
    expected = {"schema": 1, "simulator": result["simulator"], "version": result["version"],
                "suite_commit": commit, "primary_sha256": digest(primary_path),
                "checker_sha256": checker_digest()}
    if any(side.get(key) != value for key, value in expected.items()):
        raise ValueError("program VPI receipt does not match this primary artifact and suite")
    if result["simulator"] == "ghost":
        cfg = result["configuration"]
        if (side.get("binary_sha256") != cfg.get("binary_sha256")
                or side.get("profile_sha256") != cfg.get("profile_sha256")):
            raise ValueError("program VPI receipt does not match the private build/profile")
    cases = set(chosen) | set(chosen.values())
    if set(side["tests"]) != cases:
        raise ValueError("incomplete program VPI receipt")
    for case, row in side["tests"].items():
        allowed = ("observed", "unsupported", "fail") if case in chosen else ("pass", "unsupported", "fail")
        if (row["status"] not in allowed
                or row.get("inputs_sha256") != suite_results.input_digest(fixture(case))
                or (row["status"] == "observed" and row.get("profile") not in ("D", "O"))
                or (row["status"] != "observed" and "profile" in row)):
            raise ValueError("invalid/stale program VPI receipt")
    return side["tests"]


def score(result, chosen, expected_core, observations):
    """Exclude only designated interpretation probes and explicit tool-only N/A.

    Missing applicable records remain in the planned denominator and are
    reported separately. Withhold the rate until the recorded scope is complete.
    A supplemental unsupported case remains applicable, not N/A.
    """
    sim, core = result["simulator"], result["tests"]
    core_ids = set(expected_core)
    if not set(core) <= core_ids:
        raise ValueError("unexpected primary test ID in normative scoring")
    excluded = {case for case, tools in NOT_APPLICABLE.items() if sim not in tools} & core_ids
    counts = {s: 0 for s in (*STATUSES, "not_run")}
    interpretation, supplementary = {}, {}
    for case in core_ids - set(chosen) - excluded:
        counts[core.get(case, {"status": "not_run"})["status"]] += 1
    for case, companion in chosen.items():
        raw = core.get(case, {"status": "not_run"})["status"]
        row = dict(observations.get(case, {"status": "not_run"}))
        row["primary_status"] = raw
        interpretation[case] = row
        extra = dict(observations.get(companion, {"status": "not_run"}))
        supplementary[companion] = extra
        counts[extra["status"]] += 1
    return {"counts": counts, "numerator": counts["pass"], "denominator": sum(counts.values()),
            "complete": counts["not_run"] == 0 and set(core) == core_ids
                        and all(x["status"] != "not_run" for x in interpretation.values()),
            "interpretation": interpretation, "supplementary": supplementary,
            "not_applicable": sorted(excluded), "raw_not_applicable_present": len(excluded & core.keys()),
            "recorded_core": len(core), "expected_core": len(core_ids)}


def metrics(scope):
    """Compact public counters for reports and tests."""
    rows = list(scope["interpretation"].values())
    d = sum(x.get("profile") == "D" for x in rows)
    o = sum(x.get("profile") == "O" for x in rows)
    failed = sum(x["status"] == "fail" for x in rows)
    unsupported = sum(x["status"] == "unsupported" for x in rows)
    missing = sum(x["status"] == "not_run" for x in rows)
    return d, o, failed, unsupported, missing
