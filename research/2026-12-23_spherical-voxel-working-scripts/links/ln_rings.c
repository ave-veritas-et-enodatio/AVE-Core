/* Lines Q835 to Q837 (section 9HD): every closed line of n contacts on the four-port net that does not meet itself, through one place and up to its direction.
   Places are those of the atoms in diamond, in quarters of a repeat. A step from an even place is one of the four port directions, from an odd place its opposite.
   Usage: ln_rings n   prints one line of port numbers for each closed line, started at the origin with the smallest place code first, so each line comes up once per repeat. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const int T[4][3] = {{1,1,1},{1,-1,-1},{-1,1,-1},{-1,-1,1}};
#define R 24
#define W (2*R+1)
static unsigned char seen[W][W][W];
static int n, p[64][3], port[64];
static long found = 0;
static int start_even;
static int iabs(int a) { return a < 0 ? -a : a; }
static int less0(const int *a) { /* place a comes before the start in the order x, y, z */
    if (a[0]) return a[0] < 0;
    if (a[1]) return a[1] < 0;
    return a[2] < 0;
}
static void go(int k) {
    int s = ((k & 1) == 0) == start_even ? 1 : -1;
    for (int t = 0; t < 4; t++) {
        if (k && t == port[k-1]) continue;                 /* no step straight back */
        int q[3];
        for (int i = 0; i < 3; i++) q[i] = p[k][i] + s * T[t][i];
        port[k] = t;
        if (k == n - 1) {
            if (!q[0] && !q[1] && !q[2] && t != port[0] && port[0] < t) {   /* closed; each line once and not once for each direction */
                for (int i = 0; i < n; i++) putchar('0' + port[i]);
                putchar('\n');
                found++;
            }
            continue;
        }
        if (less0(q)) continue;                            /* the start is the first place of the line in this order */
        int left = n - k - 1;
        if (iabs(q[0]) > left || iabs(q[1]) > left || iabs(q[2]) > left) continue;
        if (seen[q[0]+R][q[1]+R][q[2]+R]) continue;
        seen[q[0]+R][q[1]+R][q[2]+R] = 1;
        memcpy(p[k+1], q, sizeof q);
        go(k + 1);
        seen[q[0]+R][q[1]+R][q[2]+R] = 0;
    }
}
int main(int c, char **v) {
    n = atoi(v[1]);
    seen[R][R][R] = 1;
    for (start_even = 1; start_even >= 0; start_even--) {
        if (start_even == 0) printf("odd\n");
        go(0);
    }
    fprintf(stderr, "%d contacts: %ld closed lines in one repeat of two voxels\n", n, found);
    return 0;
}
