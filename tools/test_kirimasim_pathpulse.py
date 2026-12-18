"""A strict SDF rejection counts only after successful legal annotation."""

import subprocess
import unittest
from unittest import mock

import run_kirimasim_pathpulse as pulse


class PathpulseTests(unittest.TestCase):
    error = "nested_pathpulse.sdf:3:22: error: expected a delay definition"

    def test_control_is_mandatory(self):
        with mock.patch.object(pulse.run_kirimasim, "run", return_value=("fail", "waveform")), \
                mock.patch.object(subprocess, "run") as probe:
            self.assertIn("waveform", pulse.check("kirimasim"))
            probe.assert_not_called()

    def test_rejection_is_specific_to_the_nested_input(self):
        with mock.patch.object(pulse.run_kirimasim, "run", return_value=("pass", "")), \
                mock.patch.object(subprocess, "run") as probe:
            for code, out, err, ok in (
                (2, "", self.error, True),
                (0, "", self.error, False),
                (2, "annotation returned\n", self.error, False),
                (2, "", "error: cannot open SDF", False),
                (2, "", self.error.replace(":3:", ":2:"), False),
                (-11, "", self.error, False),
            ):
                with self.subTest(code=code, out=out, err=err):
                    probe.return_value = subprocess.CompletedProcess([], code, out, err)
                    self.assertEqual(pulse.check("kirimasim") == "", ok)
                    self.assertIn("+nested_pathpulse", probe.call_args.args[0])
