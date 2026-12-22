"""Recheck the reduced unsigned / and % examples with arbitrary precision."""

from pathlib import Path
import re
import unittest


class WideDivision(unittest.TestCase):
    def test_continuous_division_by_selected_one(self):
        directory = Path(__file__).resolve().parents[1] / 'tests' / 'ch11'
        sv = directory / 'test_continuous_division_by_selected_one.sv'
        source = sv.read_text()
        values = {}
        for width in (64, 65, 70):
            match = re.findall(rf"^    a{width} = {width}'h([0-9a-f]+);$", source, re.M)
            self.assertEqual(len(match), 1)
            values[width] = int(match[0], 16)
            self.assertEqual(values[width].bit_length(), width)
        self.assertIn('one[0] = 1;', source)
        one = (values[70] >> 14) & 1
        three = (values[70] >> 14) & 3
        self.assertEqual((one, three), (1, 3))
        expected = []
        for width, value in values.items():
            digits = (width + 3) // 4
            q, r = divmod(value, one)
            line = f'w{width} {q:0{digits}x} {q:0{digits}x}'
            if width == 70:
                line += f' {r:018x}'
            expected.append(line)
        q, r = divmod(values[70], three)
        expected.append(f'by3 {q:018x} {r:018x}')
        self.assertEqual(sv.with_suffix('.expected').read_text(), '\n'.join(expected) + '\n')

    def test_reduced_operands(self):
        directory = Path(__file__).resolve().parents[1] / 'tests' / 'ch11'
        for seed, width, divisor_width in ((20261221040, 192, 65), (20261221054, 128, 128)):
            with self.subTest(seed=seed):
                sv = directory / f'test_unsigned_divmod_seed_{seed}.sv'
                source = sv.read_text()
                numbers = []
                for name, bits in (('numer', width), ('denom', divisor_width)):
                    self.assertIn(f'bit [{bits - 1}:0] {name};', source)
                    literals = re.findall(rf"^    {name} = {bits}'h([0-9a-f]+);$", source, re.M)
                    self.assertEqual(len(literals), 1)
                    value = int(literals[0], 16)
                    self.assertTrue(0 < value < 1 << bits)
                    numbers.append(value)
                dividend, divisor = numbers
                self.assertGreater(divisor, 1 << 64)
                q, r = divmod(dividend, divisor)
                self.assertEqual(q * divisor + r, dividend)
                self.assertTrue(0 <= r < divisor)
                digits = width // 4
                self.assertEqual(sv.with_suffix('.expected').read_text(),
                                 f'q={q:0{digits}x}\nr={r:0{digits}x}\n')
