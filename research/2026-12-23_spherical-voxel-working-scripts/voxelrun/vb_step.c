/* One block of voxels with four ports, stepped in time by the port rule of section 9ZA, with light on the contacts
   (section 9YA). Not the AVE-Core engine; it shares no line with it.

   Voxels come in two kinds, A with ports n_j and B with ports -n_j, N of each. A contact has the number of its A voxel
   and its port. Wave: w[port][spin][re, im][voxel], what comes in at that port at a whole tick.
   Park angle th[port][voxel] at half ticks, force F = -(change of th) at whole ticks, ring sums R at half ticks. */
#include <stdint.h>
typedef double real;
typedef int64_t I;

static const real NX[4] = {1, 1, -1, -1}, NY[4] = {1, -1, 1, -1}, NZ[4] = {1, -1, -1, 1};
#define R3 0.57735026918962576451

static inline void sico(real x, real *s, real *c)
{
    real q = __builtin_floor(x * 0.63661977236758134308 + 0.5);
    real r = (x - q * 1.5707963267948965580) - q * 6.123233995736766036e-17, z = r * r;
    real sn = r + r * z * (-1.66666666666666324348e-01 + z * (8.33333333332248946124e-03 + z * (-1.98412698298579493134e-04
              + z * (2.75573137070700676789e-06 + z * (-2.50507602534068634195e-08 + z * 1.58969099521155010221e-10)))));
    real cs = 1 - 0.5 * z + z * z * (4.16666666666666019037e-02 + z * (-1.38888888888741095749e-03 + z * (2.48015872894767294178e-05
              + z * (-2.75573143513906633035e-07 + z * (2.08757232129817482790e-09 + z * -1.13596475577881948265e-11)))));
    int k = (int)q & 3;
    real a = (k & 1) ? cs : sn, b = (k & 1) ? sn : cs;
    *s = (k & 2) ? -a : a;
    *c = ((k + 1) & 2) ? -b : b;
}

/* what a voxel answers: out_j = e^{-i mu} A - e^{i mu} (n_j.s) B + e^{i del} (w_j - A - (n_j.s) B); t = cos, sin of mu and del */
static void answer(I N, const real *restrict w, real *restrict o, const real *t)
{
    const real mr = t[0], mi = -t[1], pr = t[0], pi = t[1], dr = t[2], di = t[3];
    const real ar = mr - dr, ai = mi - di, br = pr + dr, bi = pi + di;
#pragma omp parallel for simd schedule(static)
    for (I i = 0; i < N; i++) {
        real A[4] = {0, 0, 0, 0}, B[4] = {0, 0, 0, 0}, v[4][4];
        for (int j = 0; j < 4; j++) {
            for (int q = 0; q < 4; q++) { v[j][q] = w[(4 * j + q) * N + i]; A[q] += 0.25 * v[j][q]; }
            /* (n.s) (u, d) = (z u + (x - i y) d, (x + i y) u - z d) */
            B[0] += 0.25 * R3 * (NZ[j] * v[j][0] + NX[j] * v[j][2] + NY[j] * v[j][3]);
            B[1] += 0.25 * R3 * (NZ[j] * v[j][1] + NX[j] * v[j][3] - NY[j] * v[j][2]);
            B[2] += 0.25 * R3 * (NX[j] * v[j][0] - NY[j] * v[j][1] - NZ[j] * v[j][2]);
            B[3] += 0.25 * R3 * (NX[j] * v[j][1] + NY[j] * v[j][0] - NZ[j] * v[j][3]);
        }
        for (int j = 0; j < 4; j++) {
            real n0 = R3 * (NZ[j] * B[0] + NX[j] * B[2] + NY[j] * B[3]), n1 = R3 * (NZ[j] * B[1] + NX[j] * B[3] - NY[j] * B[2]);
            real n2 = R3 * (NX[j] * B[0] - NY[j] * B[1] - NZ[j] * B[2]), n3 = R3 * (NX[j] * B[1] + NY[j] * B[0] - NZ[j] * B[3]);
            o[(4 * j + 0) * N + i] = dr * v[j][0] - di * v[j][1] + ar * A[0] - ai * A[1] - br * n0 + bi * n1;
            o[(4 * j + 1) * N + i] = dr * v[j][1] + di * v[j][0] + ar * A[1] + ai * A[0] - br * n1 - bi * n0;
            o[(4 * j + 2) * N + i] = dr * v[j][2] - di * v[j][3] + ar * A[2] - ai * A[3] - br * n2 + bi * n3;
            o[(4 * j + 3) * N + i] = dr * v[j][3] + di * v[j][2] + ar * A[3] + ai * A[2] - br * n3 - bi * n2;
        }
    }
}

/* one tick of the electron: every voxel answers, then what leaves crosses its contact and takes that contact's Park angle.
   nb[port][A voxel] = the B voxel there. J = strength that crossed from A to B less what crossed back. sj = its sum for each port. */
void electron(I N, const int32_t *restrict nb, const real *a, const real *b, real *restrict a2, real *restrict b2, real *restrict oa, real *restrict ob,
              const real *th1, const real *th2, const real *even, const real *t, real *restrict J, real *sj)
{
    answer(N, a, oa, t);
    answer(N, b, ob, t);
    for (int j = 0; j < 4; j++) {
        real s = 0;
        const int32_t *restrict n = nb + j * N;
        const real *x = oa + 4 * j * N, *y = ob + 4 * j * N;
        real *restrict p = a2 + 4 * j * N, *restrict q = b2 + 4 * j * N;
#pragma omp parallel for schedule(static) reduction(+ : s)
        for (I i = 0; i < N; i++) {
            I m = n[i];
            real sn, cs, up = 0, dn = 0;
            sico(th1[j * N + i] + th2[j * N + i] + even[j], &sn, &cs);
            for (int k = 0; k < 4; k += 2) {
                real xr = x[k * N + i], xi = x[(k + 1) * N + i], yr = y[k * N + m], yi = y[(k + 1) * N + m];
                q[k * N + m] = cs * xr - sn * xi;
                q[(k + 1) * N + m] = cs * xi + sn * xr;
                p[k * N + i] = cs * yr + sn * yi;
                p[(k + 1) * N + i] = cs * yi - sn * yr;
                up += xr * xr + xi * xi;
                dn += yr * yr + yi * yi;
            }
            J[j * N + i] = up - dn;
            s += up - dn;
        }
        sj[j] = s;
    }
}

/* one tick of light. sh[4 u + v][A voxel r] = the A voxel at r + n_u - n_v. The four rings that start at an A voxel leave out one port each.
   res: sum of new F^2; sum of new R times old R; sum of J times the mean of old and new F */
void light(I N, const int32_t *restrict sh, real *restrict th, real *restrict F, real *restrict R, const real *restrict J, real kr, real g, real *res)
{
    static const int P[4][3] = {{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}};
    real rr = 0, ff = 0, jf = 0;
#pragma omp parallel for collapse(1) schedule(static, 1) reduction(+ : rr)
    for (int m = 0; m < 4; m++) {
        const int p = P[m][0], q = P[m][1], s = P[m][2];
        const real *tp = th + p * N, *tq = th + q * N, *ts = th + s * N;
        const int32_t *i1 = sh + (4 * p + q) * N, *i2 = sh + (4 * s + q) * N;
        real *r = R + m * N;
        for (I i = 0; i < N; i++) {
            real v = tp[i] - ts[i] + ts[i1[i]] - tq[i1[i]] + tq[i2[i]] - tp[i2[i]];
            rr += v * r[i];
            r[i] = v;
        }
    }
#pragma omp parallel for schedule(static, 1) reduction(+ : ff, jf)
    for (int j = 0; j < 4; j++) {
        real *f = F + j * N, *tj = th + j * N;
        const real *cj = J + j * N;
        const real *Rm[3]; const int32_t *up[3], *dn[3];                      /* j's two places in each of its three rings: + at up, - at dn (0: at r itself) */
        int c = 0;
        for (int m = 0; m < 4; m++) {
            if (m == j) continue;
            const int p = P[m][0], q = P[m][1], s = P[m][2];
            Rm[c] = R + m * N;
            if (j == p) { up[c] = 0; dn[c] = sh + (4 * q + s) * N; }
            if (j == q) { up[c] = sh + (4 * q + s) * N; dn[c] = sh + (4 * q + p) * N; }
            if (j == s) { up[c] = sh + (4 * q + p) * N; dn[c] = 0; }
            c++;
        }
        for (I i = 0; i < N; i++) {
            real k = 0, old = f[i];
            for (c = 0; c < 3; c++) k += Rm[c][up[c] ? up[c][i] : i] - Rm[c][dn[c] ? dn[c][i] : i];
            f[i] = old + kr * k - g * cj[i];
            tj[i] -= f[i];
            ff += f[i] * f[i];
            jf += 0.5 * cj[i] * (old + f[i]);
        }
    }
    res[0] = ff; res[1] = rr; res[2] = jf;
}

/* sum of conj(x) y over a whole wave */
void overlap(I N, const real *x, const real *y, real *res)
{
    real re = 0, im = 0;
#pragma omp parallel for schedule(static) reduction(+ : re, im)
    for (I h = 0; h < 8; h++) {
        const real *xr = x + 2 * h * N, *xi = xr + N, *yr = y + 2 * h * N, *yi = yr + N;
        real a = 0, b = 0;
#pragma omp simd reduction(+ : a, b)
        for (I i = 0; i < N; i++) { a += xr[i] * yr[i] + xi[i] * yi[i]; b += xr[i] * yi[i] - xi[i] * yr[i]; }
        re += a; im += b;
    }
    res[0] = re; res[1] = im;
}

/* charge on each voxel, and the shares in step at the four ports (A) and following them (B) */
void shares(I N, const real *restrict w, real *restrict n, real *res)
{
    real t = 0, a = 0, b = 0;
#pragma omp parallel for simd schedule(static) reduction(+ : t, a, b)
    for (I i = 0; i < N; i++) {
        real A[4] = {0, 0, 0, 0}, B[4] = {0, 0, 0, 0}, s = 0;
        for (int j = 0; j < 4; j++) {
            real v0 = w[(4 * j) * N + i], v1 = w[(4 * j + 1) * N + i], v2 = w[(4 * j + 2) * N + i], v3 = w[(4 * j + 3) * N + i];
            s += v0 * v0 + v1 * v1 + v2 * v2 + v3 * v3;
            A[0] += v0; A[1] += v1; A[2] += v2; A[3] += v3;
            B[0] += NZ[j] * v0 + NX[j] * v2 + NY[j] * v3; B[1] += NZ[j] * v1 + NX[j] * v3 - NY[j] * v2;
            B[2] += NX[j] * v0 - NY[j] * v1 - NZ[j] * v2; B[3] += NX[j] * v1 + NY[j] * v0 - NZ[j] * v3;
        }
        n[i] = s; t += s;
        a += 0.25 * (A[0] * A[0] + A[1] * A[1] + A[2] * A[2] + A[3] * A[3]);
        b += 0.25 / 3 * (B[0] * B[0] + B[1] * B[1] + B[2] * B[2] + B[3] * B[3]);
    }
    res[0] = t; res[1] = a; res[2] = b;
}
