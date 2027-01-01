# Approved open-source tools and uses for kirimasim-tests

[日本語](OPEN_SOURCE_TOOLS.ja.md) · [README](../README.md) · [AI policy](../AI_POLICY.md)

Derive the expectation from the cited IEEE 1800-2023 clauses. Review a matching run before adding a pinned version to `:oracle:`. Keep the human review status in `:spec_check:` separate.

The table distinguishes minimum requirements (≥), pinned versions and examples of tested configurations. Use each tool only for the purpose shown.

| Tool | Approved use | Conditions and limits | Evidence |
| --- | --- | --- | --- |
| Icarus Verilog 13.0 | Check a non-formal test against its expected result. | Use the pinned `iverilog` and `vvp`. Record the qualifying version as `iverilog@13.0`. | [Suite reference](suite-reference.md) |
| Verilator 5.052 / 5.054 | Confirm eligible two-state cases. | Use the two prescribed seeds. Do not assign a Verilator token to X/Z-dependent expectations. | [Suite reference](suite-reference.md) · [README](../README.md) |
| SymbiYosys (SBY) | Check equivalence of two independently written models for formal cases. | Report the scope and formal result separately from simulator runs. | [README](../README.md) |
| kirimasim, Lyra, Xezim | Exercise runner support and investigate differences. | Record revisions and run conditions. A match alone does not add an oracle token. | [Suite reference](suite-reference.md) · [nightly.yml](../.github/workflows/nightly.yml) |
| Python ≥ 3.12, unittest | Run metadata, documentation and runner checks. | Keep generated records synchronized with their inputs and review status. | [check.yml](../.github/workflows/check.yml) |

## Other uses and source access

For an unlisted tool or a different use, [ask the maintainers](https://github.com/kurochan001/kirimasim-tests/issues/new/choose) first. Include the name, version, purpose and proposed evidence. Prior use in CI does not qualify a result as an expected value.

Running a tool grants no permission to inspect or port its source. Keep GPL or LGPL source out of implementation sessions. Follow the [commercial EDA restrictions and approval process](../AI_POLICY.md).
