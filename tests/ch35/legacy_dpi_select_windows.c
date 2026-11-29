#include <inttypes.h>
#include <stdio.h>
#include "svdpi.h"

/* The widest generated HDL input has 129 bits. */
enum { max_words = SV_CANONICAL_SIZE(129) };

static uint32_t mask_for(int length)
{
    return UINT32_MAX >> (32 - length);
}

static char display_logic(svLogic value)
{
    switch (value) {
    case sv_0: return '0';
    case sv_1: return '1';
    case sv_z: return 'z';
    case sv_x: return 'x';
    default: return '?';
    }
}

void legacy_windows_bit(const svBitPackedArrRef source, svBitPackedArrRef result,
                        int width, int start, int length)
{
    svBitVec32 words[max_words] = {0};
    svBitVec32 part = 0;
    int scalar = start == 0 ? width - 1 : 0;
    svBit selected = svGetSelectBit(source, scalar);
    svGetPartSelectBit(&part, source, start, length);
    printf("select=%u part=%08" PRIx32 " bits=%08" PRIx32 "\n",
           (unsigned)selected, part & mask_for(length),
           svGetBits(source, start, length) & mask_for(length));
    if (width >= 64) {
        int offset = start < width - 64 ? start : width - 64;
        printf("wide offset=%d value=%016" PRIx64 "\n", offset, svGet64Bits(source, offset));
    }

    svGetBitVec32(words, source, width);
    svPutBitVec32(result, words, width);
    svPutPartSelectBit(result, UINT32_C(0xd2963acb), start, length);
    svPutSelectBit(result, scalar, selected == sv_1 ? sv_0 : sv_1);
    fflush(stdout);
}

void legacy_windows_logic(const svLogicPackedArrRef source, svLogicPackedArrRef result,
                          int width, int start, int length)
{
    svLogicVec32 words[max_words] = {{0, 0}};
    svLogicVec32 part = {0, 0};
    const svLogicVec32 replacement = {UINT32_C(0xd2963acb), UINT32_C(0x6d92e7b6)};
    int scalar = start == 0 ? width - 1 : 0;
    svLogic selected = svGetSelectLogic(source, scalar);
    svGetPartSelectLogic(&part, source, start, length);
    printf("select=%c part=%08" PRIx32 "/%08" PRIx32 "\n",
           display_logic(selected),
           part.c & mask_for(length), part.d & mask_for(length));

    svGetLogicVec32(words, source, width);
    svPutLogicVec32(result, words, width);
    svPutPartSelectLogic(result, replacement, start, length);
    svPutSelectLogic(result, scalar, selected == sv_z ? sv_x : sv_z);
    fflush(stdout);
}
