# Disabling the caller of an imported DPI function

[日本語](dpi-function-disable-interpretation.md)

<a id="imported-function-disable"></a>

## Two clauses for one situation

IEEE 1800-2023 35.9 gives a disable protocol for imported tasks and functions. An imported subroutine enters the disabled state when a disable targets it or a parent, immediately after a call to an exported subroutine returns. An imported function then has to call `svAckDisabledState()` before it returns, and the simulator has to report a fatal error when it does not.

An imported function can call only exported functions (35.8), and a function cannot wait. The disable that reaches the caller of the imported function therefore has to run inside the exported function. Clause 9.6.2 says that the behavior is undefined when a disable statement within a function disables a block or a task that called the function.

- Reading a takes 35.9 as the specific rule for imported functions. After the exported function has disabled the calling block, `svIsDisabledState()` is 1, the acknowledgement is required, and a missing acknowledgement is a fatal error.
- Reading b takes 9.6.2 as it stands. The disable is undefined before the protocol of 35.9 begins, so a simulator may report an error at the disable statement.

## Tests

[`test_dpi_import_function_acknowledges_disable`](../tests/ch35/test_dpi_import_function_acknowledges_disable.sv) and [`test_dpi_import_function_rejects_omitted_acknowledgement`](../tests/ch35/test_dpi_import_function_rejects_omitted_acknowledgement.sv) follow reading a. They stay as they are, and the [ledger of contested readings](interpretation-splits.en.md) lists both. A result that differs in these two tests is not by itself a defect of the simulator.

The same point of 9.6.2 without DPI is `SV2023-9.6.2-EXTRACT-FUNCTION-DISABLE-CALLER-UNDEFINED`, whose [test](../tests/ch9/test_function_disable_caller_observation.sv) compares no result of the undefined operation.

## Observation

kirimasim `9559fb63b20e` follows reading b. It ends both tests with exit code 2 and the message `disable in a function of a block or task outside the function` at the disable statement. Its scheduler specification names 9.6.2 as the reason for this error.
