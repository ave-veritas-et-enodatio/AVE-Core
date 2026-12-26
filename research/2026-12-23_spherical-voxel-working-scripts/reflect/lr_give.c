/* Q2503. A long pulse of light on a chain, 200 cells of which have ohms that can move on a spring. Stepped so that energy keeps (Suzuki's five-stage composition of a time-symmetric step).
   Energy: sum p^2 exp(s)/2 + (phi[j+1]-phi[j])^2 exp(-s)/2 + P^2/(2 m) + K (s - r)^2/2. Free ends. */
#include <math.h>
static void half_a(long n, long a, long b, double h, const double *f, double *p, const double *s, const double *ec, const double *el, double *P, const double *r, double K) {
    double d0 = 0.;
    for (long j = 0; j < n; j++) { double d = j + 1 < n ? (f[j + 1] - f[j]) * el[j] : 0.; p[j] += h * (d - d0); d0 = d; }                 /* seams push */
    if (K > 0) for (long j = a; j < b; j++) { double d = f[j + 1] - f[j]; P[j] += h * (.5 * d * d * el[j] - K * (s[j] - r[j])); }
}
static void half_b(long n, long a, long b, double h, double *f, const double *p, const double *ec, double *P, double K) {
    for (long j = 0; j < n; j++) f[j] += h * p[j] * ec[j];                                                                                    /* walls push */
    if (K > 0) for (long j = a; j < b; j++) P[j] -= h * .5 * p[j] * p[j] * ec[j];
}
void run(long n, long a, long b, long steps, double dt, double K, double m, double *f, double *p, double *s, double *P, const double *r, double *ec, double *el, long every, long at, double *rec) {
    const double g = 1. / (4. - pow(4., 1. / 3.)), c[5] = {g, g, 1. - 4. * g, g, g};
    for (long t = 0; t < steps; t++) {
        for (int q = 0; q < 5; q++) {
            double h = c[q] * dt;
            half_a(n, a, b, h / 2, f, p, s, ec, el, P, r, K); half_b(n, a, b, h / 2, f, p, ec, P, K);
            if (K > 0) for (long j = a; j < b; j++) { s[j] += h * P[j] / m; ec[j] = exp(s[j]); el[j] = 1. / ec[j]; }
            half_b(n, a, b, h / 2, f, p, ec, P, K); half_a(n, a, b, h / 2, f, p, s, ec, el, P, r, K);
        }
        if (t % every == 0) { double z = 0; for (long j = at; j < at + 42; j++) { double V = p[j], I = .5 * (f[j] - f[j + 1] + f[j - 1] - f[j]); z += .25 * (V - I) * (V - I) * 2; } rec[t / every] = z / 42; }  /* energy per cell that runs back, just left of the block */
    }
}
