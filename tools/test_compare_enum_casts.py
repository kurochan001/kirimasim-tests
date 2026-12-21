"""The #163 comparison must not conceal other changes in the six output lines."""
import unittest

from compare_enum_casts import case_control, classify, matrix


class EnumRuntimeTests(unittest.TestCase):
    def test_matrix_and_control(self):
        paths = matrix()
        self.assertEqual(len(paths), 144)
        self.assertEqual(sum('_xz_' in p.name for p in paths), 72)
        for path in paths:
            control = case_control(path.read_text())
            self.assertEqual(control.count('    case ('), 6)
            self.assertEqual(control.count('case (observed(source))'),
                             6 if '_function' in path.name else 0)
            self.assertEqual(control.count('default: result = 0;'), 6)
            self.assertNotIn('$cast(', control)
            self.assertNotIn('casez', control)
            self.assertNotIn('casex', control)

    def test_changed_grammar(self):
        with self.assertRaises(ValueError):
            case_control('    result = $cast(value, source);')

    def test_complete_signature(self):
        source = next(p for p in matrix() if '_xz_function' in p.name)
        want = source.with_suffix('.expected').read_text().splitlines()
        self.assertEqual(classify(want, want, True), 'match')
        rejected = list(want)
        for i in (3, 4):
            rejected[i] = rejected[i].replace(want[3].split()[2], want[1].split()[2])
        rejected[3] = rejected[3].replace('ok=1', 'ok=0')
        self.assertEqual(classify(want, rejected, True), 'rejected_declared_xz')
        self.assertEqual(classify(want, rejected, False), 'other_difference')
        for i in range(len(want)):
            changed = rejected.copy()
            changed[i] = changed[i].replace('guard=', 'guard=1')
            self.assertEqual(classify(want, changed, True), 'other_difference')
        self.assertEqual(classify(want, rejected[:-1], True), 'other_difference')
