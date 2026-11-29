# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Associative array replacement, copy-back timing, and ref visibility."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'associative_copy_modes'
VERSION = 1
CHAPTER = 7
WIDTHS = (7, 32, 65, 129)
KEYS = {
    'string': ('typedef string key_t;', ('"alpha"', '"alpha0"', '"stale"', '"new"')),
    'int': ('typedef int key_t;', ('-19', '4', '-8', '16384')),
    'enum': ('typedef enum logic [4:0] {RED=2, GREEN=9, BLUE=17, WHITE=30} key_t;',
             ('RED', 'GREEN', 'BLUE', 'WHITE')),
    'wide': ('typedef logic signed [68:0] key_t;',
             ("-69'sd36893488147419103232", "69'sd36893488147419103232",
              "69'sd4", "69'sd36893488147419103236")),
}


def snapshot(label, entries):
    row = f'{label} size={len(entries)} keys=' + ''.join(str(int(k in entries)) for k in range(4))
    return [row, *(f'key{k}={entries[k]}' for k in sorted(entries))]


def observe(label, variable):
    lines = [
        f'    $display("%s size=%0d keys=%0d%0d%0d%0d", {label}, {variable}.num(),',
        f'             {variable}.exists(K0), {variable}.exists(K1),',
        f'             {variable}.exists(K2), {variable}.exists(K3));',
    ]
    lines.extend(f'    if ({variable}.exists(K{k})) $display("key{k}=%b", {variable}[K{k}]);'
                 for k in range(4))
    return lines


def make_case(width, keys, direction, scenario, state):
    name = f'test_gen_assoc_copy_w{width}_{keys}_{direction}_{scenario}_{state}'
    key_type, indices = KEYS[keys]
    values = [pattern(width, i + 4) for i in range(5)]
    if state == 'xz':
        values = ['x' + word[1:-1] + 'z' if i % 2 else
                  'z' + word[1:-1] + 'x' for i, word in enumerate(values)]
    original = {0: values[0], 1: values[1]} if scenario == 'replace' else {}
    original_after = {1: values[4]} if original else {}
    local_updated = {k: v for k, v in original.items() if k != 0}
    local_updated[3] = values[3]
    body = [
        '`timescale 1ns/1ns',
        f'module {name};',
        f'  {key_type}',
        *(f'  localparam key_t K{k} = {value};' for k, value in enumerate(indices)),
        f'  typedef logic [{width - 1}:0] value_t;',
        '  value_t source[key_t], target[key_t];',
        '  task automatic show_target(input string phase);',
        *observe('phase', 'target'),
        '  endtask',
        f'  task automatic edit({direction} value_t local_map[key_t]);',
        *observe('"local_before"', 'local_map'),
        '    #1;',
        '    local_map.delete(K0);',
        f"    local_map[K3] = {width}'b{values[3]};",
        *observe('"local_after"', 'local_map'),
        '    #2;',
        '  endtask',
        '  initial begin',
    ]
    for key, value in original.items():
        body.append(f"    source[K{key}] = {width}'b{value};")
    body += [
        f"    target[K2] = {width}'b{values[2]};",
        '    target = source;',
        '    source.delete(K0);',
    ]
    if original:
        body.append(f"    source[K1] = {width}'b{values[4]};")
    body += [
        '    show_target("copied");',
        '    #1;',
        '    fork',
        '      edit(target);',
        '      begin',
        '        #2 show_target("during");',
        '      end',
        '    join',
        '    show_target("after");',
        *observe('"source"', 'source'),
        '    $finish(0);',
        '  end',
        'endmodule',
    ]
    expected = snapshot('copied', original)
    expected += snapshot('local_before', original)
    expected += snapshot('local_after', local_updated)
    expected += snapshot('during', local_updated if direction == 'ref' else original)
    expected += snapshot('after', original if direction == 'input' else local_updated)
    expected += snapshot('source', original_after)
    return Case(
        name, 'Associative array assignment and task arguments preserve copy boundaries',
        '7.9.9 7.9.10 13.5.1 13.5.2',
        'Assignment replaces old keys, including when the source is empty. A timed '
        'task deletes one key and adds another. Its copy-in, copy-back or reference '
        'semantics are checked while it is suspended and upon return. Explicit '
        'membership checks avoid dependence on traversal order or missing-value defaults.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, KEYS, ('input', 'inout', 'ref'), ('replace', 'empty'), ('known', 'xz'),
    )]
