#include <stddef.h>
#include <stdint.h>
#include "vpi_user.h"

enum read_mode { same_width, wider, mixed };
enum { aux_width = 161 };

static vpiHandle same, large, integer, one_bit;
static int watched_width, mode;

static void show_vector(const char *label, const s_vpi_vecval *vector, int width)
{
    static const char states[] = "01zx";
    char bits[aux_width + 1];
    for (int i = 0; i < width; ++i) {
        int shift = i % 32;
        unsigned a = ((uint32_t)vector[i / 32].aval >> shift) & 1u;
        unsigned b = ((uint32_t)vector[i / 32].bval >> shift) & 1u;
        bits[width - i - 1] = states[a + 2u * b];
    }
    bits[width] = '\0';
    vpi_printf("%s=%s\n", label, bits);
}

static void read_vector(const char *label, vpiHandle object, int width)
{
    s_vpi_value value = {.format = vpiVectorVal};
    vpi_get_value(object, &value);
    if (value.format == vpiVectorVal && value.value.vector)
        show_vector(label, value.value.vector, width);
    else
        vpi_printf("invalid vector for %s\n", label);
}

static PLI_INT32 value_changed(p_cb_data callback)
{
    if (!callback->value || callback->value->format != vpiVectorVal ||
        !callback->value->value.vector) {
        vpi_printf("missing callback vector\n");
        return 0;
    }
    const s_vpi_vecval *saved = callback->value->value.vector;
    show_vector("before", saved, watched_width);
    if (mode == same_width) {
        read_vector("aux_same", same, watched_width);
    } else {
        if (mode == mixed) {
            s_vpi_value value = {.format = vpiIntVal};
            vpi_get_value(integer, &value);
            vpi_printf("aux_int=%d\n", (int)value.value.integer);
            show_vector("after", saved, watched_width);
        }
        read_vector("aux_large", large, aux_width);
        if (mode == mixed) {
            show_vector("after", saved, watched_width);
            read_vector("aux_bit", one_bit, 1);
        }
    }
    show_vector("after", saved, watched_width);
    return 0;
}

static PLI_INT32 arm(PLI_BYTE8 *unused)
{
    static s_vpi_time time = {.type = vpiSuppressTime};
    static s_vpi_value format = {.format = vpiVectorVal};
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle scope = vpi_handle(vpiScope, call);
    vpiHandle args = vpi_iterate(vpiArgument, call);
    vpiHandle mode_arg = args ? vpi_scan(args) : NULL;
    vpiHandle watched = vpi_handle_by_name("watched", scope);
    same = vpi_handle_by_name("aux_same", scope);
    large = vpi_handle_by_name("aux_large", scope);
    integer = vpi_handle_by_name("aux_int", scope);
    one_bit = vpi_handle_by_name("aux_bit", scope);
    if (!watched || !same || !large || !integer || !one_bit || !mode_arg) {
        vpi_printf("missing callback input\n");
        return 0;
    }
    s_vpi_value mode_value = {.format = vpiIntVal};
    vpi_get_value(mode_arg, &mode_value);
    mode = mode_value.value.integer;
    vpi_release_handle(args);
    watched_width = vpi_get(vpiSize, watched);
    vpi_printf("width=%d\n", watched_width);
    if (watched_width < 1 || watched_width > aux_width) {
        vpi_printf("invalid callback width\n");
        return 0;
    }
    /* Pre-size ordinary VPI scratch storage before asking for callback storage. */
    s_vpi_value warmup = {.format = vpiVectorVal};
    vpi_get_value(large, &warmup);
    s_cb_data callback = {.reason = cbValueChange, .cb_rtn = value_changed,
                          .obj = watched, .time = &time, .value = &format};
    if (!vpi_register_cb(&callback))
        vpi_printf("could not register callback\n");
    return 0;
}

static void register_task(void)
{
    s_vpi_systf_data task = {.type = vpiSysTask, .tfname = "$watch_callback_vector",
                            .calltf = arm};
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {register_task, NULL};
