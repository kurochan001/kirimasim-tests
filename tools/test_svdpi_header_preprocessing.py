"""Inspect svdpi.h replacement lists separately from numeric boundary tests."""

import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


MASK = "(~(-1 << (N)))"
SIGNED = "((N)==32?(VALUE):(((VALUE)&(1<<(N)))?((VALUE)|~SV_MASK(N)):((VALUE)&SV_MASK(N))))"
C_TOKEN = re.compile(r"[A-Za-z_]\w*|(?:0[xX][\da-fA-F]+|\d+)[uUlL]*|<<|>>|==|!=|&&|\|\||[^\s]")


def macro_tokens(preprocessed: str, name: str, canonical: tuple[str, ...]) -> list[str]:
    """Read the function-like definition, leaving other macros unexpanded."""
    definition = re.search(
        rf"^#\s*define\s+{re.escape(name)}\(([^)]*)\)[ \t]*(.*)$", preprocessed, re.MULTILINE
    )
    if definition is None:
        raise ValueError(f"{name} has no function-like definition")
    parameters = [part.strip() for part in definition[1].split(",")]
    if (len(parameters) != len(canonical) or len(set(parameters)) != len(parameters)
            or not all(re.fullmatch(r"[A-Za-z_]\w*", p) for p in parameters)):
        raise ValueError(f"{name} needs {len(canonical)} distinct parameters")
    names = dict(zip(parameters, canonical))
    # An unbound identifier named like a standard parameter is still a literal.
    return [names.get(t, f"literal:{t}" if t in canonical else t)
            for t in C_TOKEN.findall(definition[2])]


def signed_macro_tokens(preprocessed: str) -> list[str]:
    return macro_tokens(preprocessed, "SV_GET_SIGNED_BITS", ("VALUE", "N"))


def numeric_words(value: int, n: int) -> tuple[int, int]:
    """H.10.1.2 tests bit N and treats 32 separately."""
    if n == 32:
        return value, value
    low = value % (1 << n)
    signed = low - (1 << n) if (value >> n) & 1 else low
    return low, signed % (1 << 32)


class ReplacementListTest(unittest.TestCase):
    def test_mask_spelling_and_parameter(self):
        prefix = "#define SV_MASK(width) "
        want = C_TOKEN.findall(MASK)
        for formula, same in [("(~(-1<<(width)))", True), ("(~(-1< <(width)))", False),
                              ("(~(-1<<(N)))", False),
                              ("(~(0xffffffffU<<(width)))", False)]:
            tokens = macro_tokens(prefix + formula, "SV_MASK", ("N",))
            self.assertEqual(tokens == want, same)
        for definition in ("#define SV_MASK 1", "#define SV_MASK(v,n) 0", "#define SV_MASK() 0"):
            with self.assertRaises(ValueError):
                macro_tokens(definition, "SV_MASK", ("N",))

    def test_bit_n_and_full_word(self):
        self.assertEqual(numeric_words(1, 0), (0, 0xffffffff))
        self.assertEqual(numeric_words(1, 1), (1, 1))
        self.assertEqual(numeric_words(2, 1), (0, 0xfffffffe))
        self.assertEqual(numeric_words(0x80000001, 31), (1, 0x80000001))
        self.assertEqual(numeric_words(0x80000001, 32), (0x80000001, 0x80000001))

    def test_tokens_keep_the_shift_operator_distinct(self):
        prefix = "#define SV_GET_SIGNED_BITS(v,n) "
        definition = re.sub(r"\bVALUE\b", "v", SIGNED)
        definition = re.sub(r"\bN\b", "n", definition)
        exact = C_TOKEN.findall(SIGNED)
        self.assertEqual(signed_macro_tokens(prefix + definition), exact)
        self.assertNotEqual(signed_macro_tokens(prefix + definition.replace("<<", "< <")), exact)
        self.assertNotEqual(signed_macro_tokens(prefix + "other_macro(v,n)"), exact)


@unittest.skipUnless(os.environ.get("SVDPI_INCLUDE"), "set SVDPI_INCLUDE to inspect a simulator header")
class SvdpiHeaderPreprocessing(unittest.TestCase):
    def preprocess(self, before: str = "", *, definitions_only: bool = False) -> str:
        include = Path(os.environ["SVDPI_INCLUDE"]).resolve()
        result = subprocess.run(
            [os.environ.get("CC", "cc"), "-x", "c", "-E", "-dM" if definitions_only else "-dD",
             "-I", str(include), "-"],
            input=before + '\n#include "svdpi.h"\n',
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_signed_macro_has_the_printed_replacement_list(self):
        self.assertEqual(signed_macro_tokens(self.preprocess(definitions_only=True)),
                         C_TOKEN.findall(SIGNED))

    def test_mask_has_the_printed_replacement_list(self):
        actual = macro_tokens(self.preprocess(definitions_only=True), "SV_MASK", ("N",))
        self.assertEqual(actual, C_TOKEN.findall(MASK))

    def test_numeric_boundaries(self):
        # A separate C++20 translation unit allows the signed shift at N=31.
        # Never request a raw SV_MASK at N=32.
        source = r"""
#include <cstdint>
#include <cstdio>
#include "svdpi.h"
int main() {
    unsigned n;
    std::uint32_t v;
    static_assert(sizeof(unsigned) == sizeof(v));
    unsigned word;
    while (std::scanf("%u %u", &n, &word) == 2) {
        v = word;
        if (n < 32) std::printf("%u ", unsigned(SV_MASK(n)));
        std::printf("%u %u\n", unsigned(SV_GET_UNSIGNED_BITS(v, n)),
                    unsigned(SV_GET_SIGNED_BITS(v, n)));
    }
}
"""
        values = [0, 0xffffffff, 0xaaaaaaaa, 0x55555555]
        for bit in range(32):
            values.extend((1 << bit, 0xffffffff ^ (1 << bit)))
        cases = [(n, v) for n in range(33) for v in values]
        with tempfile.TemporaryDirectory() as directory:
            exe = Path(directory) / "probe"
            include = Path(os.environ["SVDPI_INCLUDE"]).resolve()
            subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-I", str(include),
                            "-x", "c++", "-", "-o", str(exe)], input=source, text=True,
                           timeout=60, check=True)
            run = subprocess.run([str(exe)], input="".join(f"{n} {v}\n" for n, v in cases),
                                 capture_output=True, text=True, timeout=30, check=True)
        lines = run.stdout.splitlines()
        self.assertEqual(len(lines), len(cases))
        for (n, v), line in zip(cases, lines):
            mask = [(1 << n) - 1] if n < 32 else []
            self.assertEqual(list(map(int, line.split())), [*mask, *numeric_words(v, n)],
                             f"N={n}, value={v:#010x}")

    def test_import_and_export_macros_use_the_default_extern(self):
        definitions = self.preprocess()
        self.assertRegex(definitions, r"(?m)^#define DPI_EXTERN[ \t]*$")
        self.assertRegex(definitions, r"(?m)^#define XXTERN DPI_EXTERN DPI_DLLISPEC[ \t]*$")
        self.assertRegex(definitions, r"(?m)^#define EETERN DPI_EXTERN DPI_DLLESPEC[ \t]*$")

    def test_caller_extern_reaches_the_import_declarations(self):
        definitions = self.preprocess("#define DPI_EXTERN caller_external")
        self.assertEqual(re.findall(r"(?m)^#define DPI_EXTERN[^\n]*$", definitions),
                         ["#define DPI_EXTERN caller_external"])
        self.assertRegex(definitions, r"(?m)^caller_external\s+const char\s*\*\s*svDpiVersion\(")

    def test_prior_prototype_guard_keeps_caller_import_and_export_macros(self):
        definitions = self.preprocess(
            "#define DPI_PROTOTYPES\n#define XXTERN caller_import\n#define EETERN caller_export"
        )
        self.assertEqual(re.findall(r"(?m)^#define XXTERN[^\n]*$", definitions),
                         ["#define XXTERN caller_import"])
        self.assertEqual(re.findall(r"(?m)^#define EETERN[^\n]*$", definitions),
                         ["#define EETERN caller_export"])
        self.assertRegex(definitions, r"(?m)^caller_import\s+const char\s*\*\s*svDpiVersion\(")
