"""Check the wellen reader of the waveform tests on small files.

The FST fixture is the one of the libfst reader. When a libfst source tree is
also available, both readers read it and have to give the same facts. The
Check workflow has neither pywellen nor libfst, so these tests skip there.
"""

import tempfile
import unittest
from pathlib import Path

import fst_reader
import wave_reader

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tools" / "fixtures" / "fst" / "simple.fst"

# The text of the FST fixture: an 8-bit wire a and a 1-bit reg b of scope top.
SIMPLE = """timescale=1ns
scope top
var wire 8 top.a
var reg 1 top.b
t=0 top.a=00000101 top.b=0
t=10 top.a=10100101 top.b=1
"""

# The same dump as VCD text, with the shortened vector of 21.7.2.2.
SIMPLE_VCD = """$timescale 1ns $end
$scope module top $end
$var wire 8 ! a [7:0] $end
$var reg 1 " b $end
$upscope $end
$enddefinitions $end
#0
$dumpvars
b101 !
0"
$end
#10
b10100101 !
1"
"""

# libfst's codes (fstapi.h) of the types of the fixture.
FST_SCOPE_TYPES = {"0": "module"}
FST_VAR_TYPES = {"5": "reg", "16": "wire"}


def libfst_as_wave_text(text: str) -> str:
    """Rewrite the output of tools/fst_read.c for a file of one scope in the
    form of tools/wave_reader.py: names with their scope, types by name, and
    one line for each time that lists the values that changed."""
    fields, scopes, variables, values = {}, [], [], {}
    for line in text.splitlines():
        if line.startswith("scope "):
            _, code, name = line.split(" ", 2)
            scopes.append((FST_SCOPE_TYPES[code], name))
        elif line.startswith("var "):
            _, code, _direction, length, name = line.split(" ", 4)
            variables.append((FST_VAR_TYPES[code], length, name))
        elif line.startswith("t="):
            time, assignment = line[2:].split(" ", 1)
            name, value = assignment.split("=", 1)
            values.setdefault(int(time), {})[name] = value
        else:
            key, value = line.split("=", 1)
            fields[key] = value
    if len(scopes) != 1:
        raise ValueError("only a file of one scope can be rewritten")
    scope = scopes[0][1]
    exponent = int(fields["timescale"])
    units = {-15: "fs", -12: "ps", -9: "ns", -6: "us", -3: "ms", 0: "s"}
    base = max(e for e in units if e <= exponent)
    lines = [f"timescale={10 ** (exponent - base)}{units[base]}", f"scope {scope}"]
    lines += [f"var {kind} {length} {scope}.{name}"
              for kind, length, name in sorted(variables, key=lambda v: v[2])]
    shown = {}
    for time in sorted(values):
        changes = [f"{scope}.{name}={value}" for name, value in sorted(values[time].items())
                   if shown.get(name) != value]
        shown.update(values[time])
        if changes:
            lines.append(f"t={time} " + " ".join(changes))
    return "".join(line + "\n" for line in lines)


class WaveReaderTests(unittest.TestCase):
    def setUp(self):
        if wave_reader.pywellen is None:
            self.skipTest("pywellen is not installed")
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)

    def vcd(self, text: str) -> Path:
        path = self.dir / "wave.vcd"
        path.write_text(text, encoding="ascii")
        return path

    def test_reads_the_fst_fixture(self):
        self.assertEqual(wave_reader.read(FIXTURE), SIMPLE)
        self.assertEqual(wave_reader.load(FIXTURE).file_format, "FST")

    def test_vcd_and_fst_of_one_dump_give_one_text(self):
        wave = wave_reader.load(self.vcd(SIMPLE_VCD))
        self.assertEqual(wave.file_format, "VCD")
        self.assertEqual(wave_reader.text(wave), SIMPLE)

    def test_the_libfst_reader_gives_the_same_facts(self):
        source = fst_reader.find_source()
        if source is None:
            self.skipTest("libfst source not found; set LIBFST_SRC")
        libfst = fst_reader.read(FIXTURE, [0, 10], libfst_src=source)
        self.assertEqual(libfst_as_wave_text(libfst), wave_reader.read(FIXTURE))

    def test_values_keep_four_states_reals_and_full_width(self):
        path = self.vcd("""$timescale 10 ps $end
$scope module top $end
$var reg 4 ! v [3:0] $end
$var reg 4 " w [3:0] $end
$var real 64 # r $end
$var integer 32 $ i $end
$upscope $end
$enddefinitions $end
#0
$dumpvars
bx !
bz1 "
r-0.25 #
b11111111111111111111111111111101 $
$end
#5
b1 !
b0 "
r0.1 #
""")
        self.assertEqual(wave_reader.read(path), """timescale=10ps
scope top
var integer 32 top.i
var real - top.r
var reg 4 top.v
var reg 4 top.w
t=0 top.i=11111111111111111111111111111101 top.r=-0.25 top.v=xxxx top.w=zzz1
t=5 top.r=0.1 top.v=0001 top.w=0000
""")

    def test_escaped_names_parameters_and_repeated_values(self):
        path = self.vcd("""$timescale 1ns $end
$scope module top $end
$var reg 1 ! \\a.b $end
$var parameter 32 " P $end
$scope module \\u.x $end
$var reg 1 # q $end
$upscope $end
$scope begin empty $end
$upscope $end
$upscope $end
$enddefinitions $end
#0
$dumpvars
1!
b101 "
0#
$end
#10
$dumpall
1!
b101 "
0#
$end
#20
1#
""")
        self.assertEqual(wave_reader.read(path), """timescale=1ns
scope top
scope top.u.x
var reg 1 top.a.b
var reg 1 top.u.x.q
t=0 top.a.b=1 top.u.x.q=0
t=20 top.u.x.q=1
""")

    def test_extend_follows_the_shortened_vectors(self):
        self.assertEqual(wave_reader._extend("1", 4), "0001")
        self.assertEqual(wave_reader._extend("01", 4), "0001")
        self.assertEqual(wave_reader._extend("x1", 4), "xxx1")
        self.assertEqual(wave_reader._extend("z", 3), "zzz")
        self.assertEqual(wave_reader._extend("1010", 4), "1010")

    def test_a_missing_or_unreadable_file_is_an_error(self):
        with self.assertRaisesRegex(RuntimeError, "no such file"):
            wave_reader.load(self.dir / "none.vcd")
        with self.assertRaisesRegex(RuntimeError, "wellen cannot read"):
            wave_reader.load(self.vcd("not a waveform"))


class LibfstRewriteTests(unittest.TestCase):
    """The rewrite of the cross-check, without pywellen or libfst."""

    def test_rewrites_the_libfst_text_of_the_fixture(self):
        text = (ROOT / "tools" / "fixtures" / "fst" / "simple.expected").read_text(encoding="utf-8")
        self.assertEqual(libfst_as_wave_text(text), SIMPLE)


if __name__ == "__main__":
    unittest.main()
