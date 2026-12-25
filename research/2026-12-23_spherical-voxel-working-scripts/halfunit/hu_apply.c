/* y += (K x) V^T for a sparse K given by rows and a small matrix V: x has D numbers for each state of the charges, one for each way the pointer can stand. */
#include <complex.h>
#include <stdint.h>

void hu_apply(int64_t rows, const int32_t *start, const int32_t *column, const double *size, int D, const double *V, const double *x, double *y)
{
    for (int64_t r = 0; r < rows; r++) {
        double sum[16] = {0};
        for (int32_t j = start[r]; j < start[r + 1]; j++) {
            const double a = size[2 * j], b = size[2 * j + 1], *from = x + 2 * (int64_t)D * column[j];
            for (int d = 0; d < D; d++) {
                sum[2 * d] += a * from[2 * d] - b * from[2 * d + 1];
                sum[2 * d + 1] += a * from[2 * d + 1] + b * from[2 * d];
            }
        }
        double *to = y + 2 * D * r;
        for (int c = 0; c < D; c++)
            for (int d = 0; d < D; d++) {
                const double a = V[2 * (c * D + d)], b = V[2 * (c * D + d) + 1];
                to[2 * c] += a * sum[2 * d] - b * sum[2 * d + 1];
                to[2 * c + 1] += a * sum[2 * d + 1] + b * sum[2 * d];
            }
    }
}

/* One contact on a net on which every voxel has a pointer. The row says how the charges sit after the hop. A charge goes to voxel a and leaves voxel b, or, with `back`, the other way.
   The voxel it comes to moves its pointer by the move that belongs to its count before, the voxel it leaves undoes the one that belongs to its count after. `ways` numbers belong to
   each way the charges sit; the pointer of a voxel changes them in steps of step_a or step_b. */
#include <stdlib.h>
#include <string.h>

static void turn(int D, int64_t step, int64_t ways, const double *V, int undo, const double *in, double *out)
{
    memset(out, 0, 2 * ways * sizeof(double));
    for (int64_t outer = 0; outer < ways; outer += D * step)
        for (int c = 0; c < D; c++)
            for (int d = 0; d < D; d++) {
                const double *v = V + 2 * (undo ? d * D + c : c * D + d), a = v[0], b = undo ? -v[1] : v[1];
                const double *from = in + 2 * (outer + d * step);
                double *to = out + 2 * (outer + c * step);
                if (a != 0.0 || b != 0.0)
                    for (int64_t i = 0; i < step; i++) {
                        to[2 * i] += a * from[2 * i] - b * from[2 * i + 1];
                        to[2 * i + 1] += a * from[2 * i + 1] + b * from[2 * i];
                    }
            }
}

void hu_hop(int64_t rows, const int32_t *start, const int32_t *column, const double *size, int D, int64_t step_a, int64_t step_b, int64_t ways, int back,
            const int32_t *count_a, const int32_t *count_b, const double *moves_a, const double *moves_b, const double *x, double *y)
{
    #pragma omp parallel
    {
        double *one = malloc(2 * ways * sizeof(double)), *two = malloc(2 * ways * sizeof(double));
        #pragma omp for schedule(static)
        for (int64_t r = 0; r < rows; r++) {
            if (start[r] == start[r + 1])
                continue;
            memset(one, 0, 2 * ways * sizeof(double));
            for (int32_t j = start[r]; j < start[r + 1]; j++) {
                const double a = size[2 * j], b = size[2 * j + 1], *from = x + 2 * ways * column[j];
                for (int64_t i = 0; i < ways; i++) {
                    one[2 * i] += a * from[2 * i] - b * from[2 * i + 1];
                    one[2 * i + 1] += a * from[2 * i + 1] + b * from[2 * i];
                }
            }
            const int on_a = back ? count_a[r] : count_a[r] - 1, on_b = back ? count_b[r] - 1 : count_b[r];
            turn(D, step_a, ways, moves_a + 2 * D * D * on_a, back, one, two);
            turn(D, step_b, ways, moves_b + 2 * D * D * on_b, !back, two, one);
            double *to = y + 2 * ways * r;
            for (int64_t i = 0; i < 2 * ways; i++)
                to[i] += one[i];
        }
        free(one);
        free(two);
    }
}
