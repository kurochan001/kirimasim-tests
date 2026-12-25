#include <stdio.h>
#include "svdpi.h"

#ifdef __cplusplus
extern "C" {
#endif

void inspect_layout(const svOpenArrayHandle native, const svOpenArrayHandle packed)
{
    const int *pointer = (const int *)svGetArrayPtr(native);
    int size_matches = svSizeOfArray(native) == (int)(3 * sizeof *pointer);
    int extremes_match = pointer != NULL && size_matches && pointer[0] == 31 && pointer[2] == 59;
    printf("native pointer=%d bytes=%d extremes=%d\n", pointer != NULL,
           size_matches, extremes_match);

    /* H.12.3 permits pointer access to packed elements per array. H.12.4
       specifies NULL and zero without C layout. Otherwise compare the
       three addresses with the reported byte count in either index order.
       The implementation need not use the canonical copy representation. */
    const unsigned char *base = (const unsigned char *)svGetArrayPtr(packed);
    int bytes = svSizeOfArray(packed);
    int layout_ok = base == NULL && bytes == 0;
    if (base != NULL && bytes > 0 && bytes % 3 == 0) {
        int stride = bytes / 3;
        const void *lo = svGetArrElemPtr1(packed, 2);
        const void *mid = svGetArrElemPtr1(packed, 3);
        const void *hi = svGetArrElemPtr1(packed, 4);
        layout_ok = mid == base + stride
            && ((lo == base && hi == base + 2 * stride)
                || (hi == base && lo == base + 2 * stride));
    }
    svLogicVecVal element = {0};
    svGetLogicArrElemVecVal(&element, packed, 2);
    int bits_match = (element.aval & 0x3fu) == 0x19u && (element.bval & 0x3fu) == 0x0au;
    printf("packed layout consistent=%d four-state value=%d\n", layout_ok, bits_match);
    fflush(stdout);
}

#ifdef __cplusplus
}
#endif
