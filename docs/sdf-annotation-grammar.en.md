# SDF grammar used by the annotation tests

[日本語](sdf-annotation-grammar.md)

The fixtures follow [IEEE 1497-2001](https://standards.ieee.org/ieee/1497/2235/) §§5.3 and 5.6 and Annex A.1.3–A.1.4 for the grammar of the annotation file. IEEE 1800-2023 §32.5 illustrates `PATHPULSE` inside `ABSOLUTE`. In IEEE 1497, `PATHPULSE` and `PATHPULSEPERCENT` are delay types alongside `ABSOLUTE` and `INCREMENT`, directly inside `DELAY`. The test for malformed placement exercises the nested spelling separately.

The IEEE 1800-2023 §32.4.3 example uses bare `LABEL` values. The IEEE 1497 grammar uses a parenthesized delay value, as in `(LABEL (ABSOLUTE (D (5))))`. The four `LABEL` fixtures keep their behavioral assertions after this grammar correction. Independent checks for [parameter overrides](../tests/ch6/test_param_override_three_ways_module_interface_program.sv), [path delays](../tests/ch32/test_sdf_iopath_absolute.sv), [interconnect delays](../tests/ch32/test_sdf_interconnect.sv), and [timing checks](../tests/ch32/test_sdf_tchk_edge_condition_match.sv) can run on tools without `LABEL` annotation.

The [explicit-argument control](../tests/ch32/test_sdf_explicit_arguments_without_config.sv) omits the configuration file. The [empty-file probe](../tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv) applies to tools that accept an empty file. The [net-to-net PORT control](../tests/ch32/test_sdf_port_delay_net_to_net.sv) and [variable-driven PORT probe](../tests/ch32/test_sdf_port_delay.sv) keep the same expected port delay and exercise different load connections. [Fixture review](https://github.com/kurochan001/kirimasim-tests/issues/138)
