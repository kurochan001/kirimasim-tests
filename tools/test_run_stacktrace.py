"""Exercise the semantic stacktrace output checker."""

import subprocess
import unittest
from unittest.mock import patch

import run_ghost
import run_kirimasim
import run_stacktrace as stacktrace
import suite_results


def trace(*names):
    body = [f"  #{index} {name}" for index, name in enumerate(names)] or ["  (top level)"]
    return "\n".join(["=== Call Stack Trace ===", *body, "======================="])


def fence(marker, body=""):
    return f"{marker}_BEGIN\n{body}\n{marker}_END"


def run(case, stdout, returncode=0, stderr=""):
    fixture = suite_results.ROOT / "tests" / (case + ".sv")
    with patch.object(stacktrace.subprocess, "run",
                      return_value=subprocess.CompletedProcess([], returncode, stdout, stderr)):
        return stacktrace.run(fixture, fixture, case)


class StacktraceCheckerTests(unittest.TestCase):
    def test_result_requires_silent_capture_and_a_displayed_trace(self):
        expected_frame = trace("test_stacktrace_task_and_function_results.inspect_result")
        common = ["type=string nonempty=1", fence("RETURN", expected_frame)]
        for captured, shown, expected in (
            ("", expected_frame, "pass"),
            (expected_frame, expected_frame, "fail"),
            ("", "", "fail"),
        ):
            with self.subTest(captured=bool(captured), shown=bool(shown)):
                output = "\n".join([fence("CAPTURE", captured), *common, fence("TASK", shown)])
                self.assertEqual(run(stacktrace.RESULT, output)[0][0], expected)

    def test_context_distinguishes_missing_or_reordered_callers(self):
        initial = fence("INITIAL", trace("inner_task", "outer_task"))
        after = fence("AFTER", trace())
        for active, expected in (
            (("capture_context", "inner_task", "outer_task"), "pass"),
            (("capture_context",), "fail"),
            (("capture_context", "outer_task", "inner_task"), "fail"),
        ):
            with self.subTest(frames=active):
                output = "\n".join([initial, fence("RESUME", trace(*active)), after])
                self.assertEqual(run(stacktrace.CONTEXT, output)[0][0], expected)

    def test_correct_trace_cannot_mask_simulation_failure(self):
        output = "\n".join([
            fence("INITIAL", trace("inner_task", "outer_task")),
            fence("RESUME", trace("capture_context", "inner_task", "outer_task")),
            fence("AFTER", trace()),
        ])
        self.assertEqual(run(stacktrace.CONTEXT, output, returncode=-9)[0][0], "fail")
        self.assertEqual(run(stacktrace.CONTEXT, output, stderr="[ERROR] failed")[0][0], "fail")
        self.assertEqual(run(stacktrace.CONTEXT, output, stderr="[WARNING] optional")[0][0], "pass")

    def test_generic_ghost_runner_checks_the_order_of_stack_frames(self):
        fixture = suite_results.ROOT / "tests" / (stacktrace.CONTEXT + ".sv")
        for callers, expected in (
            (("inner_task", "outer_task"), "pass"),
            (("outer_task", "inner_task"), "fail"),
        ):
            with self.subTest(callers=callers):
                output = "\n".join([
                    fence("INITIAL", trace("inner_task", "outer_task")),
                    fence("RESUME", trace("capture_context", *callers)),
                    fence("AFTER", trace()),
                ])
                result = subprocess.CompletedProcess([], 0, output, "")
                with (patch.object(run_ghost.subprocess, "run", return_value=result),
                      patch.object(run_ghost, "normalize", return_value=output)):
                    status, _ = run_ghost.run(fixture, "ghost", None,
                                              {"arguments": [], "environment": {}})
                self.assertEqual(status, expected)

    def test_kirimasim_runner_checks_frames_and_simulation_exit(self):
        fixture = suite_results.ROOT / "tests" / (stacktrace.CONTEXT + ".sv")
        module = fixture.stem
        path = "directory with (spaces)/fixture.sv"

        def rendered(*callers):
            scopes = [f"{module}.{caller}" for caller in callers]
            return "\n".join(f"{scope} ({path}:{line})"
                             for line, scope in enumerate([*scopes, module], 20))

        resumed = rendered("capture_context", "inner_task", "outer_task")
        for frames, code, stderr, expected in (
            (resumed, 0, "", "pass"),
            (rendered("capture_context", "outer_task", "inner_task"), 0, "", "fail"),
            (resumed.rsplit("\n", 1)[0], 0, "", "fail"),
            (resumed, 3, "", "fail"),
            (resumed, 0, "kirimasim: error: failed\n", "fail"),
        ):
            with self.subTest(frames=frames, code=code, stderr=stderr):
                output = "\n".join([
                    fence("INITIAL", rendered("inner_task", "outer_task")),
                    fence("RESUME", frames),
                    fence("AFTER", rendered()),
                ])
                simulator = subprocess.CompletedProcess([], code, output, stderr)
                normalized = subprocess.CompletedProcess([], 0, output, "")
                with patch.object(run_kirimasim.subprocess, "run",
                                  side_effect=[simulator, normalized]):
                    status, _ = run_kirimasim.run(fixture, "kirimasim")
                self.assertEqual(status, expected)
