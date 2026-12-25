/* The VPI application of test_vpi_literal_argument_constant_types. */
#include <stddef.h>
#include "vpi_user.h"

static const char *kind(PLI_INT32 type)
{
    switch (type) {
    case vpiDecConst: return "decimal";
    case vpiBinaryConst: return "binary";
    case vpiOctConst: return "octal";
    case vpiHexConst: return "hexadecimal";
    case vpiStringConst: return "string";
    case vpiRealConst: return "real";
    default: return "other";
    }
}

static PLI_INT32 literals(PLI_BYTE8 *user_data)
{
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle arguments = vpi_iterate(vpiArgument, call);
    vpiHandle argument;

    (void)user_data;
    while (arguments != NULL && (argument = vpi_scan(arguments)) != NULL) {
        PLI_INT32 type = vpi_get(vpiConstType, argument);
        s_vpi_value value;

        vpi_printf((PLI_BYTE8 *)"%s, %s, ",
                   vpi_get(vpiType, argument) == vpiConstant ? "vpiConstant" : "other",
                   kind(type));
        if (type == vpiRealConst) {
            value.format = vpiRealVal;
            vpi_get_value(argument, &value);
            vpi_printf((PLI_BYTE8 *)"%.1f\n", value.value.real);
        } else {
            value.format = type == vpiStringConst ? vpiStringVal : vpiBinStrVal;
            vpi_get_value(argument, &value);
            vpi_printf((PLI_BYTE8 *)"size %d, %s\n", (int)vpi_get(vpiSize, argument),
                       value.value.str);
        }
    }
    return 0;
}

static void register_task(void)
{
    s_vpi_systf_data task;

    task.type = vpiSysTask;
    task.sysfunctype = 0;
    task.tfname = (PLI_BYTE8 *)"$vt_literals";
    task.calltf = literals;
    task.compiletf = NULL;
    task.sizetf = NULL;
    task.user_data = NULL;
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {register_task, NULL};
