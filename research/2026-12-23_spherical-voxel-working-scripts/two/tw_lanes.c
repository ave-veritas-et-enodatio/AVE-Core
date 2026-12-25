/* Each voxel of the four-port net joins its ports two by two, which it can do in three ways. Lines then run through the whole block: two through every voxel,
   one along every contact. How many of the lines can close after six voxels? Slow cooling over all voxels of a repeating block with L cells a side.
   A line that only wraps round the block does not count: its steps have to add up to nought.

   gcc -O2 -o /tmp/tw_lanes tw_lanes.c -lm
   /tmp/tw_lanes L seed sweeps [file for the pattern, one number for each voxel]

   Way 0 joins ports 0 with 1 and 2 with 3, way 1 joins 0 with 2 and 1 with 3, way 2 joins 0 with 3 and 1 with 2.
   Voxel 2*((x*L+y)*L+z)+k is that of kind k in the cell (x, y, z), as in tw_two.py. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define MOST 200000

static const int partner[3][4] = {{1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}};
static const int step[4][3] = {{0, 0, 0}, {1, 0, 0}, {0, 1, 0}, {0, 0, 1}};   /* cells between the two voxels at a contact, from the first kind to the second */
static int L, N, neighbor[MOST][4], way[MOST];
static unsigned long long seed;

static double chance(void) {
    seed ^= seed << 13;
    seed ^= seed >> 7;
    seed ^= seed << 17;
    return (seed >> 11) / 9007199254740992.0;
}

static int voxel(int kind, int x, int y, int z) {
    x = (x + L) % L;
    y = (y + L) % L;
    z = (z + L) % L;
    return 2 * ((x * L + y) * L + z) + kind;
}

/* Does the line that leaves voxel v by this port come back to it after six voxels, by the port joined to this one? */
static int closes(int v, int port) {
    int here = v, out = port, moved[3] = {0, 0, 0};
    for (int i = 0; i < 6; i++) {
        int sign = here & 1 ? -1 : 1;
        for (int m = 0; m < 3; m++) moved[m] += sign * step[out][m];
        here = neighbor[here][out];
        out = partner[way[here]][out];
        if (here == v && !moved[0] && !moved[1] && !moved[2]) return i == 5 && out == port;
    }
    return 0;
}

/* How many of the two lines through a voxel close after six. */
static int closed_through(int v) {
    int second = partner[way[v]][0] == 1 ? 2 : 1;
    return closes(v, 0) + closes(v, second);
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    L = atoi(argv[1]);
    seed = 88172645463325252ULL + 1234567ULL * atoi(argv[2]);
    int sweeps = atoi(argv[3]);
    N = 2 * L * L * L;
    if (N > MOST) return 1;
    for (int i = 0; i < 20; i++) chance();
    for (int x = 0; x < L; x++)
        for (int y = 0; y < L; y++)
            for (int z = 0; z < L; z++)
                for (int k = 0; k < 4; k++) {
                    neighbor[voxel(0, x, y, z)][k] = voxel(1, x + step[k][0], y + step[k][1], z + step[k][2]);
                    neighbor[voxel(1, x, y, z)][k] = voxel(0, x - step[k][0], y - step[k][1], z - step[k][2]);
                }
    for (int v = 0; v < N; v++) way[v] = (int)(3 * chance());
    for (int t = 0; t < sweeps; t++) {
        double heat = 0.9 * pow(0.12 / 0.9, (double)t / sweeps);
        for (int i = 0; i < N; i++) {
            int v = (int)(N * chance()), old = way[v], before = closed_through(v);
            way[v] = (old + 1 + (int)(2 * chance())) % 3;
            int now = closed_through(v);
            if (now < before && chance() >= exp((now - before) / heat)) way[v] = old;
        }
    }
    int sum = 0;
    for (int v = 0; v < N; v++) sum += closed_through(v);
    printf("%d cells a side, %d voxels, %d rings of six: %d lines close after six, %.6f of the rings\n", L, N, 2 * N, sum / 6, sum / 6 / (2.0 * N));
    if (argc > 4) {
        FILE *f = fopen(argv[4], "w");
        for (int v = 0; v < N; v++) fprintf(f, "%d ", way[v]);
        fclose(f);
    }
    return 0;
}
