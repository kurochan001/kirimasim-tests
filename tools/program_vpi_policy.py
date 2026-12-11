"""Machine-readable interpretation-only policy and neutral Nightly scoring.

Only explicitly designated unresolved probes are excluded. Raw four-status
results and the historical denominator remain unchanged. No previous-run
evidence is merged into the current observation.
"""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import functools
import hashlib
import json
import re
from pathlib import Path

import suite_results

ROOT = suite_results.ROOT
LEDGER = ROOT / "coverage/interpretation-splits.json"
D_REASON = "interpretation observation D: verified diagram reading"
O_REASON = "contested standard reading: verified alternative"
UNAVAILABLE = "program VPI unsupported: "
FAILURE = "program VPI failure: "


@functools.lru_cache(maxsize=1)
def policy():
    entries = json.loads(LEDGER.read_text(encoding="utf-8"))["entries"]
    selected = {}
    for e in entries:
        if e.get("scoring") != "interpretation_only" or e["status"] != "unresolved":
            continue
        case = e["test"]
        if case in selected or e["kind"] != "contested" or e["expectation_follows"] != "a":
            raise ValueError("invalid interpretation-only entry")
        profiles = e["observations"]
        if set(profiles) != {"D", "O"} or profiles["D"] == profiles["O"]:
            raise ValueError("invalid interpretation profiles")
        test = ROOT / "tests" / (case + ".sv")
        if suite_results.expected_output(test) != "\n".join(profiles["D"]) + "\n":
            raise ValueError("interpretation D profile no longer matches the fixture")
        if not (ROOT / "tests" / (e["normative_test"] + ".sv")).is_file():
            raise ValueError("missing normative companion")
        selected[case] = e
    return selected


def companions():
    return {e["normative_test"] for e in policy().values()}


def digest():
    h = hashlib.sha256()
    for p in (Path(__file__), LEDGER):
        h.update(p.relative_to(ROOT).as_posix().encode() + b"\0")
        h.update(p.read_bytes())
    return h.hexdigest()


def diagnostic_error(messages):
    # Do not turn a runtime error or fatal into a successful observation
    # merely because the normalized stdout has the expected lines.
    return bool(re.search(r"(?im)^\s*(?:\[\d+\]\s*)?(?:%?error|%?fatal)\s*[:\[]", messages))


def observation(test, stdout, returncode, messages):
    """Return D/O only for exact output and normal, error-free completion."""
    case = suite_results.test_id(test)
    if returncode != 0 or diagnostic_error(messages) or suite_results.judge_run(test, returncode, messages):
        return "unexpected"
    if case in policy():
        for name, lines in policy()[case]["observations"].items():
            if stdout == "\n".join(lines) + "\n":
                return name
    if case in policy() or case in companions():
        lines = stdout.splitlines()
        want = suite_results.expected_output(test)
        if want and lines == [want.splitlines()[0], "program VPI declarations unavailable"]:
            return "unsupported"
        if case in policy() and want and lines == [
                want.splitlines()[0], "program or interface declarations unavailable"]:
            return "unsupported"
    return "unexpected"


def result_for_probe(test, stdout, returncode, messages):
    case = suite_results.test_id(test)
    seen = observation(test, stdout, returncode, messages)
    if seen == "D":
        return "pass", D_REASON
    if seen == "O":
        return "known", O_REASON
    if seen == "unsupported":
        return "unsupported", UNAVAILABLE + "required header declarations"
    if (case in companions() and returncode == 0 and not diagnostic_error(messages)
            and not suite_results.judge_run(test, returncode, messages)
            and stdout == suite_results.expected_output(test)):
        return "pass", ""
    if case in companions() and returncode == 0 and not diagnostic_error(messages):
        want = suite_results.expected_output(test).splitlines()
        got = stdout.splitlines()
        # Report only public assertion labels, never raw private stdout.
        bad = [expected.rsplit("=", 1)[0] for expected, actual in zip(want, got)
               if expected != actual]
        if len(want) != len(got):
            bad.append("line count")
        if bad:
            return "fail", FAILURE + "assertions differ: " + ", ".join(bad[:8])
    return "fail", FAILURE + ("nonzero exit or runtime error" if returncode or diagnostic_error(messages)
                             else "unexpected output")


@functools.lru_cache(maxsize=1)
def inventory():
    return {suite_results.test_id(t): suite_results.header(t)
            for t in suite_results.find_tests()
            if suite_results.header(t).get("type") != "formal"}


def not_applicable(fields, sim):
    if "should_fail_because" in fields or suite_results.EXPECTED in fields:
        return False
    alternatives = {key for key in suite_results.EXPECTED_FIELDS[1:] if key in fields}
    return bool(alternatives) and f"expected_stdout_{sim}" not in alternatives


def scope(result, entries=None, tests_inventory=None):
    """Current-run scope, with recorded and missing tests kept separate.

    Tests without a result are never described as unsupported. For a full
    Nightly inventory the normative denominator includes missing records.
    """
    entries = policy() if entries is None else entries
    tests_inventory = inventory() if tests_inventory is None else tests_inventory
    tests = result["tests"]
    sim = result["simulator"]
    interpretation = {}
    normative_checks = {}
    na = {}
    excluded = {s: 0 for s in suite_results.STATUSES}
    for case, e in entries.items():
        if case not in tests_inventory:
            continue
        row = tests.get(case)
        if row is None:
            state, raw = "missing", None
        else:
            raw, reason = row["status"], row.get("reason", "")
            if row.get("inputs_changed"):
                state = "unexpected"
            elif raw == "pass" and reason == D_REASON:
                state = "D"
            elif raw in ("known", "fail") and reason == O_REASON:
                state = "O"
            elif raw == "unsupported" or reason.startswith(UNAVAILABLE):
                state = "unsupported"
            else:
                state = "unexpected"
            excluded[raw] += 1
        interpretation[case] = {"observation": state, "raw_status": raw}
        companion = e["normative_test"]
        norm = tests.get(companion)
        if norm is None:
            normative_checks[companion] = "missing"
        elif norm.get("inputs_changed"):
            normative_checks[companion] = "fail"
        elif norm["status"] == "pass":
            normative_checks[companion] = "pass"
        elif norm["status"] == "unsupported" or norm.get("reason", "").startswith(UNAVAILABLE):
            normative_checks[companion] = "unsupported"
        else:
            normative_checks[companion] = "fail"
    for case, fields in tests_inventory.items():
        if case not in interpretation and not_applicable(fields, sim):
            row = tests.get(case)
            raw = row["status"] if row else None
            na[case] = raw
            if raw is not None:
                excluded[raw] += 1
    relevant = set(tests_inventory) - set(interpretation) - set(na)
    counts = {s: 0 for s in suite_results.STATUSES}
    for case in relevant & tests.keys():
        row = tests[case]
        status = normative_checks.get(case, row["status"])
        if row.get("inputs_changed"):
            status = "fail"
        counts[status] += 1
    return {"schema": 1, "interpretation": interpretation,
            "normative_checks": normative_checks, "not_applicable": na,
            "excluded_counts": excluded, "normative_counts": counts,
            "match": counts["pass"], "total": len(relevant),
            "missing": len(relevant - tests.keys())}
