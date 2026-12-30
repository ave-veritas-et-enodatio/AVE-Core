/* one march of the shorted second coil from its start to today (see second.py). r: the rest of the energy at every half step */
#include <math.h>
static double pace(int make, double r, double f, double A) {
    double q;
    if (make == 0) { q = A*A + 4*(r + A*f); return (-A + sqrt(q > 0 ? q : 0))/2; }
    if (make == 1) { q = A*A*f*f + (1 - A)*(r + A*f*f); return (r + A*f*f)/(A*f + sqrt(q > 1e-300 ? q : 1e-300)); }
    q = A*A*f*f + 4*(1 + A)*r; return (A*f + sqrt(q > 0 ? q : 0))/(2*(1 + A));
}
static double rate(int make, double r, double f, double A, double s) { double p = pace(make, r, f, A); return p > 1e-12 ? s*(p - f)/p : 0; }
double march(int make, double A, double s, int steps, const double *r, double dn, int flux, double *F, double *P) {
    double f = flux ? 0 : sqrt(r[0]); F[0] = f; P[0] = pace(make, r[0], f, A);
    for (int i = 0; i < steps; i++) {
        double a = rate(make, r[2*i], f, A, s), b = rate(make, r[2*i + 1], f + dn/2*a, A, s), c = rate(make, r[2*i + 1], f + dn/2*b, A, s), e = rate(make, r[2*i + 2], f + dn*c, A, s);
        f += dn/6*(a + 2*b + 2*c + e); F[i + 1] = f; P[i + 1] = pace(make, r[2*i + 2], f, A);
    }
    return P[steps];
}
