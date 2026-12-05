"""Assertion control tasks: selection by scope, level, name and type, Off, Kill, Lock and the action controls."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'generators'))
import common
import interaction_assertctl as g
import qualify_assertctl as q


def lines(row): return q.independent(row).splitlines()


class AssertionControl(unittest.TestCase):
    def test_primary_clause_and_rendered_line_lengths(self):
        for row in g.MODEL.rows():
            case = g.make_case(row)
            self.assertEqual(case.lrm.split()[0].split('.')[0], str(g.CHAPTER))
            common.render(case, g.NAME, g.VERSION, g.CHAPTER, 'spec')

    def test_legal_pair_anchor_selection_is_deterministic(self):
        selected = g.MODEL.select()
        self.assertEqual(len(g.MODEL.rows()), 1984)
        self.assertEqual(len(selected), 31)
        self.assertEqual(len(g.MODEL.universe()), 252)
        self.assertEqual({t for row in selected for t in g.MODEL.targets(row)}, g.MODEL.universe())
        self.assertTrue(set(g.MODEL.anchors) <= set(selected))
        self.assertEqual(g.MODEL.select(), selected)

    def test_all_actual_sv_programs_match_independent_interpretation(self):
        for row in g.MODEL.rows():
            with self.subTest(row=row): self.assertEqual(q.independent(row), g.reference(row))

    def test_interpretation_uses_no_generator_helpers(self):
        row = g.MODEL.anchors[0]
        source, expected = g.source(row), g.reference(row)
        names = ('source', 'reference', 'reports', 'covered', 'call', 'assertion')
        patches = [patch.object(g, name, side_effect=AssertionError(name)) for name in names]
        patches += [patch.object(g, 'CONTROLS', {}), patch.object(g, 'KINDS', {}),
                    patch.object(g, 'TYPE_BIT', {}), patch.object(g, 'OTHER_BIT', {}),
                    patch.object(g, 'TASK_TYPES', {})]
        for item in patches: item.start()
        try: self.assertEqual(q.interpret(source), expected)
        finally:
            for item in patches: item.stop()

    def test_comments_and_metadata_do_not_select_semantics(self):
        case = g.make_case(g.MODEL.anchors[0])
        source, _ = common.render(case, g.NAME, g.VERSION, g.CHAPTER, 'spec')
        self.assertEqual(q.interpret(source + '\n// $assertkill;\n'), case.expected)

    def test_off_keeps_and_kill_flushes_a_queued_deferred_report(self):
        for kind in ('observed', 'final'):
            self.assertEqual(lines(('off', 'task', kind, 'top', 'all', 'queued', 'fail')), ['1 fail', '5 fail'])
            self.assertEqual(lines(('kill', 'task', kind, 'top', 'all', 'queued', 'fail')), ['5 fail'])

    def test_a_simple_assertion_has_reported_before_a_queued_control(self):
        for control in ('off', 'kill', 'failoff'):
            self.assertEqual(lines((control, 'task', 'simple', 'top', 'all', 'queued', 'fail')), ['1 fail', '5 fail'])

    def test_level_one_leaves_the_child_instance_alone(self):
        for kind in g.KINDS:
            self.assertEqual(lines(('off', 'task', kind, 'child', 'scope1', 'before', 'pass')),
                             ['1 pass', '3 pass', '5 pass'], kind)
            self.assertEqual(lines(('off', 'task', kind, 'child', 'scope0', 'before', 'pass')), ['5 pass'], kind)

    def test_only_the_selected_assertion_type_is_controlled(self):
        for kind in g.KINDS:
            self.assertEqual(lines(('off', 'own_type', kind, 'top', 'name', 'before', 'fail')), ['5 fail'], kind)
            self.assertEqual(lines(('off', 'other_type', kind, 'top', 'name', 'before', 'fail')),
                             ['1 fail', '3 fail', '5 fail'], kind)

    def test_a_locked_assertion_ignores_off(self):
        for kind in g.KINDS:
            self.assertEqual(lines(('locked', 'task', kind, 'top', 'scope0', 'before', 'pass')),
                             ['1 pass', '3 pass', '5 pass'], kind)

    def test_action_controls_stop_only_their_action(self):
        self.assertEqual(lines(('failoff', 'task', 'concurrent', 'top', 'all', 'before', 'pass')),
                         ['1 pass', '3 pass', '5 pass'])
        self.assertEqual(lines(('failoff', 'task', 'concurrent', 'top', 'all', 'before', 'fail')), ['5 fail'])
        self.assertEqual(lines(('passoff', 'task', 'final', 'child', 'name', 'before', 'pass')), ['5 pass'])
        self.assertEqual(lines(('passoff', 'task', 'final', 'child', 'name', 'before', 'fail')),
                         ['1 fail', '3 fail', '5 fail'])

    def test_unsettled_rows_are_excluded(self):
        for row in g.MODEL.rows():
            control, _, kind, _, _, timing, _ = row
            self.assertFalse(timing == 'queued' and kind == 'concurrent', row)
            self.assertFalse(timing == 'queued' and control in ('failoff', 'passoff')
                             and kind in ('observed', 'final'), row)

    def test_eight_controls_and_eight_executable_source_faults(self):
        controls, programs = q.variants()
        self.assertEqual(len(controls), 8)
        self.assertEqual(len(programs), 16)
        for name, (parent, source, kind) in programs.items():
            with self.subTest(name=name):
                if kind == 'control': self.assertEqual(q.interpret(source), controls[parent].expected)
                else: self.assertNotEqual(q.interpret(source), controls[parent].expected)

    def test_unknown_forms_are_rejected(self):
        source = g.source(('off', 'task', 'observed', 'top', 'name', 'queued', 'fail'))
        for bad in (source.replace('$assertoff(', '$assertnonvacuouson('),
                    source.replace('assert #0 (ok)', 'assume #0 (ok)'),
                    source.replace('always @(posedge trig)', 'always @(negedge trig)')):
            with self.assertRaises((AssertionError, IndexError, KeyError, ValueError)): q.interpret(bad)


if __name__ == '__main__': unittest.main()
