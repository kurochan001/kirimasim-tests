#include "svdpi.h"
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define AS_TEXT(x) #x
#define EXPANSION(x) AS_TEXT(x)

int mask_text(void)
{
    const char *s = EXPANSION(SV_MASK(width));
    const char *want = "(~(-1<<(width)))";
    while (*s) {
        if (*s != ' ' && *s != '\t' && *s != *want++) return 0;
        ++s;
    }
    return *want == 0;
}

#ifdef __cplusplus
}
#endif
