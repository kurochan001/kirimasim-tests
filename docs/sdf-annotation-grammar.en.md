# SDF grammar used by the annotation tests

[日本語](sdf-annotation-grammar.md)

The fixtures follow [IEEE 1497-2001](https://standards.ieee.org/ieee/1497/2235/) §§5.3 and 5.6 and Annex A.1.3–A.1.4 for the grammar of the annotation file. IEEE 1800-2023 §32.5 illustrates `PATHPULSE` inside `ABSOLUTE`. In IEEE 1497, `PATHPULSE` and `PATHPULSEPERCENT` are delay types alongside `ABSOLUTE` and `INCREMENT`, directly inside `DELAY`. The [legal placement test](../tests/ch32/test_sdf_pathpulse_delay_placement.sv) checks that a one-tick pulse disappears, a two-tick pulse drives X and a three-tick pulse passes.

The suite leaves the exit status and diagnostic format for nested placement to the simulator. The [kirimasim check](../tools/run_kirimasim_pathpulse.py) first requires the legal waveform and a clean exit. It then runs the same design with `+nested_pathpulse` and requires the specific input error before annotation returns. A crash, timeout or unrelated error fails the check.

```sh
python3 tools/run_kirimasim_pathpulse.py --kirimasim /path/to/kirimasim
```

The IEEE 1800-2023 §32.4.3 example uses bare `LABEL` values. The IEEE 1497 grammar uses a parenthesized delay value, as in `(LABEL (ABSOLUTE (D (5))))`. The four `LABEL` fixtures keep their behavioral assertions after this grammar correction. Independent checks for [parameter overrides](../tests/ch6/test_param_override_three_ways_module_interface_program.sv), [path delays](../tests/ch32/test_sdf_iopath_absolute.sv), [interconnect delays](../tests/ch32/test_sdf_interconnect.sv), and [timing checks](../tests/ch32/test_sdf_tchk_edge_condition_match.sv) can run on tools without `LABEL` annotation.

The [scale-type test](../tests/ch32/test_sdf_scale_type_members.sv) checks all 15 delays without a named configuration file. Its w13 still selects `FROM_MAXIMUM` with a log file and must give 20. The separate empty-file probe compares w10 and w11 using the same scaling, with all seven arguments specified on w11.

The [explicit-argument control](../tests/ch32/test_sdf_explicit_arguments_without_config.sv) omits the configuration file. The [empty-file probe](../tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv) applies to tools that accept an empty file. The [net-to-net PORT control](../tests/ch32/test_sdf_port_delay_net_to_net.sv) and [variable-driven PORT probe](../tests/ch32/test_sdf_port_delay.sv) keep the same expected port delay and exercise different load connections. [Fixture review](https://github.com/kurochan001/kirimasim-tests/issues/138)
