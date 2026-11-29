#include <stdio.h>
#include "svdpi.h"

#ifdef __cplusplus
extern "C" {
#endif

enum { max_width = 129, max_words = SV_PACKED_DATA_NELEMS(max_width) };
enum direction { input_mode, inout_mode, output_mode };

static int coordinates(svOpenArrayHandle data, int rank, int index[4][2])
{
    int bounds[2][2] = {{0, 0}, {0, 0}};
    int dimensions = svDimensions(data);
    printf("rank=%d\n", dimensions);
    if (dimensions != rank || rank < 1 || rank > 2)
        return 0;
    for (int dim = 0; dim < rank; ++dim) {
        int left = svLeft(data, dim + 1);
        int right = svRight(data, dim + 1);
        printf("bounds=%d:%d\n", left, right);
        if (svSize(data, dim + 1) != 2)
            return 0;
        bounds[dim][0] = left;
        bounds[dim][1] = right;
    }
    int elements = 1 << rank;
    for (int n = 0; n < elements; ++n) {
        index[n][0] = bounds[0][n >> (rank - 1)];
        index[n][1] = bounds[1][n & 1];
    }
    return elements;
}

static void print_word(int ordinal, const char *bits, int width)
{
    printf("c%d=%.*s\n", ordinal, width, bits);
}

void packed_transfer_bit(svOpenArrayHandle data, int rank, int width, int mode)
{
    int index[4][2];
    int elements = coordinates(data, rank, index);
    for (int n = 0; n < elements; ++n) {
        int i = index[n][0], j = index[n][1];
        svBitVecVal value[max_words] = {0};
        char bits[max_width];
        if (mode != output_mode) {
            if (rank == 1)
                svGetBitArrElem1VecVal(value, data, i);
            else
                svGetBitArrElem2VecVal(value, data, i, j);
        }
        for (int b = 0; b < width; ++b) {
            unsigned mask = 1u << (b % 32);
            bits[width - 1 - b] = (value[b / 32] & mask) ? '1' : '0';
            if (mode == output_mode ? (b + n) % 2 != 0 : (b + n) % 3 == 0)
                value[b / 32] ^= mask;
        }
        if (mode != output_mode)
            print_word(n, bits, width);
        if (mode != input_mode) {
            if (rank == 1)
                svPutBitArrElem1VecVal(data, value, i);
            else
                svPutBitArrElem2VecVal(data, value, i, j);
        }
    }
    fflush(stdout);
}

void packed_transfer_logic(svOpenArrayHandle data, int rank, int width, int mode)
{
    static const char states[] = "01zx";
    int index[4][2];
    int elements = coordinates(data, rank, index);
    for (int n = 0; n < elements; ++n) {
        int i = index[n][0], j = index[n][1];
        svLogicVecVal value[max_words] = {{0, 0}};
        char bits[max_width];
        if (mode != output_mode) {
            if (rank == 1)
                svGetLogicArrElem1VecVal(value, data, i);
            else
                svGetLogicArrElem2VecVal(value, data, i, j);
        }
        for (int b = 0; b < width; ++b) {
            svLogicVecVal *word = &value[b / 32];
            unsigned mask = 1u << (b % 32);
            unsigned a = (word->aval & mask) != 0;
            unsigned xz = (word->bval & mask) != 0;
            bits[width - 1 - b] = states[a | (xz << 1)];
            if (mode == output_mode) {
                unsigned state = (unsigned)(b + 2 * n) % 4u;
                if (state & 1u)
                    word->aval |= mask;
                if (state & 2u)
                    word->bval |= mask;
            } else if ((b + n) % 3 == 0) {
                word->aval ^= mask;
            }
        }
        if (mode != output_mode)
            print_word(n, bits, width);
        if (mode != input_mode) {
            if (rank == 1)
                svPutLogicArrElem1VecVal(data, value, i);
            else
                svPutLogicArrElem2VecVal(data, value, i, j);
        }
    }
    fflush(stdout);
}

#ifdef __cplusplus
}
#endif
