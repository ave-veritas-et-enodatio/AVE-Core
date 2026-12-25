/* One voxel of a tube, filled or passed over. The state is which of the next 2N voxels are taken already. Pull form, so that every thread writes its own part. */
#include <stdint.h>
void step(const double *old, double *new_, int bits, const uint64_t *masks, int count)
{
    const int64_t size = (int64_t)1 << bits;
#pragma omp parallel for schedule(static)
    for (int64_t u = 0; u < size; u++) {
        const uint64_t w = ((uint64_t)u << 1) | 1;
        double sum = w < (uint64_t)size ? old[w] : 0.0;           /* the voxel was taken already */
        for (int i = 0; i < count; i++)
            if ((w & masks[i]) == masks[i]) {                      /* it is filled now, together with others */
                const uint64_t s = w ^ masks[i];
                if (s < (uint64_t)size) sum += old[s];
            }
        new_[u] = sum;
    }
}
