/* VPI application for IEEE 1800-2023 37.21, 37.47 and 38.2. */
#include <stddef.h>
#include <string.h>
#include "vpi_user.h"
#include "sv_vpi_user.h"

#ifdef __cplusplus
extern "C" {
#endif

#define TOP "test_vpi_scalar_continuous_load"

static vpiHandle assignment_to_ov(void)
{
    vpiHandle top = vpi_handle_by_name((PLI_BYTE8 *)TOP, NULL);
    vpiHandle it = top ? vpi_iterate(vpiContAssign, top) : NULL;
    vpiHandle ca, target = NULL;

    while (it && (ca = vpi_scan(it)) != NULL) {
        vpiHandle lhs = vpi_handle(vpiLhs, ca);
        const char *name = lhs ? vpi_get_str(vpiName, lhs) : NULL;
        if (name && strcmp(name, "ov") == 0)
            target = ca;
    }
    return target;
}

static int matches(vpiHandle load, vpiHandle target)
{
    int kind = vpi_get(vpiType, load);
    if (vpi_chk_error(NULL) >= vpiError || !target)
        return 0;
    if (kind == vpiContAssignBit) {
        int offset = vpi_get(vpiOffset, load);
        if (vpi_chk_error(NULL) >= vpiError || offset != 0)
            return 0;
        load = vpi_handle(vpiParent, load);
        if (vpi_chk_error(NULL) >= vpiError || !load)
            return 0;
    } else if (kind != vpiContAssign) {
        return 0;
    }
    return vpi_compare_objects(load, target) && vpi_chk_error(NULL) < vpiError;
}

static PLI_INT32 inspect(PLI_BYTE8 *data)
{
    vpiHandle target = assignment_to_ov();
    vpiHandle var = vpi_handle_by_name((PLI_BYTE8 *)TOP ".v", NULL);
    vpiHandle bit = var ? vpi_handle_by_index(var, 2) : NULL;
    vpiHandle it = bit ? vpi_iterate(vpiLoad, bit) : NULL, load;
    int count = 0, matched = 0;

    (void)data;
    while (it && (load = vpi_scan(it)) != NULL) {
        ++count;
        matched += matches(load, target);
    }
    vpi_printf((PLI_BYTE8 *)"scalar load count=%d assignment=%d\n", count, matched);
    return 0;
}

static void install(void)
{
    s_vpi_systf_data task = {0};
    task.type = vpiSysTask;
    task.tfname = (PLI_BYTE8 *)"$vt_scalar_load";
    task.calltf = inspect;
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {install, NULL};

#ifdef __cplusplus
}
#endif
