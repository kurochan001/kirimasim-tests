# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Class static properties share a specialization and preserve declaration identity."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = 'class_static_storage'
VERSION = 1
CHAPTER = 8
WIDTHS = (8, 32, 65, 129)
SCHEMES = {
    'plain': ('', '', '', '0', 0, 0),
    'value': ('#(int N = 3)', '#(3)', '#(7)', 'N', 3, 7),
    'type': ('#(type T = bit [7:0])', '#(bit [7:0])', '#(bit [8:0])', '$bits(T)', 8, 9),
    'type_value': ('#(type T = bit [7:0], int N = 3)', '#(bit [7:0], 3)',
                   '#(bit [8:0], 7)', '$bits(T) + N', 11, 16),
}


def declaration(width, name, parameters, factor, seed):
    signature = f'class {name}' + (f' {parameters}' if parameters else '')
    return [
        f'  {signature};',
        f'    static logic signed [{width - 1}:0] data = {width}\'({factor} + {seed});',
        '    static function void add(input logic signed '
        f'[{width - 1}:0] step);',
        '      data += step;',
        '    endfunction',
        f'    function void add_for_object(input logic signed [{width - 1}:0] step);',
        '      data += step;',
        '    endfunction',
        '  endclass',
    ]


def make_case(width, scheme, lexical, access, arithmetic):
    name = f'test_gen_static_storage_w{width}_{scheme}_{lexical}_{access}_{arithmetic}'
    parameters, equivalent, distinct, factor, initial, alternate = SCHEMES[scheme]
    peer_declaration = declaration(width, 'cell_state', parameters, factor, 21)
    types = [
        '  typedef base_types::cell_state default_t;',
        f'  typedef base_types::cell_state{equivalent} alias_t;',
        ('  typedef base_types::other_state other_t;' if scheme == 'plain' else
         f'  typedef base_types::cell_state{distinct} other_t;'),
        f'  typedef {"peer_types::" if lexical == "packages" else ""}cell_state peer_t;',
    ]
    mask = (1 << width) - 1
    seed = (mask - 2) if arithmetic == 'carry' else (1 << (width - 1))
    steps = (7, 3, 5) if arithmetic == 'carry' else (-3, -9, -11)
    values = {'base': initial + 11, 'other': alternate + 11, 'peer': initial + 21}
    if scheme == 'plain':
        values['other'] = 37
    expected = []

    def snapshot(label):
        data = (values['base'], values['base'], values['other'], values['peer'])
        expected.append(f'{label} values=' + '/'.join(f'{v & mask:0{width}b}' for v in data))

    body = [
        'package base_types;',
        *declaration(width, 'cell_state', parameters, factor, 11),
    ]
    if scheme == 'plain':
        body += declaration(width, 'other_state', '', '0', 37)
    body += ['endpackage', '']
    if lexical == 'packages':
        body += ['package peer_types;', *peer_declaration, 'endpackage', '']
    body += [f'module {name};']
    if lexical == 'local':
        body += peer_declaration
    body += [
        *types,
        '  peer_t peer_object;',
        '  task automatic show(input string phase);',
        '    $display("%s values=%b/%b/%b/%b", phase,',
        '             default_t::data, alias_t::data, other_t::data, peer_t::data);',
        '  endtask',
        '  initial begin',
        '    show("initial");',
        f"    default_t::data = {width}'b{seed:0{width}b};",
        '    show("seeded");',
    ]
    snapshot('initial')
    values['base'] = seed
    snapshot('seeded')
    if access == 'methods':
        body.append('    peer_object = new;')
    for index, (label, alias, key, number) in enumerate(zip(
        ('alias', 'other', 'peer'), ('alias_t', 'other_t', 'peer_t'),
        ('base', 'other', 'peer'), steps,
    )):
        value = f"{width}'b{number & mask:0{width}b}"
        if access == 'scoped':
            body.append(f'    {alias}::data += {value};')
        elif index < 2:
            body.append(f'    {alias}::add({value});')
        else:
            body.append(f'    peer_object.add_for_object({value});')
        body.append(f'    show("{label}");')
        values[key] += number
        snapshot(label)
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Class static values preserve declaration identity across typedefs and specializations',
        '8.9 8.23 8.25',
        'A typedef of the same specialization shares storage. Changing value or type '
        'parameters creates an independent specialization. A class with the same name '
        'in another package or the local module has separate storage. Direct scope '
        'writes, static method calls and an object method exercise the same observations '
        'with fixed-width positive carry or negative updates.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, SCHEMES, ('packages', 'local'), ('scoped', 'methods'), ('carry', 'negative'),
    )]
