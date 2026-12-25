/* One small block of voxels without a pattern, stepped in time by the port rule of section 9ZA, with light on the walls.
   Not the AVE-Core engine; it shares no line with it.

   A voxel is a bubble of foam: all that lies nearer to its middle than to any other. A wall lies between two voxels a and b,
   a seam runs where three meet. Each side of a wall is a port: in[port] = (spin up re, im, spin down re, im), what comes in there
   at a whole tick, already times the root of its share. Park angle th[wall] (from a to b), force F = -(change of th), ring sums
   R[seam] = th[ab] + th[bc] - th[ac]. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
typedef double real;
typedef int64_t I;
typedef int32_t K;

/* middles thrown at random into a box that closes on itself, none nearer than dmin to another. Returns how many came to lie */
I throw_in(I n, const real *L, real dmin, uint64_t s, real *x, I most)
{
    I m[3], got = 0;
    for (int d = 0; d < 3; d++) m[d] = (I)ceil(L[d] / (dmin / 1.7320508075688772));
    K *at = malloc(sizeof(K) * m[0] * m[1] * m[2]);
    for (I i = 0; i < m[0] * m[1] * m[2]; i++) at[i] = -1;
    for (I t = 0; t < most && got < n; t++) {
        real p[3]; I c[3];
        for (int d = 0; d < 3; d++) {
            s ^= s >> 12; s ^= s << 25; s ^= s >> 27;
            p[d] = (real)((s * 2685821657736338717ULL) >> 11) / 9007199254740992.0 * L[d];
            c[d] = (I)(p[d] / L[d] * m[d]);
            if (c[d] >= m[d]) c[d] = m[d] - 1;
        }
        int ok = 1;
        for (I i = -2; i <= 2 && ok; i++) for (I j = -2; j <= 2 && ok; j++) for (I k = -2; k <= 2; k++) {
            I q = ((c[0] + i + m[0]) % m[0]) * m[1] * m[2] + ((c[1] + j + m[1]) % m[1]) * m[2] + (c[2] + k + m[2]) % m[2];
            if (at[q] < 0) continue;
            real r2 = 0;
            for (int d = 0; d < 3; d++) { real u = p[d] - x[3 * at[q] + d]; u -= L[d] * rint(u / L[d]); r2 += u * u; }
            if (r2 < dmin * dmin) { ok = 0; break; }
        }
        if (!ok) continue;
        at[c[0] * m[1] * m[2] + c[1] * m[2] + c[2]] = (K)got;
        for (int d = 0; d < 3; d++) x[3 * got + d] = p[d];
        got++;
    }
    free(at);
    return got;
}

/* cos and sin of the whole Park angle of each wall: the electron's own field, the flash, and the push (even[3] . way from a to b) */
void park(I W, const real *restrict t1, const real *restrict t2, const real *restrict way, const real *even, real *restrict cs, real *restrict sn)
{
#pragma omp parallel for schedule(static)
    for (I w = 0; w < W; w++) {
        real x = t1[w] + (t2 ? t2[w] : 0) + even[0] * way[3 * w] + even[1] * way[3 * w + 1] + even[2] * way[3 * w + 2];
        cs[w] = cos(x); sn[w] = sin(x);
    }
}

/* one tick of the electron. Each voxel weighs what comes in at its walls by their areas, answers, and what leaves crosses its wall:
   out = e^{-i mu} c A - e^{i mu} c (n.s) B + e^{i del} (in - c A - c (n.s) B), c = root(area / the voxel's whole surface) */
void electron(I N, const I *restrict ptr, const K *restrict wl, const int8_t *restrict sd, const K *restrict tw, const real *restrict rA, const real *restrict nv, const real *restrict rS,
              const real *restrict in, real *restrict in2, const real *restrict cs, const real *restrict sn, const real *t, real *restrict p)
{
    const real qr = t[2], qi = t[3], ar = t[0] - qr, ai = -t[1] - qi, br = t[0] + qr, bi = t[1] + qi;
#pragma omp parallel for schedule(static)
    for (I i = 0; i < N; i++) {
        real A[4] = {0, 0, 0, 0}, B[4] = {0, 0, 0, 0};
        for (I h = ptr[i]; h < ptr[i + 1]; h++) {
            const K w = wl[h];
            const real c = rA[w] * rS[i], s = c * sd[h], x = s * nv[3 * w], y = s * nv[3 * w + 1], z = s * nv[3 * w + 2], *v = in + 4 * h;
            for (int q = 0; q < 4; q++) A[q] += c * v[q];
            B[0] += z * v[0] + x * v[2] + y * v[3]; B[1] += z * v[1] + x * v[3] - y * v[2];
            B[2] += x * v[0] - y * v[1] - z * v[2]; B[3] += x * v[1] + y * v[0] - z * v[3];
        }
        const real a0 = ar * A[0] - ai * A[1], a1 = ar * A[1] + ai * A[0], a2 = ar * A[2] - ai * A[3], a3 = ar * A[3] + ai * A[2];
        const real b0 = br * B[0] - bi * B[1], b1 = br * B[1] + bi * B[0], b2 = br * B[2] - bi * B[3], b3 = br * B[3] + bi * B[2];
        for (I h = ptr[i]; h < ptr[i + 1]; h++) {
            const K w = wl[h];
            const real c = rA[w] * rS[i], s = c * sd[h], x = s * nv[3 * w], y = s * nv[3 * w + 1], z = s * nv[3 * w + 2], *v = in + 4 * h;
            const real o0 = qr * v[0] - qi * v[1] + c * a0 - (z * b0 + x * b2 + y * b3), o1 = qr * v[1] + qi * v[0] + c * a1 - (z * b1 + x * b3 - y * b2);
            const real o2 = qr * v[2] - qi * v[3] + c * a2 - (x * b0 - y * b1 - z * b2), o3 = qr * v[3] + qi * v[2] + c * a3 - (x * b1 + y * b0 - z * b3);
            const real C = cs[w], S = sd[h] * sn[w];
            real *u = in2 + 4 * (I)tw[h];
            p[h] = o0 * o0 + o1 * o1 + o2 * o2 + o3 * o3;
            u[0] = C * o0 - S * o1; u[1] = C * o1 + S * o0; u[2] = C * o2 - S * o3; u[3] = C * o3 + S * o2;
        }
    }
}

/* what crossed each wall from a to b less what crossed back, and its sum times the way */
void crossed(I W, const K *restrict ha, const K *restrict hb, const real *restrict p, const real *restrict way, real *restrict J, real *res)
{
    real x = 0, y = 0, z = 0;
#pragma omp parallel for schedule(static) reduction(+ : x, y, z)
    for (I w = 0; w < W; w++) { real j = p[ha[w]] - p[hb[w]]; J[w] = j; x += j * way[3 * w]; y += j * way[3 * w + 1]; z += j * way[3 * w + 2]; }
    res[0] = x; res[1] = y; res[2] = z;
}

/* one short step h of light: ring sums from th, then F, then th. cw = 1/capacitor, is = 1/coil (with c^2 in it).
   res: sum F^2/cw new; sum is R_old R_new; sum J (F_old + F_new)/2 */
void light(I W, I S, const K *restrict sw, const real *restrict is, const I *restrict wp, const K *restrict ws, const int8_t *restrict wg, const real *restrict cw,
           real *restrict th, real *restrict F, real *restrict R, const real *restrict J, real h, real g, real *res)
{
    real rr = 0, ff = 0, jf = 0;
#pragma omp parallel for schedule(static) reduction(+ : rr)
    for (I s = 0; s < S; s++) { real v = th[sw[3 * s]] + th[sw[3 * s + 1]] - th[sw[3 * s + 2]]; rr += is[s] * v * R[s]; R[s] = v; }
#pragma omp parallel for schedule(static) reduction(+ : ff, jf)
    for (I w = 0; w < W; w++) {
        real k = 0, old = F[w];
        for (I m = wp[w]; m < wp[w + 1]; m++) k += wg[m] * is[ws[m]] * R[ws[m]];
        real f = old + cw[w] * (h * k - (J ? g * J[w] : 0));
        F[w] = f; th[w] -= h * f;
        ff += f * f / cw[w];
        if (J) jf += 0.5 * J[w] * (old + f);
    }
    res[0] = ff; res[1] = rr; res[2] = jf;
}

void rings(I S, const K *restrict sw, const real *restrict th, real *restrict R)
{
#pragma omp parallel for schedule(static)
    for (I s = 0; s < S; s++) R[s] = th[sw[3 * s]] + th[sw[3 * s + 1]] - th[sw[3 * s + 2]];
}

/* y = K' (1/coil) K x : what light's springs pull with */
void springs(I W, I S, const K *restrict sw, const real *restrict is, const I *restrict wp, const K *restrict ws, const int8_t *restrict wg, const real *restrict x, real *restrict y, real *restrict R)
{
    rings(S, sw, x, R);
#pragma omp parallel for schedule(static)
    for (I w = 0; w < W; w++) { real k = 0; for (I m = wp[w]; m < wp[w + 1]; m++) k += wg[m] * is[ws[m]] * R[ws[m]]; y[w] = k; }
}

/* out of each voxel: sum over its walls of +-D */
void out_of(I N, const I *restrict ptr, const K *restrict wl, const int8_t *restrict sd, const real *restrict D, real *restrict o)
{
#pragma omp parallel for schedule(static)
    for (I i = 0; i < N; i++) { real k = 0; for (I h = ptr[i]; h < ptr[i + 1]; h++) k += sd[h] * D[wl[h]]; o[i] = k; }
}

void overlap(I n, const real *restrict x, const real *restrict y, real *res)
{
    real re = 0, im = 0;
#pragma omp parallel for simd schedule(static) reduction(+ : re, im)
    for (I i = 0; i < n; i++) { re += x[2 * i] * y[2 * i] + x[2 * i + 1] * y[2 * i + 1]; im += x[2 * i] * y[2 * i + 1] - x[2 * i + 1] * y[2 * i]; }
    res[0] = re; res[1] = im;
}

/* charge on each voxel, and the shares in step at its walls (A) and following them (B) */
void shares(I N, const I *restrict ptr, const K *restrict wl, const int8_t *restrict sd, const real *restrict rA, const real *restrict nv, const real *restrict rS, const real *restrict in, real *restrict n, real *restrict AB, real *res)
{
    real t = 0, a = 0, b = 0;
#pragma omp parallel for schedule(static) reduction(+ : t, a, b)
    for (I i = 0; i < N; i++) {
        real A[4] = {0, 0, 0, 0}, B[4] = {0, 0, 0, 0}, e = 0;
        for (I h = ptr[i]; h < ptr[i + 1]; h++) {
            const K w = wl[h];
            const real c = rA[w] * rS[i], s = c * sd[h], x = s * nv[3 * w], y = s * nv[3 * w + 1], z = s * nv[3 * w + 2], *v = in + 4 * h;
            for (int q = 0; q < 4; q++) { A[q] += c * v[q]; e += v[q] * v[q]; }
            B[0] += z * v[0] + x * v[2] + y * v[3]; B[1] += z * v[1] + x * v[3] - y * v[2];
            B[2] += x * v[0] - y * v[1] - z * v[2]; B[3] += x * v[1] + y * v[0] - z * v[3];
        }
        n[i] = e; t += e;
        if (AB) for (int q = 0; q < 4; q++) { AB[8 * i + q] = A[q]; AB[8 * i + 4 + q] = B[q]; }
        for (int q = 0; q < 4; q++) { a += A[q] * A[q]; b += B[q] * B[q]; }
    }
    res[0] = t; res[1] = a; res[2] = b;
}

/* waves at the ports from what each voxel holds: a (in step at its walls) and b (following them), both as they stand in smooth space at its middle.
   in = [z u F(neighbor) + q F(own)] / (z^2 - q^2), F = root(area) [(m - q) a - (m* + q) (n.s) b]; exact for a wave that turns by z a tick */
void enter(I N, const I *restrict ptr, const K *restrict wl, const int8_t *restrict sd, const K *restrict tw, const real *restrict rA, const real *restrict nv, const real *restrict ab,
           const real *restrict cs, const real *restrict sn, const real *t, const real *z, real *restrict in, real *restrict F)
{
    const real qr = t[2], qi = t[3], ar = t[0] - qr, ai = -t[1] - qi, br = t[0] + qr, bi = t[1] + qi;
#pragma omp parallel for schedule(static)
    for (I i = 0; i < N; i++) {
        const real *a = ab + 8 * i, *b = a + 4;
        const real a0 = ar * a[0] - ai * a[1], a1 = ar * a[1] + ai * a[0], a2 = ar * a[2] - ai * a[3], a3 = ar * a[3] + ai * a[2];
        const real b0 = br * b[0] - bi * b[1], b1 = br * b[1] + bi * b[0], b2 = br * b[2] - bi * b[3], b3 = br * b[3] + bi * b[2];
        for (I h = ptr[i]; h < ptr[i + 1]; h++) {
            const K w = wl[h];
            const real c = rA[w], s = sd[h], x = s * nv[3 * w], y = s * nv[3 * w + 1], v = s * nv[3 * w + 2];
            F[4 * h] = c * (a0 - (v * b0 + x * b2 + y * b3)); F[4 * h + 1] = c * (a1 - (v * b1 + x * b3 - y * b2));
            F[4 * h + 2] = c * (a2 - (x * b0 - y * b1 - v * b2)); F[4 * h + 3] = c * (a3 - (x * b1 + y * b0 - v * b3));
        }
    }
    const real dr = z[0] * z[0] - z[1] * z[1] - (qr * qr - qi * qi), di = 2 * z[0] * z[1] - 2 * qr * qi, d2 = dr * dr + di * di;
    const real Zr = (z[0] * dr + z[1] * di) / d2, Zi = (z[1] * dr - z[0] * di) / d2, Qr = (qr * dr + qi * di) / d2, Qi = (qi * dr - qr * di) / d2;
#pragma omp parallel for schedule(static)
    for (I i = 0; i < N; i++) for (I h = ptr[i]; h < ptr[i + 1]; h++) {
        const K w = wl[h];
        const real *f = F + 4 * h, *g = F + 4 * (I)tw[h], C = cs ? cs[w] : 1, S = sn ? -sd[h] * sn[w] : 0;             /* from the neighbor to here */
        const real pr = Zr * C - Zi * S, pi = Zr * S + Zi * C;
        for (int q = 0; q < 4; q += 2) {
            in[4 * h + q] = Qr * f[q] - Qi * f[q + 1] + pr * g[q] - pi * g[q + 1];
            in[4 * h + q + 1] = Qr * f[q + 1] + Qi * f[q] + pr * g[q + 1] + pi * g[q];
        }
    }
}

/* y = sum over walls of cap (x here - x there) */
void slopes(I N, const I *restrict ptr, const K *restrict wl, const K *restrict nb, const real *restrict cap, const real *restrict x, real *restrict y)
{
#pragma omp parallel for schedule(static)
    for (I i = 0; i < N; i++) { real k = 0; for (I h = ptr[i]; h < ptr[i + 1]; h++) k += cap[wl[h]] * (x[i] - x[nb[h]]); y[i] = k; }
}
