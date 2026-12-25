/* The VPI application of test_vpi_array_callback_index_after_nonblocking_write. */
#include <stddef.h>
#include "vpi_user.h"

static s_vpi_time change_time;
static s_vpi_value change_value;

static PLI_INT32 changed(p_cb_data data)
{
    vpi_printf((PLI_BYTE8 *)"%d: %s index %d, %s\n", (int)data->time->low, data->user_data,
               (int)data->index, data->value->value.str);
    return 0;
}

static PLI_INT32 watch_arrays(PLI_BYTE8 *user_data)
{
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle arguments = vpi_iterate(vpiArgument, call);
    static const char *const names[] = {"down", "up", "low"};
    vpiHandle array;
    int i = 0;

    (void)user_data;
    change_time.type = vpiSimTime;
    change_value.format = vpiHexStrVal;
    while (arguments != NULL && (array = vpi_scan(arguments)) != NULL) {
        s_cb_data data;

        data.reason = cbValueChange;
        data.cb_rtn = changed;
        data.obj = array;
        data.time = &change_time;
        data.value = &change_value;
        data.index = 0;
        data.user_data = (PLI_BYTE8 *)names[i++];
        if (vpi_register_cb(&data) == NULL)
            vpi_printf((PLI_BYTE8 *)"no callback on %s\n", data.user_data);
    }
    return 0;
}

static void register_task(void)
{
    s_vpi_systf_data task;

    task.type = vpiSysTask;
    task.sysfunctype = 0;
    task.tfname = (PLI_BYTE8 *)"$vt_watch_arrays";
    task.calltf = watch_arrays;
    task.compiletf = NULL;
    task.sizetf = NULL;
    task.user_data = NULL;
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {register_task, NULL};
