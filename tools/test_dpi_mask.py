# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Check the DPI token/type oracle independently of simulator headers."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "tests/ch35/test_svdpi_h_sv_mask.c"


@unittest.skipUnless(shutil.which("cc"), "needs a C11 compiler")
class Mask(unittest.TestCase):
    def output(self, mask, extract="((N) == 32 ? (V) : ((V) & SV_MASK(N)))"):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "svdpi.h").write_text(
                f"#define SV_MASK(N) {mask}\n#define SV_GET_UNSIGNED_BITS(V,N) {extract}\n")
            (work / "main.c").write_text(
                "void dpi_check_sv_mask(void);\nint main(void) { dpi_check_sv_mask(); return 0; }\n")
            subprocess.run(["cc", "-std=c11", "-I.", str(SOURCE), "main.c", "-o", "check"],
                           cwd=tmp, check=True)
            return subprocess.check_output(["./check"], cwd=tmp, text=True)

    def test_spacing_preserves_tokens(self):
        for mask in ("(~(-1 << (N)))", "(~(-1<<(N)))", "( ~ ( - 1 << ( N ) ) )"):
            with self.subTest(mask=mask):
                self.assertEqual(self.output(mask), SOURCE.with_suffix(".expected").read_text())

    def test_same_numeric_mask_with_wrong_tokens_and_type(self):
        output = self.output("(~(0xffffffffU << (N)))")
        self.assertEqual([line[-1] for line in output.splitlines()], list("000"))

    def test_extractor_checked_independently(self):
        output = self.output("(~(-1 << (N)))", "((V) & SV_MASK(N))")
        self.assertEqual([line[-1] for line in output.splitlines()], list("110"))
