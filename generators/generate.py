#!/usr/bin/env python3
"""Writes the generated tests to tests/gen/, or checks that they are up to date.

Usage:
    python3 generators/generate.py            write tests/gen/ (and remove stale files)
    python3 generators/generate.py --check    exit with 1 if tests/gen/ is out of date
    python3 generators/generate.py --list     print the name of every generated test

Every mode first checks generators/oracles.txt and stops when a line names
no case or a case twice, or gives a Verilator token to a case that depends
on x or z.

See common.py for the form of a generator, and "Generated tests" in README.md.
"""

import argparse
import sys

import common
import interaction_nba
import interaction_expr
import interaction_select
import interaction_cond
import interaction_shift
import interaction_cast
import interaction_task
import interaction_binding
import interaction_struct
import interaction_case
import interaction_port
import interaction_array
import interaction_query
import interaction_stream
import interaction_compare
import interaction_method
import interaction_index
import interaction_queue
import interaction_queue_ref
import interaction_divide
import interaction_resize
import interaction_concat
import interaction_logic
import interaction_shortcircuit
import interaction_edge
import interaction_iff
import interaction_clocking
import interaction_assertion
import interaction_wait
import interaction_class_method
import interaction_return
import interaction_loop_nba
import interaction_process
import interaction_generate
import interaction_default
import interaction_event_task
import interaction_delay
import interaction_import
import interaction_memfile
import interaction_program
import interaction_nettype
import interaction_ifgenerate
import interaction_reactive
import interaction_config
import interaction_udp
import interaction_udpstate
import interaction_ifimport
import interaction_mailbox
import interaction_event_rebind
import interaction_dpi_nba
import interaction_constraint
import interaction_clockassert
import interaction_dpi_array
import interaction_class_array
import interaction_strengthfmt
import interaction_vif_class
import interaction_clockiff
import interaction_assocquery
import interaction_randreduce
import interaction_gendisable
import interaction_dist
import interaction_eventlife
import interaction_dpiquery
import interaction_sdfpath
import interaction_checksample
import interaction_progassert
import interaction_cgsample
import interaction_deferdis
import interaction_clockevent
import interaction_deferarg
import interaction_genenum
import interaction_pkgnba
import interaction_pkgwatch
import interaction_class_import
import interaction_gensub
import interaction_class_select
import interaction_genloop
import interaction_ifquery
import interaction_genexpr
import interaction_scansel
import interaction_progframe
import interaction_pkgquery
import interaction_eventflow
import interaction_timescope
import interaction_literal
import interaction_gatearray
import interaction_macro
import interaction_force
import interaction_sense
import interaction_ifexpr
import interaction_paramtype
import interaction_assertquery
import interaction_assertctl
import interaction_cycledrive
import interaction_litarg
import interaction_scopeclass
import interaction_casedigit
import interaction_progmod
import interaction_progif
import interaction_simend
import interaction_agglit
import interaction_delayval
import interaction_pkglookup
import interaction_escname
import interaction_hierproc
import interaction_hiername
import interaction_arrayloop
import interaction_loopsched
import interaction_litfmt
import interaction_compound
import interaction_inside
import interaction_range
import interaction_case_inside
import combination_events
import combination_nba
import combination_aggregates
import combination_io
import combination_monitors
import cg_option_levels
import gate_strength_truth
import keywords
import keywords_inherited
import primitive_array_bounds
import ambiguous_strength_union
import function_result_ranges
import primitive_array_identity
import function_formal_contexts
import array_element_refs
import bitvector_queries
import array_shape_queries
import stream_boundaries
import packed_lanes
import division_boundaries
import fourstate_boundaries
import arithmetic_context
import power_boundaries
import wide_scan
import nba_boundaries
import concat_slice_nba
import memory_file_boundaries
import memory_address_windows
import event_key_updates
import fread_memory_windows
import queue_slice_composition
import sparse_file_writes
import array_order_keys
import foreach_ragged_arrays
import string_argument_updates
import assoc_locator_widths
import real_rounding_contexts
import stream_window_layouts
import integral_real_contexts
import keyed_array_patterns
import nonansi_port_slices
import unpacked_slice_updates
import file_pushback_isolation
import gated_past_histories
import string_character_windows
import nested_tag_patterns
import assoc_traversal_updates
import scan_failure_cursor
import queue_survivor_refs
import enum_navigation_edges
import runtime_array_reductions
import fgets_line_windows
import dynamic_resize_copies
import legacy_dpi_select_windows
import vpi_callback_vectors
import class_static_storage
import inout_array_resolution
import repeat_assignment_capture
import indexed_clip_windows
import aggregate_array_compare
import select_value_events
import associative_copy_modes
import soft_union_overlay
import dpi_packed_array_modes
import bitstream_cast_frames
import enum_runtime_casts
import select_signed_context
import array_locator_coordinates
import unpacked_concat_aliases
import let_formal_conversion
import array_cond_defaults
import inside_open_bounds
import integral_string_bytes
import clog2_width_limits
import array_map_projections
import string_lexical_order
import assoc_map_wide_keys
import selected_incdec
import pattern_lvalue_routes
import real_bit_roundtrip
import negative_power_controls
import wide_value_boundaries
import constant_power_controls
import wide_shift_boundaries
import wide_cast_boundaries
import wide_force_boundaries
import wide_constant_calls
import wide_runtime_aliases
import wide_format_roundtrips
import packed_read_controls
import wide_format_fields
import wide_bitvector_queries
import wide_array_shapes
import scheduling
import strength
import wide_paths
import width_sign
import xz_propagation

GENERATORS = [interaction_progmod, interaction_progif, interaction_simend, interaction_scopeclass, interaction_casedigit, interaction_agglit, interaction_delayval, interaction_pkglookup, interaction_escname, interaction_hierproc, interaction_hiername, interaction_arrayloop, interaction_paramtype, interaction_assertquery, interaction_assertctl, interaction_cycledrive, interaction_litarg, interaction_ifexpr, interaction_loopsched, interaction_litfmt, interaction_macro, interaction_force, interaction_sense, interaction_gatearray, interaction_literal, interaction_timescope, interaction_eventflow, interaction_pkgquery, interaction_progframe, interaction_scansel, interaction_genexpr, interaction_ifquery, interaction_genloop, interaction_class_select, interaction_gensub, interaction_class_import, scheduling, width_sign, xz_propagation, strength, wide_paths, keywords,
              interaction_nba, interaction_expr, interaction_select, interaction_cond,
              interaction_shift, interaction_cast, interaction_task, interaction_binding,
              interaction_struct, interaction_case, interaction_port,
              interaction_array, interaction_query, interaction_stream,
              interaction_compare, interaction_method,
              interaction_index, interaction_queue, interaction_queue_ref,
              interaction_divide, interaction_resize,
              interaction_concat, interaction_logic,
              interaction_shortcircuit, interaction_edge, interaction_iff,
              interaction_clocking,
              interaction_assertion, interaction_wait, interaction_class_method, interaction_return,
              interaction_loop_nba, interaction_process, interaction_generate, interaction_default,
              interaction_event_task,
              interaction_delay,
              interaction_import,
              interaction_memfile,
              interaction_program,
              interaction_nettype,
              interaction_ifgenerate,
              interaction_reactive,
              interaction_config,
              interaction_udp,
              interaction_udpstate,
              interaction_ifimport,
              interaction_mailbox,
              interaction_event_rebind, interaction_dpi_nba, interaction_constraint, interaction_clockassert, interaction_dpi_array, interaction_class_array, interaction_strengthfmt, interaction_vif_class, interaction_clockiff, interaction_assocquery, interaction_randreduce,
              interaction_gendisable, interaction_dist, interaction_eventlife, interaction_dpiquery, interaction_sdfpath, interaction_checksample, interaction_progassert, interaction_cgsample, interaction_deferdis, interaction_compound, interaction_inside,
              interaction_range, interaction_case_inside, interaction_clockevent, interaction_deferarg, interaction_genenum, interaction_pkgnba, interaction_pkgwatch,
              combination_events, combination_nba, combination_aggregates, combination_io,
              combination_monitors, cg_option_levels, gate_strength_truth, keywords_inherited,
              primitive_array_bounds, ambiguous_strength_union,
              function_result_ranges, primitive_array_identity, function_formal_contexts,
              array_element_refs, bitvector_queries, array_shape_queries, stream_boundaries, packed_lanes, division_boundaries, fourstate_boundaries, arithmetic_context, power_boundaries, wide_scan, nba_boundaries, memory_file_boundaries, negative_power_controls, wide_value_boundaries, constant_power_controls, wide_shift_boundaries, wide_cast_boundaries, wide_force_boundaries, wide_constant_calls, wide_runtime_aliases, wide_format_roundtrips, packed_read_controls, wide_format_fields, wide_bitvector_queries, wide_array_shapes,
              concat_slice_nba, memory_address_windows, event_key_updates,
              fread_memory_windows, queue_slice_composition, sparse_file_writes,
              array_order_keys, foreach_ragged_arrays, string_argument_updates,
              assoc_locator_widths, real_rounding_contexts, stream_window_layouts,
              integral_real_contexts, keyed_array_patterns, nonansi_port_slices,
              unpacked_slice_updates, file_pushback_isolation, gated_past_histories,
              string_character_windows, nested_tag_patterns, assoc_traversal_updates,
              scan_failure_cursor, queue_survivor_refs, enum_navigation_edges,
              runtime_array_reductions, fgets_line_windows, dynamic_resize_copies,
              legacy_dpi_select_windows, vpi_callback_vectors, class_static_storage,
              inout_array_resolution, repeat_assignment_capture, indexed_clip_windows,
              aggregate_array_compare, select_value_events, associative_copy_modes,
              soft_union_overlay, dpi_packed_array_modes, bitstream_cast_frames,
              enum_runtime_casts, select_signed_context, array_locator_coordinates,
              unpacked_concat_aliases, let_formal_conversion, array_cond_defaults,
              inside_open_bounds, integral_string_bytes, clog2_width_limits,
              array_map_projections, string_lexical_order, assoc_map_wide_keys,
              selected_incdec, pattern_lvalue_routes, real_bit_roundtrip]


def oracle_problems(generators) -> list[str]:
    """Lines of oracles.txt that name no case or a case twice, and Verilator
    tokens on cases that depend on x or z (Verilator has two states)."""
    cases = {c.name: c for g in generators for c in g.cases()}
    problems, seen = [], set()
    for line in common.ORACLES.read_text(encoding="utf-8").splitlines() if common.ORACLES.exists() else []:
        if not line.strip() or line.startswith("#"):
            continue
        name, oracle = line.split(None, 1)
        if name in seen:
            problems.append(f"{name} is listed twice")
        seen.add(name)
        case = cases.get(name)
        if case is None:
            problems.append(f"{name} is not a case of any generator")
        elif case.fourstate and "verilator@" in oracle:
            problems.append(f"{name} depends on x or z but lists {oracle}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="only check that tests/gen/ is up to date")
    ap.add_argument("--list", action="store_true", help="print the names of the generated tests")
    args = ap.parse_args()

    files = common.outputs(GENERATORS)
    problems = oracle_problems(GENERATORS)
    for problem in problems:
        print(f"generators/oracles.txt: {problem}", file=sys.stderr)
    if problems:
        return 1
    if args.list:
        for path in sorted(files):
            if path.suffix == ".sv":
                print(path.stem)
        return 0
    present = {p for p in common.GEN.rglob("*") if p.is_file()} if common.GEN.exists() else set()
    stale = sorted(present - set(files))
    changed = sorted(p for p, text in files.items()
                     if not p.exists() or p.read_text(encoding="utf-8") != text)
    if args.check:
        for p in changed + stale:
            print(f"out of date: {p.relative_to(common.ROOT)}")
        if changed or stale:
            print("run python3 generators/generate.py")
        return 1 if changed or stale else 0
    for p in stale:
        p.unlink()
    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(files[p], encoding="utf-8")
    print(f"{sum(p.suffix == '.sv' for p in files)} generated tests; "
          f"{len(changed)} files written, {len(stale)} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
