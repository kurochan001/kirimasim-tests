#include <stddef.h>
#include "sv_vpi_user.h"

#ifdef __cplusplus
extern "C" {
#endif

#define TOP "test_vpi_assertion_system_pass_and_off_controls_respect_scope"

/* Step n applies controls[n] to the scope TOP.left, except the last step,
   which passes NULL to act on all assertions (IEEE 1800-2023 39.5.1). */
static const PLI_INT32 controls[] = {
    vpiAssertionSysDisablePassAction, vpiAssertionSysEnablePassAction,
    vpiAssertionSysOff, vpiAssertionSysOn, vpiAssertionSysDisablePassAction};

static PLI_INT32 scoped_control(PLI_BYTE8 *user_data)
{
    (void)user_data;
    vpiHandle it = vpi_iterate(vpiArgument, vpi_handle(vpiSysTfCall, NULL));
    vpiHandle argument = it != NULL ? vpi_scan(it) : NULL;
    if (argument == NULL) {
        vpi_printf("missing step argument\n");
        return 0;
    }
    s_vpi_value selection = {0};
    selection.format = vpiIntVal;
    vpi_get_value(argument, &selection);
    vpi_release_handle(it);
    int step = selection.value.integer;
    if (step < 0 || step > 4) {
        vpi_printf("bad step %d\n", step);
        return 0;
    }
    vpiHandle scope = NULL;
    if (step < 4) {
        scope = vpi_handle_by_name((PLI_BYTE8 *)TOP ".left", NULL);
        if (scope == NULL) {
            vpi_printf("scope .left missing\n");
            return 0;
        }
    }
    vpi_control(controls[step], scope);
    return 0;
}

static void register_control(void)
{
    s_vpi_systf_data def = {0};
    def.type = vpiSysTask;
    def.tfname = (PLI_BYTE8 *)"$vt_scoped_control";
    def.calltf = scoped_control;
    vpi_register_systf(&def);
}

void (*vlog_startup_routines[])(void) = {register_control, NULL};

#ifdef __cplusplus
}
#endif
