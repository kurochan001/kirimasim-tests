#include "svdpi.h"

#ifdef __cplusplus
extern "C" {
#endif

int show(const svOpenArrayHandle a)
{
    const int *first = (const int *)svGetArrElemPtr1(a, 0);
    if (first == 0) return -1;
    return 100 * svSize(a, 1) + *first;
}

void fill(const svOpenArrayHandle a)
{
    for (int i = 0; i < svSize(a, 1); ++i) {
        int *slot = (int *)svGetArrElemPtr1(a, i);
        if (slot != 0) *slot = 40 + i;
    }
}

#ifdef __cplusplus
}
#endif
