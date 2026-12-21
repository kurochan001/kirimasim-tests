"""Check reference values and failure handling without invoking a simulator."""

import unittest

from check_composition_widths import assertions, differences, probes, summarize, updates


class CompositionWidths(unittest.TestCase):
    def test_coverage(self):
        cases = list(probes())
        self.assertEqual(len({p.name for p in cases}), 88)
        self.assertEqual(len(cases), 88)
        self.assertEqual(sum(len(p.expected) for p in cases if p.name.startswith('update_')), 64)
        self.assertEqual(sum(len(p.expected) for p in cases if not p.name.startswith('update_')), 1512)
        for probe in cases:
            self.assertEqual(probe.source.count('$display('), len(probe.expected))

    def test_sizing(self):
        src = assertions('sequence', 'logic', 1, 'named').source
        self.assertIn("check_sum_wide(.x(a + b))", src)
        self.assertIn("check_sum_narrow(.x(a + b))", src)
        self.assertIn("check_sum_self(.x(a + b))", src)
        self.assertIn("check_sum_castwide(.x(wide_t'(a + b)))", src)
        self.assertIn("check_sum_wide(wide_t x);\n    {1'b0, x} == 3'h2;", src)
        self.assertIn("check_sum_narrow(word_t x);\n    x == 2'h0;", src)
        self.assertIn("check_sum_context(untyped x);\n    x == 2'h0;", src)
        self.assertIn("check_sum_self(untyped x);\n    {1'b0, x} == 3'h0;", src)
        self.assertIn("check_borrow_wide(wide_t x);\n    {1'b0, x} == 3'h3;", src)
        self.assertIn("check_shift_narrow(word_t x);\n    x == 2'h0;", src)
        src = assertions('property', 'bit', 128, 'default').source
        self.assertIn('typedef bit [128:0] wide_t;', src)
        self.assertIn("wide_t x = a + b);\n    {1'b0, x} == 130'h1" + '0' * 32 + ';', src)
        self.assertIn('check_sum_wide()', src)
        src = assertions('property', 'bit', 7, 'forward').source
        self.assertIn('send_sum_wide(wide_t arg);\n    check_sum_wide(arg);', src)
        self.assertIn('send_sum_self(untyped arg);\n    check_sum_self(arg);', src)

    def test_target_and_output(self):
        case = updates('bit', True)
        self.assertIn('x[1]++;', case.source)
        self.assertIn('--x[1];', case.source)
        self.assertIn("return int'(x[1]);", case.source)
        self.assertEqual(case.expected['run_pre_inc_1'], 0)
        self.assertEqual(case.expected['const_post_dec_0'], 1)
        text = ''.join(f'{key} {value}\n' for key, value in case.expected.items())
        self.assertEqual(differences(case, text), {})
        changed = text.replace('const_post_dec_0 1', 'const_post_dec_0 3')
        self.assertEqual(differences(case, changed), {'const_post_dec_0': '3'})
        for bad in (text + 'extra 1\n', text.split('\n', 1)[1], text.replace('run_', 'const_')):
            with self.assertRaises(ValueError):
                differences(case, bad)

    def test_incomplete_is_separate(self):
        rows = [{'observations': 18, 'results': {'vm': {'error': 'exit 2'}}},
                {'observations': 16, 'results': {'vm': {'mismatches': {'key': '0'}}}}]
        self.assertEqual(summarize(rows, ['vm'])['vm'],
                         {'pass_count': 15, 'mismatch_count': 1, 'unobserved_count': 18})
