#include "svdpi.h"
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

int mask_values(void)
{
    return (uint32_t)SV_MASK(0) == 0u &&
           (uint32_t)SV_MASK(1) == 1u &&
           (uint32_t)SV_MASK(30) == 0x3fffffffu &&
           (uint32_t)SV_MASK(31) == 0x7fffffffu &&
           (uint32_t)SV_GET_UNSIGNED_BITS(0xffffffffu, 0) == 0u &&
           (uint32_t)SV_GET_UNSIGNED_BITS(0xfedcba98u, 31) == 0x7edcba98u &&
           (uint32_t)SV_GET_UNSIGNED_BITS(0xfedcba98u, 32) == 0xfedcba98u;
}

int signed_values(void)
{
    return (uint32_t)SV_GET_SIGNED_BITS(0xfffffffeu, 0) == 0u &&
           (uint32_t)SV_GET_SIGNED_BITS(1u, 0) == 0xffffffffu &&
           (uint32_t)SV_GET_SIGNED_BITS(1u, 1) == 1u &&
           (uint32_t)SV_GET_SIGNED_BITS(2u, 1) == 0xfffffffeu &&
           (uint32_t)SV_GET_SIGNED_BITS(0x80000005u, 30) == 5u &&
           (uint32_t)SV_GET_SIGNED_BITS(0x40000005u, 30) == 0xc0000005u &&
           (uint32_t)SV_GET_SIGNED_BITS(0xfedcba98u, 32) == 0xfedcba98u;
}

#ifdef __cplusplus
}
#endif
