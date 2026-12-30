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

<a id="outer-task-after-function-ack"></a>

## Function acknowledgement and the outer task

The [transfer test](../tests/ch35/test_dpi_disabled_transfer_values.sv) uses `task_stop` disabling `task_worker` as its task control. Under 35.9 it checks the exported task's return status separately from the state the importing task reads with `svIsDisabledState()` immediately on return. Both are 1 when the caller's block is disabled. Disabling only the exported task itself is a separate case.

The path where `function_stop` disables `function_worker` assumes reading a. The test requires the inner imported function to call `svAckDisabledState()` once before returning if disabled. That acknowledgement alone cannot establish the state of the outer task. The outer checks independently require an exported task status of 1 and a disabled state of 1. A trial with supplied caller information is kept separate from one without it.

Under reading b, 9.6.2 leaves the function path undefined. A difference on that path alone cannot establish nonconformance. The test compares values on ordinary completion. After disable, the output, inout and function return values visible to a peer process have no fixed expected values.

The [checker regression tests](../tools/test_dpi_disabled_values.py) vary the inner acknowledgement, the two outer checks and the transferred values independently using synthetic inputs. They provide no simulation evidence.
