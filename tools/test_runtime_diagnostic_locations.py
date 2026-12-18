"""Alternative diagnostic locations must still identify each failing operation."""

from pathlib import Path
import unittest

import suite_results


TESTS = Path(__file__).resolve().parents[1] / "tests"


class DiagnosticLocations(unittest.TestCase):
    def check_messages(self, test, lines, *, valid):
        reason = suite_results.judge_run(test, 0, "\n".join(lines))
        self.assertEqual(not reason, valid, (test.name, lines, reason))

    def test_memory_address_and_task_identify_the_error(self):
        for pattern, task, address, data in (
            ("ch21/test_readmem_range_error_keeps_prior_words_with_nonzero_memory_bounds.sv",
             "readmemh", "f", "bad_window"),
            ("gen/ch21/test_gen_memory_window_binary_down_up_comments_above.sv",
             "readmemb", "a", "window"),
            ("gen/ch21/test_gen_memory_window_hex_up_down_inline_below.sv",
             "readmemh", "d", "window"),
        ):
            with self.subTest(fixture=pattern):
                test = TESTS / pattern
                message = f"error: ${task}: address @{address} outside the range"
                self.check_messages(test, [message], valid=True)
                self.check_messages(test, [f"ERROR: {data}.mem address out of range"], valid=True)
                for wrong in (message.replace("error", "warning"),
                              message.replace("outside", "in"),
                              message.replace(task, "writememh"),
                              message.replace(f"@{address}", f"@{address}1"),
                              message.replace(" address", "\naddress")):
                    self.check_messages(test, [wrong], valid=False)

    def test_both_memory_directions_need_diagnostics(self):
        test = TESTS / "ch21/test_readmem_stops_at_address_outside_selected_slice_without_resuming.sv"
        for up, down in (("ascending_slice.mem", "descending_slice.mem"),
                         ("$readmemh: address @6", "$readmemb: address @1")):
            a, b = (f"error: {label} address out of range" for label in (up, down))
            self.check_messages(test, [b, a], valid=True)
            self.check_messages(test, [a, a], valid=False)
            self.check_messages(test, [b, b], valid=False)
            self.check_messages(test, [a, b.replace("error", "warning")], valid=False)

    def test_four_uwire_connections_need_separate_warnings(self):
        test = TESTS / "ch23/test_uwire_nonmerge_warns_when_port_width_conversion_is_required.sv"
        names = ["ingress_adapted", "egress_adapted", "ingress_external", "egress_external"]
        source = test.read_text().splitlines()
        locations = [f"{test.name}:{i}:12:" for i, line in enumerate(source, 1)
                     if any(f" {name}(" in line for name in names)]
        self.assertEqual(len(locations), 4)
        for labels in (names, locations):
            warnings = [f"{label} warning: uwire nets are not merged" for label in labels]
            self.check_messages(test, list(reversed(warnings)), valid=True)
            for i in range(4):
                with self.subTest(label=labels[i]):
                    other = warnings[:i] + warnings[i + 1:]
                    self.check_messages(test, other + other[:1], valid=False)
                    self.check_messages(test, other + [f"{labels[i]} warning: port width"], valid=False)

    def test_missing_dollar_can_be_rejected_at_registration_or_call(self):
        test = TESTS / "ch36/test_36_extra_systf_name_dollar.sv"
        line, = [i for i, s in enumerate(test.read_text().splitlines(), 1)
                 if s.strip().startswith("vt_nodollar;")]
        for text, ok in (
            ("error: VPI: invalid VPI system routine registration", True),
            (f"{test.name}:{line}: error: unknown task", True),
            (f"{test.name}:{line + 1}: error: unknown task", False),
            ("error: VPI: missing vlog_startup_routines", False),
            ("warning: invalid VPI system routine registration", False),
        ):
            with self.subTest(text=text):
                self.assertEqual(suite_results.judge_illegal(test, False, text)[0], ok)
