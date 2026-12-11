/* SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
 * Independent normative program interface-port witnesses (§37.13–37.15,
 * §37.10 detail 3 and §38.3). No use of the disputed §37.9 concrete child edges.
 */
#include <stddef.h>
#include <stdio.h>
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
    defined(vpiIODecl) && defined(vpiPortType) && defined(vpiInterfacePort) && \
    defined(vpiRefObj) && defined(vpiActual) && defined(vpiInstance) && \
    defined(vpiExpr) && defined(vpiLowConn) && defined(vpiPortIndex)

static int is_type(vpiHandle object, PLI_INT32 kind)
{
    return object != NULL && vpi_get(vpiType, object) == kind;
}

static int same(vpiHandle a, vpiHandle b)
{
    return a != NULL && b != NULL && vpi_compare_objects(a, b);
}

static int different(vpiHandle a, vpiHandle b)
{
    return a != NULL && b != NULL && !vpi_compare_objects(a, b);
}

static vpiHandle relation(PLI_INT32 kind, vpiHandle object)
{
    return object != NULL ? vpi_handle(kind, object) : NULL;
}

/* Scan to exhaustion (which releases the iterator). Do not keep a
 * vpi_get_str buffer across another string query. Reject duplicate names.
 */
static vpiHandle named(PLI_INT32 kind, vpiHandle scope, const char *name)
{
    vpiHandle it = scope != NULL ? vpi_iterate(kind, scope) : NULL;
    vpiHandle match = NULL, h;
    int count = 0;
    while (it != NULL && (h = vpi_scan(it)) != NULL) {
        if (!is_type(h, kind))
            continue;
        const char *n = vpi_get_str(vpiName, h);
        if (n != NULL && strcmp(n, name) == 0) {
            match = h;
            ++count;
        }
    }
    return count == 1 ? match : NULL;
}

static vpiHandle lookup(vpiHandle top, const char *name)
{
    /* All callers use literals or a local, writable buffer. */
    return top != NULL ? vpi_handle_by_name((PLI_BYTE8 *)name, top) : NULL;
}

static void show(const char *name, const char *property, int yes)
{
    vpi_printf((PLI_BYTE8 *)"%s %s=%d\n", name, property, yes != 0);
}

typedef struct {
    vpiHandle port_actual;
    vpiHandle io_actual;
} actuals;

static actuals inspect_formal(vpiHandle program, vpiHandle top,
                              const char *name, int index,
                              vpiHandle physical, PLI_INT32 actual_kind)
{
    vpiHandle port = named(vpiPort, program, name);
    vpiHandle io = named(vpiIODecl, program, name);
    vpiHandle low = relation(vpiLowConn, port);
    vpiHandle expr = relation(vpiExpr, io);
    actuals a = {NULL, NULL};
    if (is_type(low, vpiRefObj))
        a.port_actual = relation(vpiActual, low);
    if (is_type(expr, vpiRefObj))
        a.io_actual = relation(vpiActual, expr);
    show(name, "port kind", port != NULL &&
         vpi_get(vpiPortType, port) == vpiInterfacePort &&
         vpi_get(vpiPortIndex, port) == index);
    show(name, "lowconn ref", is_type(low, vpiRefObj));
    show(name, "iodecl expr ref", is_type(expr, vpiRefObj));
    show(name, "actual types", is_type(physical, actual_kind) &&
         is_type(a.port_actual, actual_kind) && is_type(a.io_actual, actual_kind));
    show(name, "both actuals physical",
         same(a.port_actual, physical) && same(a.io_actual, physical));
    show(name, "both paths same", same(a.port_actual, a.io_actual));
    show(name, "actual owners",
         same(top, relation(vpiInstance, a.port_actual)) &&
         same(top, relation(vpiInstance, a.io_actual)) &&
         different(program, relation(vpiInstance, a.port_actual)) &&
         different(program, relation(vpiInstance, a.io_actual)));
    return a;
}

static vpiHandle element(vpiHandle array, int index)
{
    return is_type(array, vpiInterfaceArray) ? vpi_handle_by_index(array, index) : NULL;
}

static void inspect_elements(vpiHandle program, vpiHandle top,
                             const char *name, actuals a, const char *physical_name)
{
    vpiHandle seen[2] = {NULL, NULL};
    int good = 1;
    for (int i = 0; i != 2; ++i) {
        char path[64];
        snprintf(path, sizeof path, "%s[%d]", physical_name, i);
        vpiHandle independently = lookup(top, path);
        vpiHandle p = element(a.port_actual, i);
        vpiHandle q = element(a.io_actual, i);
        seen[i] = p;
        good = good && is_type(independently, vpiInterface) &&
               is_type(p, vpiInterface) && is_type(q, vpiInterface) &&
               same(p, independently) && same(q, independently) &&
               same(top, relation(vpiInstance, p)) &&
               same(top, relation(vpiInstance, q)) &&
               different(program, relation(vpiInstance, p)) &&
               different(program, relation(vpiInstance, q));
    }
    show(name, "indexed elements", good && different(seen[0], seen[1]));
}

static PLI_INT32 inspect(PLI_BYTE8 *unused)
{
    (void)unused;
    vpiHandle call = vpi_handle(vpiSysTfCall, NULL);
    vpiHandle program = relation(vpiScope, call);
    vpiHandle args = call != NULL ? vpi_iterate(vpiArgument, call) : NULL;
    vpiHandle arg = args != NULL ? vpi_scan(args) : NULL;
    if (arg == NULL) {
        vpi_printf((PLI_BYTE8 *)"program probe argument unavailable\n");
        return 0;
    }
    s_vpi_value value = {0};
    value.format = vpiIntVal;
    vpi_get_value(arg, &value);
    int array = value.value.integer != 0;
    vpi_release_handle(args);

    /* Independently find the module, rather than deriving it from a
     * potentially incorrect vpiInstance of the object under test. */
    const char *top_name = array ? "test_vpi_program_array_interface_port_actual_identity"
                                 : "test_vpi_program_scalar_interface_port_actual_identity";
    vpiHandle top = vpi_handle_by_name((PLI_BYTE8 *)top_name, NULL);
    vpiHandle physical = lookup(top, "physical");
    vpiHandle decoy = lookup(top, "decoy");
    PLI_INT32 kind = array ? vpiInterfaceArray : vpiInterface;
    show("program", "scope", is_type(program, vpiProgram) &&
         is_type(top, vpiModule) && same(top, relation(vpiInstance, program)));
    actuals a = inspect_formal(program, top, "port_link", 0, physical, kind);
    actuals b = inspect_formal(program, top, "alias_link", 1, physical, kind);
    actuals d = inspect_formal(program, top, "decoy_link", 2, decoy, kind);
    show("shared", "actual same", same(a.port_actual, b.port_actual) &&
         same(a.io_actual, b.io_actual) && same(a.port_actual, b.io_actual));
    show("decoy", "actual distinct", different(physical, decoy) &&
         different(a.port_actual, d.port_actual) &&
         different(a.io_actual, d.io_actual));
    if (array) {
        inspect_elements(program, top, "port_link", a, "physical");
        inspect_elements(program, top, "alias_link", b, "physical");
        inspect_elements(program, top, "decoy_link", d, "decoy");
    }
    return 0;
}
#else
static PLI_INT32 inspect(PLI_BYTE8 *unused)
{
    (void)unused;
    vpi_printf((PLI_BYTE8 *)"program VPI declarations unavailable\n");
    return 0;
}
#endif

static void install(void)
{
    s_vpi_systf_data task = {0};
    task.type = vpiSysTask;
    task.tfname = (PLI_BYTE8 *)"$vt_program_port_actual";
    task.calltf = inspect;
    vpi_register_systf(&task);
}

void (*vlog_startup_routines[])(void) = {install, NULL};

#ifdef __cplusplus
}
#endif
