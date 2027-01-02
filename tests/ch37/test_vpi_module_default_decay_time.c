/* VPI application of test_vpi_module_default_decay_time (IEEE 1800-2023 37.5). */
#include <string.h>
#include "vpi_user.h"

#ifdef __cplusplus
extern "C" {
#endif

#define TOP "test_vpi_module_default_decay_time"

static void show(const char *label, const char *path)
{
    vpiHandle module = vpi_handle_by_name((PLI_BYTE8 *)path, NULL);

    if (module == NULL)
        vpi_printf((PLI_BYTE8 *)"%s: not found\n", label);
    else
        vpi_printf((PLI_BYTE8 *)"%s: default decay time %d\n", label,
                   (int)vpi_get(vpiDefDecayTime, module));
}

static PLI_INT32 decay_calltf(PLI_BYTE8 *user_data)
{
    (void)user_data;
    show("leaf", TOP ".leaf");
    show("top", TOP);
    return 0;
}

static void register_all(void)
{
    s_vpi_systf_data d;
    memset(&d, 0, sizeof d);
    d.type = vpiSysTask;
    d.tfname = (PLI_BYTE8 *)"$vt_decay";
    d.calltf = decay_calltf;
    vpi_register_systf(&d);
}

void (*vlog_startup_routines[])(void) = {register_all, 0};

#ifdef __cplusplus
}
#endif
