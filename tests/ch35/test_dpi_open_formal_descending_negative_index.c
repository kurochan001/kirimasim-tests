#include "svdpi.h"
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

int weigh_open(const svOpenArrayHandle a)
{
    int total = 0;
    if (svLeft(a, 1) != 3 || svRight(a, 1) != -1 || svSize(a, 1) != 5) return -1;
    for (int i = -1; i <= 3; ++i) {
        const int *item = (const int *)svGetArrElemPtr1(a, i);
        if (item == 0) return -2;
        total += *item * (i + 2);
    }
    return total;
}

#ifdef __cplusplus
}
#endif
