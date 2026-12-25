/* What the hops do to a state of a group of voxels, and one step of Lanczos' way to the lowest level. Built and called by bi_levels.py.
   The voxels are cut into a low and a high half. The low states are numbered by how many charges they hold, so for one high state all low states that fit lie side by side:
   those of high state h fill the block first[h] .. first[h + 1] of a state, and begin with low state fits[h].
   Everything that happens is a sum of products of something done to the high half and something done to the low half. An entry says which high state it goes to and which it comes
   from, which table acts on the low half (-1 for none), and a size. High states whose charges sit alike, and only the seats differ, make a bunch: bunch b is high states
   bunch[b] .. bunch[b + 1] and has the entries start[b] .. start[b + 1]. Entries that come from the same high state by the same table follow each other, so the table is used once. */
#include <complex.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>

typedef double complex Z;
typedef struct { int32_t to, from, table, more; Z size; } Entry;      /* more: how many entries follow that share `from` and `table` */

/* w = H v - back * old, then w -= share * v with share = <v, w>. Gives share and the length of what is left. */
void bi_step(int bunches, const int32_t *bunch, const int64_t *start, const Entry *entries, const int64_t *first, const int32_t *fits,
             int lows, const int64_t *row, const int32_t *col, const Z *value,
             const Z *v, const Z *old, double back, Z *w, double *share, double *length, int threads)
{
    double sum = 0, left = 0;
    int64_t all = first[bunch[bunches]];
    #pragma omp parallel for schedule(dynamic, 4) num_threads(threads) reduction(+:sum)
    for (int b = 0; b < bunches; b++) {
        int64_t begin = first[bunch[b]], end = first[bunch[b + 1]], many = first[bunch[b] + 1] - begin;
        if (!many) continue;
        for (int64_t i = begin; i < end; i++) w[i] = -back * old[i];
        Z part[many];
        for (const Entry *e = entries + start[b]; e < entries + start[b + 1]; e += e->more + 1) {
            const Z *x = v + first[e->from];
            if (e->table >= 0) {
                const int64_t *r = row + (int64_t)e->table * (lows + 1) + fits[bunch[b]];
                x -= fits[e->from];
                for (int64_t i = 0; i < many; i++) {
                    Z s = 0;
                    for (int64_t j = r[i]; j < r[i + 1]; j++) s += value[j] * x[col[j]];
                    part[i] = s;
                }
                x = part;
            }
            for (int k = 0; k <= e->more; k++) {
                const Z size = e[k].size;
                Z *y = w + first[e[k].to];
                for (int64_t i = 0; i < many; i++) y[i] += size * x[i];
            }
        }
        for (int64_t i = begin; i < end; i++) sum += creal(v[i]) * creal(w[i]) + cimag(v[i]) * cimag(w[i]);
    }
    #pragma omp parallel for schedule(static) num_threads(threads) reduction(+:left)
    for (int64_t i = 0; i < all; i++) {
        w[i] -= sum * v[i];
        left += creal(w[i]) * creal(w[i]) + cimag(w[i]) * cimag(w[i]);
    }
    *share = sum;
    *length = sqrt(left);
}

void bi_shrink(int64_t size, double by, Z *w, int threads)
{
    #pragma omp parallel for schedule(static) num_threads(threads)
    for (int64_t i = 0; i < size; i++) w[i] /= by;
}
