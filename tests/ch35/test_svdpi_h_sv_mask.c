/* C side of test_svdpi_h_sv_mask (IEEE 1800-2023 35.3.2, H.10.1.2, I.3). */
#include "svdpi.h"
#include <stdio.h>
#include <string.h>

/* The replacement list of SV_MASK, made into a string by the preprocessor. */
#define VT_STR(x) #x
#define VT_XSTR(x) VT_STR(x)

/* SAME_TYPE(e, T) is 1 when the unevaluated expression e has exactly type T. */
#ifdef __cplusplus
template <typename A, typename B> struct vt_same { enum { value = 0 }; };
template <typename A> struct vt_same<A, A> { enum { value = 1 }; };
#define SAME_TYPE(e, T) ((int)vt_same<decltype(e), T>::value)
#else
#define SAME_TYPE(e, T) _Generic((e), T: 1, default: 0)
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Compare preprocessing tokens without evaluating the negative shift.
   Each literal below is one token, including << and ==. */
static int matches(const char *s, const char *const *tokens)
{
    for (; *tokens; ++tokens) {
        size_t n = strlen(*tokens);
        s += strspn(s, " \t");
        if (strncmp(s, *tokens, n) != 0)
            return 0;
        s += n;
    }
    return s[strspn(s, " \t")] == 0;
}

#define MASK_TOKENS "(", "~", "(", "-", "1", "<<", "(", "N", ")", ")", ")"

void dpi_check_sv_mask(void)
{
    static const char *const mask[] = { MASK_TOKENS, NULL };
    static const char *const extract[] = {
        "(", "(", "N", ")", "==", "32", "?", "(", "V", ")", ":",
        "(", "(", "V", ")", "&", MASK_TOKENS, ")", ")", NULL
    };
    printf("SV_MASK(N) expands to (~(-1 << (N))) %d\n",
           matches(VT_XSTR(SV_MASK(N)), mask));
    printf("SV_MASK(5) has type int %d\n", SAME_TYPE(SV_MASK(5), int));
    printf("SV_GET_UNSIGNED_BITS(V, N) expansion %d\n",
           matches(VT_XSTR(SV_GET_UNSIGNED_BITS(V, N)), extract));
    fflush(stdout);
}

#ifdef __cplusplus
}
#endif
