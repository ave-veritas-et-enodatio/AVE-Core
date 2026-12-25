/* Search for low levels of a foam of pointers, E = sum over walls of J s_i . s_j, by random kicks that are made smaller
   and smaller, followed by lining each pointer up against its neighbors until nothing moves. A search, not a motion.
   dim 1: a sign, 2: a circle, 3: a ball.
   lobed(): each voxel holds a set of axes (a unit quaternion) and a phase, E = - sum J g_i(n) g_j(-n) cos(step),
   with g the four lobes x*x - y*y or the two lobes z of the voxel's own axes. */
#include <math.h>
#include <string.h>

static unsigned long long S;
static inline double rnd(void) {            /* xorshift* */
    S ^= S >> 12; S ^= S << 25; S ^= S >> 27;
    return (double)((S * 2685821657736338717ULL) >> 11) / 9007199254740992.0;
}
static double gauss(void) { return sqrt(-2 * log(1 - rnd())) * cos(6.283185307179586 * rnd()); }

static void random_unit(int dim, double *v) {
    v[0] = v[1] = v[2] = 0;
    if (dim == 1) { v[0] = rnd() < .5 ? 1 : -1; return; }
    double r = 0;
    for (int a = 0; a < dim; a++) { v[a] = gauss(); r += v[a] * v[a]; }
    r = sqrt(r);
    for (int a = 0; a < dim; a++) v[a] /= r;
}

double anneal(int N, const int *start, const int *nb, const double *w, int dim, double *s, int sweeps, double hot,
              unsigned long long seed) {
    S = seed * 6364136223846793005ULL + 1442695040888963407ULL;
    for (int k = 0; k < 20; k++) rnd();
    for (int i = 0; i < N; i++) random_unit(dim, s + 3 * i);
    double z = (double)start[N] / N, scale = 0;
    for (int k = 0; k < start[N]; k++) scale += fabs(w[k]);
    scale /= start[N];
    double T0 = hot * scale * sqrt(z) / dim;
    for (int t = 0; t < sweeps; t++) {
        double x = 1 - (double)t / sweeps, T = T0 * x * x + 1e-12;
        for (int m = 0; m < N; m++) {
            int i = (int)(rnd() * N);
            double h[3] = {0, 0, 0}, v[3], d = 0;
            for (int k = start[i]; k < start[i + 1]; k++)
                for (int a = 0; a < dim; a++) h[a] += w[k] * s[3 * nb[k] + a];
            if (dim == 1) { v[0] = -s[3 * i]; v[1] = v[2] = 0; }
            else {
                double amp = 0.15 + 2.5 * x, r = 0;          /* kicks shrink with the temperature */
                for (int a = 0; a < 3; a++) v[a] = 0;
                for (int a = 0; a < dim; a++) { v[a] = s[3 * i + a] + amp * gauss(); r += v[a] * v[a]; }
                r = sqrt(r);
                for (int a = 0; a < dim; a++) v[a] /= r;
            }
            for (int a = 0; a < dim; a++) d += h[a] * (v[a] - s[3 * i + a]);
            if (d <= 0 || rnd() < exp(-d / T)) for (int a = 0; a < dim; a++) s[3 * i + a] = v[a];
        }
    }
    for (int t = 0; t < 200000; t++) {                       /* line up until nothing moves */
        double move = 0;
        for (int i = 0; i < N; i++) {
            double h[3] = {0, 0, 0}, r = 0;
            for (int k = start[i]; k < start[i + 1]; k++)
                for (int a = 0; a < dim; a++) h[a] += w[k] * s[3 * nb[k] + a];
            for (int a = 0; a < dim; a++) r += h[a] * h[a];
            r = sqrt(r);
            if (r < 1e-14) continue;
            if (dim == 1) { double v = h[0] > 0 ? -1 : 1; if (v != s[3 * i]) { s[3 * i] = v; move = 1; } continue; }
            for (int a = 0; a < dim; a++) {
                double v = -h[a] / r;
                move = fmax(move, fabs(v - s[3 * i + a]));
                s[3 * i + a] = v;
            }
        }
        if (move < 1e-13) break;
    }
    double e = 0;
    for (int i = 0; i < N; i++)
        for (int k = start[i]; k < start[i + 1]; k++)
            for (int a = 0; a < dim; a++) e += 0.5 * w[k] * s[3 * i + a] * s[3 * nb[k] + a];
    return e;
}

/* ------------------------------------------------------------------------------------------- facings with lobes */
static void axes(const double *q, double M[3][3]) {
    double a = q[0], b = q[1], c = q[2], d = q[3];
    M[0][0] = a*a + b*b - c*c - d*d; M[0][1] = 2*(b*c + a*d); M[0][2] = 2*(b*d - a*c);     /* rows: the voxel's own axes */
    M[1][0] = 2*(b*c - a*d); M[1][1] = a*a - b*b + c*c - d*d; M[1][2] = 2*(c*d + a*b);
    M[2][0] = 2*(b*d + a*c); M[2][1] = 2*(c*d - a*b); M[2][2] = a*a - b*b - c*c + d*d;
}
static inline double lobe(int kind, double M[3][3], const double *n, double sg) {
    double x = M[0][0]*n[0] + M[0][1]*n[1] + M[0][2]*n[2], y = M[1][0]*n[0] + M[1][1]*n[1] + M[1][2]*n[2];
    if (kind == 4) return x * x - y * y;                     /* four lobes: the same seen from both sides */
    return sg * (M[2][0]*n[0] + M[2][1]*n[1] + M[2][2]*n[2]); /* two lobes: plus on one side, minus on the other */
}

double lobed(int N, const int *start, const int *nb, const double *w, const double *dir, const int *back, int kind,
             double *q, double *ph, int sweeps, double hot, double kick0, unsigned long long seed, int keep) {
    /* q: 4 per voxel, ph: 1 per voxel; keep = 1: start from what is given. g[k]: lobe of the voxel at its k-th wall. */
    static double g[400000];
    S = seed * 6364136223846793005ULL + 1442695040888963407ULL;
    for (int k = 0; k < 20; k++) rnd();
    double M[3][3];
    for (int i = 0; i < N; i++) {
        if (!keep) {
            double r = 0;
            for (int a = 0; a < 4; a++) { q[4*i + a] = gauss(); r += q[4*i + a] * q[4*i + a]; }
            r = sqrt(r);
            for (int a = 0; a < 4; a++) q[4*i + a] /= r;
            ph[i] = 6.283185307179586 * rnd();
        }
        axes(q + 4*i, M);
        for (int k = start[i]; k < start[i+1]; k++) g[k] = lobe(kind, M, dir + 3*k, 1);
    }
    double gn[400];
    int quiet = 0;
    for (int t = 0; t < sweeps || quiet < 1; t++) {
        double x = t < sweeps ? 1 - (double)t / sweeps : 0, T = hot * x * x + 1e-13;
        double amp = kick0 * (0.02 + x);
        if (t >= sweeps) { amp = 0.02 * pow(0.5, (t - sweeps) / 60.0); if (amp < 1e-9) quiet = 1; }
        for (int m = 0; m < N; m++) {
            int i = (int)(rnd() * N);
            double p[4], r = 0, f = ph[i] + amp * 2 * gauss();
            for (int a = 0; a < 4; a++) { p[a] = q[4*i + a] + amp * gauss(); r += p[a] * p[a]; }
            r = sqrt(r);
            for (int a = 0; a < 4; a++) p[a] /= r;
            axes(p, M);
            double d = 0;
            for (int k = start[i]; k < start[i+1]; k++) {
                double other = g[back[k]], c0 = cos(ph[i] - ph[nb[k]]), c1 = cos(f - ph[nb[k]]);
                gn[k - start[i]] = lobe(kind, M, dir + 3*k, 1);
                d -= w[k] * other * (gn[k - start[i]] * c1 - g[k] * c0);
            }
            if (d <= 0 || rnd() < exp(-d / T)) {
                for (int a = 0; a < 4; a++) q[4*i + a] = p[a];
                ph[i] = f;
                for (int k = start[i]; k < start[i+1]; k++) g[k] = gn[k - start[i]];
            }
        }
    }
    double e = 0;
    for (int i = 0; i < N; i++)
        for (int k = start[i]; k < start[i+1]; k++) e -= 0.5 * w[k] * g[k] * g[back[k]] * cos(ph[i] - ph[nb[k]]);
    return e;
}
