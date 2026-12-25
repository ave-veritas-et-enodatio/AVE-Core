/* The layer product of fp_five.py for six voxels a layer, with nodes. Strands that the flow does not tell apart are used to save work.
   Usage: fp_six <n> <flow: four numbers> <weights, by commas> <four lists of 2n contact numbers, from fp_layers.carry, joined by commas>
   Prints one line for each weight: the weight and the largest factor for each layer.
   Compile: gcc -O3 -march=native -fopenmp -o /tmp/fp_six fp_six.c -lm                                                                          */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int n, nflows, flow_of[64][4], pair_id[9][9], npairs[64], pairs[64][9][2], order[4][16];
static int up[9][4];

static void reduce(int *f) { int m = f[0]; for (int i = 1; i < 4; i++) if (f[i] < m) m = f[i]; for (int i = 0; i < 4; i++) f[i] -= m; }   /* up to whole nodes */
static int name(const int *f) {
    for (int k = 0; k < nflows; k++) if (!memcmp(flow_of[k], f, sizeof(int) * 4)) return k;
    memcpy(flow_of[nflows], f, sizeof(int) * 4); return nflows++;
}

/* sets of flows of n voxels, cut into a first and a second half; a set is found by start[first half] + rank[second half] */
static int h1, h2, size1, size2, *rank2;
static long *start1, total;
static int *sum1, *sum2, nsums, sums[4096][4], goal[4096], *list2, first_of[4097];
static int sum_name(const int *f) {
    for (int k = 0; k < nsums; k++) if (!memcmp(sums[k], f, sizeof(int) * 4)) return k;
    memcpy(sums[nsums], f, sizeof(int) * 4); return nsums++;
}
static int half_sum(int key, int h) {
    int f[4] = {0, 0, 0, 0};
    for (int j = 0; j < h; j++) { for (int i = 0; i < 4; i++) f[i] += flow_of[key % nflows][i]; key /= nflows; }
    reduce(f); return sum_name(f);
}

int main(int argc, char **argv) {
    n = atoi(argv[1]);
    int want[4]; for (int i = 0; i < 4; i++) want[i] = atoi(argv[2 + i]);
    reduce(want);
    char *weights = argv[6], *s = strtok(strdup(argv[7]), ",");
    for (int k = 0; k < 4; k++) for (int c = 0; c < 2 * n; c++) { order[k][c] = atoi(s); s = strtok(NULL, ","); }
    for (int i = 0; i < 4; i++) { up[1 + i][i] = 1; up[5 + i][i] = -1; }
    for (int a = 0; a < 9; a++) for (int b = 0; b < 9; b++) {
        int f[4]; for (int i = 0; i < 4; i++) f[i] = up[a][i] + up[b][i];
        reduce(f); int k = name(f); pair_id[a][b] = k; pairs[k][npairs[k]][0] = a; pairs[k][npairs[k]++][1] = b;
    }
    h1 = n / 2; h2 = n - h1; size1 = size2 = 1;
    for (int j = 0; j < h1; j++) size1 *= nflows;
    for (int j = 0; j < h2; j++) size2 *= nflows;
    sum1 = malloc(sizeof(int) * size1); sum2 = malloc(sizeof(int) * size2); rank2 = malloc(sizeof(int) * size2); list2 = malloc(sizeof(int) * size2); start1 = malloc(sizeof(long) * (size1 + 1));
    for (int k = 0; k < size1; k++) sum1[k] = half_sum(k, h1);
    for (int k = 0; k < size2; k++) sum2[k] = half_sum(k, h2);
    int before = nsums, *count = calloc(4096, sizeof(int));
    for (int k = 0; k < size2; k++) rank2[k] = count[sum2[k]]++;
    first_of[0] = 0; for (int k = 0; k < before; k++) first_of[k + 1] = first_of[k] + count[k];
    for (int k = 0; k < size2; k++) list2[first_of[sum2[k]] + rank2[k]] = k;
    for (int k = 0; k < before; k++) { int f[4]; for (int i = 0; i < 4; i++) f[i] = want[i] - sums[k][i]; reduce(f); goal[k] = -1; for (int q = 0; q < before; q++) if (!memcmp(sums[q], f, sizeof f)) goal[k] = q; }
    total = 0;
    for (int k = 0; k < size1; k++) { start1[k] = total; int g = goal[sum1[k]]; if (g >= 0) total += count[g]; }
    start1[size1] = total;

    /* changes of the strands' names, and of all directions, that leave the wanted flow as it is */
    int act[48][64], nact = 0;
    for (int p = 0; p < 256; p++) {
        int q[4] = {p & 3, p >> 2 & 3, p >> 4 & 3, p >> 6 & 3};
        if (q[0] == q[1] || q[0] == q[2] || q[0] == q[3] || q[1] == q[2] || q[1] == q[3] || q[2] == q[3]) continue;
        for (int sign = 1; sign >= -1; sign -= 2) {
            int f[4]; for (int i = 0; i < 4; i++) f[i] = sign * want[q[i]];
            reduce(f); if (memcmp(f, want, sizeof f)) continue;
            for (int k = 0; k < nflows; k++) { int g[4]; for (int i = 0; i < 4; i++) g[i] = sign * flow_of[k][q[i]]; reduce(g); act[nact][k] = name(g); }
            nact++;
        }
    }
    int pow1[8] = {1}, pow2[8] = {1};
    for (int j = 1; j < 8; j++) { pow1[j] = pow1[j - 1] * nflows; pow2[j] = pow2[j - 1] * nflows; }
    int *rep = malloc(sizeof(int) * total); long distinct = 0; int *mine = malloc(sizeof(int) * total); int (*sets)[8] = malloc(sizeof(int[8]) * total);
#pragma omp parallel for schedule(dynamic, 64)
    for (int k = 0; k < size1; k++) for (long at = start1[k]; at < start1[k + 1]; at++) {
        int other = list2[first_of[goal[sum1[k]]] + (int)(at - start1[k])], c[8], a = k, b = other;
        for (int j = 0; j < h1; j++) { c[j] = a % nflows; a /= nflows; }
        for (int j = 0; j < h2; j++) { c[h1 + j] = b % nflows; b /= nflows; }
        memcpy(sets[at], c, sizeof c);
        long best = at;
        for (int g = 0; g < nact; g++) {
            int x = 0, y = 0; for (int j = 0; j < h1; j++) x += act[g][c[j]] * pow1[j];
            for (int j = 0; j < h2; j++) y += act[g][c[h1 + j]] * pow2[j];
            long there = start1[x] + rank2[y]; if (there < best) best = there;
        }
        rep[at] = (int)best;
    }
    for (long at = 0; at < total; at++) if (rep[at] == at) mine[distinct++] = (int)at;
    fprintf(stderr, "%d flows of a voxel, %ld sets, %ld distinct, %d changes of names\n", nflows, total, distinct, nact);

    double *v = malloc(sizeof(double) * total), *w = malloc(sizeof(double) * total);
    for (long at = 0; at < total; at++) v[at] = 1;
    for (char *t = strtok(strdup(weights), ","); t; t = strtok(NULL, ",")) {
        double x = atof(t), px[17], old = 0, grown = 0; px[0] = 1; for (int j = 1; j < 17; j++) px[j] = px[j - 1] * x;
        int rounds;
        for (rounds = 0; rounds < 60; rounds++) {
            grown = 1;
            for (int k = 0; k < 4; k++) {
                const int *o = order[k];
#pragma omp parallel for schedule(dynamic, 256)
                for (long d = 0; d < distinct; d++) {
                    int *c = sets[mine[d]], at[8] = {0}, st[16]; double sum = 0; int taken = 0, w_ = 0;
                    /* every way to fill the contacts that gives each voxel above its flow */
                    for (int j = 0; j < n; j++) { st[o[2 * j]] = pairs[c[j]][0][0]; st[o[2 * j + 1]] = pairs[c[j]][0][1]; }
                    for (;;) {
                        taken = 0; for (int j = 0; j < 2 * n; j++) taken += st[j] > 0;
                        int a = 0, b = 0;
                        for (int j = 0; j < h1; j++) a += pair_id[st[2 * j]][st[2 * j + 1]] * pow1[j];
                        for (int j = 0; j < h2; j++) b += pair_id[st[2 * (h1 + j)]][st[2 * (h1 + j) + 1]] * pow2[j];
                        sum += px[taken] * v[start1[a] + rank2[b]];
                        for (w_ = 0; w_ < n; w_++) {
                            if (++at[w_] == npairs[c[w_]]) at[w_] = 0;
                            st[o[2 * w_]] = pairs[c[w_]][at[w_]][0]; st[o[2 * w_ + 1]] = pairs[c[w_]][at[w_]][1];
                            if (at[w_]) break;
                        }
                        if (w_ == n) break;
                    }
                    w[mine[d]] = sum;
                }
                double norm = 0;
#pragma omp parallel for reduction(+ : norm)
                for (long q = 0; q < total; q++) { double r = w[rep[q]]; norm += r * r; }
                norm = sqrt(norm); grown *= norm;
#pragma omp parallel for
                for (long q = 0; q < total; q++) v[q] = w[rep[q]] / norm;
            }
            if (fabs(grown / old - 1) < 1e-10) break;
            old = grown;
        }
        printf("%s %.12f\n", t, pow(grown, .25)); fflush(stdout);
        fprintf(stderr, "x %s factor %.12f rounds %d\n", t, pow(grown, .25), rounds + 1);
    }
    return 0;
}
