"""Recheck the reduced unsigned / and % examples with arbitrary precision."""

from pathlib import Path
import re
import unittest


class WideDivision(unittest.TestCase):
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
