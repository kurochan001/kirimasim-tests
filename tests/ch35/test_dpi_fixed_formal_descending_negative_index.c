#include "svdpi.h"
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

int weigh_fixed(const int *a)
{
    int total = 0;
    for (int i = 0; i < 5; ++i)
        total += a[i] * (i + 1);
    return total;
}

#ifdef __cplusplus
}
#endif
