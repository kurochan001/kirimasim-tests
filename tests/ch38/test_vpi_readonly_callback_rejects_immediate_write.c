#include <stddef.h>
#include "vpi_user.h"

#ifdef __cplusplus
extern "C" {
#endif

static PLI_INT32 reject_write(p_cb_data data)
{
    s_vpi_value value = {0};
    vpiHandle sample = vpi_handle_by_name((PLI_BYTE8 *)"test_vpi_readonly_callback_rejects_immediate_write.sample", NULL);
    (void)data;

    if (sample == NULL) {
        vpi_printf("sample not found\n");
        return 0;
    }
    value.format = vpiIntVal;
    value.value.integer = 99;
    vpi_put_value(sample, &value, NULL, vpiNoDelay);
    vpi_printf("write error=%d\n", vpi_chk_error(NULL) >= vpiError);
    return 0;
}

static PLI_INT32 schedule(p_cb_data data)
{
    static s_vpi_time at_two = {vpiSimTime, 0, 2, 0.0};
    s_cb_data callback = {0};
    (void)data;

    callback.reason = cbReadOnlySynch;
    callback.cb_rtn = reject_write;
    callback.time = &at_two;
    vpi_register_cb(&callback);
    return 0;
}

static void register_check(void)
{
    s_cb_data callback = {0};
    callback.reason = cbStartOfSimulation;
    callback.cb_rtn = schedule;
    vpi_register_cb(&callback);
}

void (*vlog_startup_routines[])(void) = {register_check, NULL};

#ifdef __cplusplus
}
#endif
