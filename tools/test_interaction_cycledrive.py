"""Cycle delays and synchronous drives inside procedural statements, started at and between clocking events."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'generators'))
import common
import interaction_cycledrive as g
import qualify_cycledrive as q


def lines(row): return q.independent(row).splitlines()


class CycleDelayDrive(unittest.TestCase):
    def test_primary_clause_and_rendered_line_lengths(self):
        for row in g.MODEL.rows():
            case = g.make_case(row)
            self.assertEqual(case.lrm.split()[0].split('.')[0], str(g.CHAPTER))
            common.render(case, g.NAME, g.VERSION, g.CHAPTER, 'spec')

    def test_legal_pair_anchor_selection_is_deterministic(self):
        selected = g.MODEL.select()
        self.assertEqual(len(g.MODEL.rows()), 240)
        self.assertEqual(len(selected), 31)
        self.assertEqual({t for row in selected for t in g.MODEL.targets(row)}, g.MODEL.universe())
        self.assertTrue(set(g.MODEL.anchors) <= set(selected))
        self.assertEqual(g.MODEL.select(), selected)

    def test_all_actual_sv_programs_match_independent_interpretation(self):
        for row in g.MODEL.rows():
            with self.subTest(row=row): self.assertEqual(q.independent(row), g.reference(row))

    def test_interpretation_uses_no_generator_helpers(self):
        row = ('expr', 'for', 'between', 'rhsk', 'skew2')
        source, expected = g.source(row), g.reference(row)
        names = ('source', 'reference', 'events', 'next_edge', 'settled', 'contested', 'body', 'context')
        patches = [patch.object(g, name, side_effect=AssertionError(name)) for name in names]
        patches += [patch.object(g, 'DELAYS', {}), patch.object(g, 'DRIVES', {}), patch.object(g, 'SKEWS', {}),
                    patch.object(g, 'PERIOD', None), patch.object(g, 'FIRST_EDGE', None)]
        for item in patches: item.start()
        try: self.assertEqual(q.interpret(source), expected)
        finally:
            for item in patches: item.stop()

    def test_comments_and_metadata_do_not_select_semantics(self):
        case = g.make_case(g.MODEL.anchors[0])
        source, _ = common.render(case, g.NAME, g.VERSION, g.CHAPTER, 'spec')
        self.assertEqual(q.interpret(source + '\n// ##1;\n'), case.expected)

    def test_zero_waits_only_between_events(self):
        self.assertEqual(lines(('zero', 'block', 'between', 'now', 'noskew'))[:3],
                         ['start at 3', 'step 1 at 5', 'step 2 at 5'])
        self.assertEqual(lines(('zero', 'fork', 'edge', 'now', 'noskew'))[:3],
                         ['start at 5', 'step 1 at 5', 'step 2 at 5'])
        self.assertEqual(lines(('one', 'block', 'edge', 'now', 'noskew'))[:4],
                         ['start at 5', 'o=1 at 5', 'step 1 at 15', 'o=2 at 15'])

    def test_one_from_between_events_ends_at_the_next_event(self):
        self.assertEqual(lines(('one', 'block', 'between', 'now', 'noskew')),
                         ['start at 3', 'step 1 at 5', 'o=2 at 5', 'step 2 at 15', 'final o=2'])

    def test_the_last_drive_maturing_together_is_driven(self):
        for kind in ('block', 'for', 'repeat', 'fork', 'task'):
            self.assertNotIn('o=1 at 5', lines(('zero', kind, 'between', 'now', 'noskew')), kind)
            self.assertIn('o=2 at 5', lines(('zero', kind, 'between', 'rhs0', 'noskew')), kind)

    def test_skew_delays_the_update_after_the_maturing_event(self):
        self.assertEqual(lines(('one', 'task', 'edge', 'rhs1', 'skew2')),
                         ['start at 5', 'step 1 at 15', 'o=1 at 17', 'step 2 at 25', 'o=2 at 27', 'final o=2'])

    def test_contested_rows_print_o_once_both_readings_have_matured(self):
        contested = [row for row in g.MODEL.rows() if row[2] == 'between' and row[3] in ('rhs1', 'rhsk')]
        self.assertEqual(len(contested), 60)
        for row in g.MODEL.rows():
            source = g.source(row)
            self.assertEqual('$strobe' in source, row in contested, row)
        row = ('one', 'block', 'between', 'rhs1', 'noskew')
        unfiltered = g.source(row).replace('always @(o) if ($time > 15) ', 'always @(o) ').replace(
            '  initial #15 $strobe("o=%0d at %0d", o, $time);\n', '')
        with self.assertRaises(AssertionError): q.interpret(unfiltered)

    def test_six_controls_and_six_executable_source_faults(self):
        controls, programs = q.variants()
        self.assertEqual(len(controls), 6)
        self.assertEqual(len(programs), 12)
        for name, (parent, source, kind) in programs.items():
            with self.subTest(name=name):
                if kind == 'control': self.assertEqual(q.interpret(source), controls[parent].expected)
                else: self.assertNotEqual(q.interpret(source), controls[parent].expected)

    def test_unknown_forms_are_rejected(self):
        source = g.source(('one', 'block', 'edge', 'rhs1', 'noskew'))
        for bad in (source.replace('cb.o <= ##1', 'cb.o <= #1'),
                    source.replace('default clocking cb @(posedge clk)', 'default clocking cb @(negedge clk)'),
                    source.replace('##1;', '@(cb);')):
            with self.assertRaises((AssertionError, IndexError, KeyError, ValueError)): q.interpret(bad)


if __name__ == '__main__': unittest.main()
