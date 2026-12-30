"""Check the conditional DPI protocol with synthetic events from the fixture."""

import itertools
import unittest

import run_ghost_dpi_disabled_values as checker
import suite_results


class DisabledTransferTests(unittest.TestCase):
    def setUp(self):
        self.control = suite_results.expected_output(checker.CASES[checker.CASE]).splitlines()

    def events(self, status=1, disabled=1, inner=1, acknowledgements=1, tracked=True):
        return [
            *self.control[:2],
            "C task cancel=1 export=1 disabled=1 out=201 io=182",
            *self.control[2:],
            *(["function caller supplied"] if tracked else []),
            f"C function cancel=1 disabled={inner} out=202 io=193 value=203",
            *(["function acknowledged"] * acknowledgements),
            f"outer task cancel=1 export={status} disabled={disabled}",
            "peer task=31/32", "peer function=41/42/43",
        ]

    def accepted(self, events, mode="tracked"):
        return checker.record(0, events, self.control, mode)["pass"]

    def test_outer_status_and_disabled_state_are_separate_from_the_inner_ack(self):
        for status, disabled in itertools.product((0, 1), repeat=2):
            with self.subTest(status=status, disabled=disabled):
                self.assertEqual(self.accepted(self.events(status, disabled)), (status, disabled) == (1, 1))

    def test_native_and_instrumented_calls_do_not_substitute_for_each_other(self):
        for count in (0, 2):
            self.assertFalse(self.accepted(self.events(acknowledgements=count)))
        native = self.events(inner=0, acknowledgements=0, tracked=False)
        self.assertTrue(self.accepted(native, "native"))
        self.assertFalse(self.accepted(native))
        self.assertFalse(self.accepted(self.events(), "native"))
        self.assertFalse(self.accepted(self.events(inner=0, tracked=False), "native"))

    def test_peer_values_are_observations_but_the_controls_are_fixed(self):
        events = self.events()
        for values in (["peer task=201/182", "peer function=202/193/203"],
                       ["peer task=X/z", "peer function=0/-7/Z"]):
            self.assertTrue(self.accepted(events[:-2] + values))
        self.assertFalse(self.accepted(events[:-1]))
        self.assertFalse(self.accepted(events + ["function worker continued"]))
        self.assertTrue(self.accepted(self.control, "control"))
        self.assertFalse(self.accepted(self.control[:-1], "control"))
