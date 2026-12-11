/* Independent program/interface port connection and identity probe.
 * IEEE 1800-2023 37.13-37.15, 37.10 and 38.3. No 37.9 iteration oracle.
 * SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
 */
#include <stddef.h>
#include <string.h>
#include "vpi_user.h"
#if defined(__has_include)
# if __has_include("sv_vpi_user.h")
#  include "sv_vpi_user.h"
# endif
#else
# include "sv_vpi_user.h"
#endif

#ifdef __cplusplus
extern "C" {
#endif

#if defined(vpiProgram) && defined(vpiInterface) && defined(vpiInterfaceArray) && \
    defined(vpiInstance) && defined(vpiPort) && defined(vpiIODecl) && \
    defined(vpiLowConn) && defined(vpiExpr) && defined(vpiActual) && \
    defined(vpiRefObj) && defined(vpiPortType) && defined(vpiInterfacePort)
static int is_type(vpiHandle h, PLI_INT32 type)
{
    return h != NULL && vpi_get(vpiType, h) == type;
}

static int same(vpiHandle a, vpiHandle b)
{
    return a != NULL && b != NULL && vpi_compare_objects(a, b);
}

static vpiHandle relation(PLI_INT32 rel, vpiHandle h)
{
    return h != NULL ? vpi_handle(rel, h) : NULL;
}

static vpiHandle named(vpiHandle owner, PLI_INT32 kind, const char *name)
{
    vpiHandle it = owner != NULL ? vpi_iterate(kind, owner) : NULL;
    vpiHandle h, found = NULL;
    int count = 0;
    while (it != NULL && (h = vpi_scan(it)) != NULL) {
        /* vpi_get_str uses temporary storage: consume it before another call. */
        const char *actual = vpi_get_str(vpiName, h);
        if (actual != NULL && strcmp(actual, name) == 0) {
            found = h;
            ++count;
        }
    }
    /* The exhausted iterator has been released by vpi_scan. */
    return count == 1 ? found : NULL;
}

static vpiHandle by_name(vpiHandle module, const char *name)
{
    return module != NULL ? vpi_handle_by_name((PLI_BYTE8 *)name, module) : NULL;
}

static void report(const char *name, int ok)
{
    vpi_printf((PLI_BYTE8 *)"%s=%d\n", name, !!ok);
}

static int array_elements(vpiHandle actual, vpiHandle module, int decoy)
{
    if (!is_type(actual, vpiInterfaceArray))
        return 0;
    vpiHandle a = vpi_handle_by_index(actual, 0);
    vpiHandle b = vpi_handle_by_index(actual, 1);
    vpiHandle na = by_name(module, decoy ? "decoy[0]" : "physical[0]");
    vpiHandle nb = by_name(module, decoy ? "decoy[1]" : "physical[1]");
    return is_type(a, vpiInterface) && is_type(b, vpiInterface) &&
           same(a, na) && same(b, nb) && !same(a, b) &&
           same(module, relation(vpiInstance, a)) &&
           same(module, relation(vpiInstance, b));
}

static PLI_INT32 inspect(PLI_BYTE8 *unused)
{
    (void)unused;
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle scope = relation(vpiScope, call);
    vpiHandle it = call != NULL ? vpi_iterate(vpiArgument, call) : NULL;
    vpiHandle arg = it != NULL ? vpi_scan(it) : NULL;
    if (!is_type(scope, vpiProgram) || arg == NULL) {
        if (arg != NULL)
            vpi_release_handle(it);
        vpi_printf((PLI_BYTE8 *)"program-vpi observer unavailable\n");
        return 0;
    }
    s_vpi_value value = {0};
    value.format = vpiIntVal;
    vpi_get_value(arg, &value);
    vpi_release_handle(it);
    int is_array = value.value.integer != 0;
    PLI_INT32 type = is_array ? vpiInterfaceArray : vpiInterface;
    vpiHandle module = relation(vpiInstance, scope);
    vpiHandle physical = by_name(module, "physical");
    vpiHandle decoy = by_name(module, "decoy");
    const char *names[] = {"port_link", "shared_link", "other_link"};
    vpiHandle from_port[3] = {NULL, NULL, NULL};
    vpiHandle from_decl[3] = {NULL, NULL, NULL};
    int ports = 1, iodecls = 1, low_refs = 1, expr_refs = 1;
    int port_types = 1, decl_types = 1, port_identity = 1, decl_identity = 1;
    int path_identity = 1, owners = 1, elements = 1;
    for (int i = 0; i < 3; ++i) {
        vpiHandle port = named(scope, vpiPort, names[i]);
        vpiHandle decl = named(scope, vpiIODecl, names[i]);
        vpiHandle low = is_type(port, vpiPort) ? relation(vpiLowConn, port) : NULL;
        vpiHandle expr = is_type(decl, vpiIODecl) ? relation(vpiExpr, decl) : NULL;
        vpiHandle target = i == 2 ? decoy : physical;
        ports &= is_type(port, vpiPort) && vpi_get(vpiPortType, port) == vpiInterfacePort;
        iodecls &= is_type(decl, vpiIODecl);
        low_refs &= is_type(low, vpiRefObj);
        expr_refs &= is_type(expr, vpiRefObj);
        from_port[i] = is_type(low, vpiRefObj) ? relation(vpiActual, low) : NULL;
        from_decl[i] = is_type(expr, vpiRefObj) ? relation(vpiActual, expr) : NULL;
        port_types &= is_type(from_port[i], type);
        decl_types &= is_type(from_decl[i], type);
        port_identity &= same(from_port[i], target);
        decl_identity &= same(from_decl[i], target);
        path_identity &= same(from_port[i], from_decl[i]);
        owners &= same(module, relation(vpiInstance, from_port[i])) &&
                  same(module, relation(vpiInstance, from_decl[i]));
        if (is_array)
            elements &= array_elements(from_port[i], module, i == 2) &&
                        array_elements(from_decl[i], module, i == 2);
    }
    report("physical lookup", is_type(module, vpiModule) &&
           is_type(physical, type) && is_type(decoy, type) && !same(physical, decoy));
    report("interface port type", ports);
    report("io declarations", iodecls);
    report("lowconn ref obj", low_refs);
    report("iodecl expr ref obj", expr_refs);
    report("port actual type", port_types);
    report("iodecl actual type", decl_types);
    report("port actual identity", port_identity);
    report("iodecl actual identity", decl_identity);
    report("both paths same actual", path_identity);
    report("shared actual same", same(from_port[0], from_port[1]) &&
           same(from_decl[0], from_decl[1]));
    report("distinct actual unequal", from_port[0] != NULL && from_port[2] != NULL &&
           from_decl[0] != NULL && from_decl[2] != NULL &&
           !same(from_port[0], from_port[2]) && !same(from_decl[0], from_decl[2]));
    report("actual owner is module", owners);
    if (is_array)
        report("array elements identity and owner", elements);
    return 0;
}
#else
static PLI_INT32 inspect(PLI_BYTE8 *unused)
{
    (void)unused;
    vpi_printf((PLI_BYTE8 *)"program-vpi header capability unavailable\n");
    return 0;
}
#endif

static void install(void)
{
    s_vpi_systf_data task = {0};
    task.type = vpiSysTask;
    task.tfname = (PLI_BYTE8 *)"$vt_program_actual_identity";
    task.calltf = inspect;
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {install, NULL};

#ifdef __cplusplus
}
#endif
