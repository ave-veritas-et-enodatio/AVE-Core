"""Q1713: what a sag with a store of its own would carry off from two stars on a round path.

    (F/2) [ (du/dt)^2/cs^2 - (grad u)^2 ] + u rho,   F = c^4/(4 pi G).
(1) By a sum over a far sphere of the retarded sag of two point loads, speeds small beside c, against the standard
    theory's 32/5. (2) What the double pulsar leaves room for.
"""

import numpy as np

G = c = 1.0
F = c**4 / (4 * np.pi * G)


def far_power(v, cs, ratio=0.4, nmu=40, nphi=40, nt=24):
    """Power in units of G mu^2 a^4 Omega^6 / c^5, for relative speed v = Omega a; the loads are rest masses, held even."""
    a, Om = 1.0, v
    m1, m2 = ratio, 1 - ratio
    x1, x2 = m2 * a, -m1 * a
    mu_, wmu = np.polynomial.legendre.leggauss(nmu)
    ph = 2 * np.pi * np.arange(nphi) / nphi
    M, P = np.meshgrid(mu_, ph, indexing="ij")
    st = np.sqrt(1 - M**2)
    n = np.stack([st * np.cos(P), st * np.sin(P)], -1)
    # u far out = (1/(4 pi F r)) sum m c^2 / |1 - n.v/cs| at the retarded time, plus the parts' own slowing, which is
    # even in time on a round path; only the part that changes in time radiates. Its rate of change by a small step.
    tot = 0.0
    for t in 2 * np.pi / Om * np.arange(nt) / nt:
        def src(t0):
            s = 0.0
            for m, x in ((m1, x1), (m2, x2)):
                # solve t' = t0 + n.x(t')/cs
                tp = np.full(M.shape, t0)
                for _ in range(60):
                    pos = x * np.stack([np.cos(Om * tp), np.sin(Om * tp)], -1)
                    tp = t0 + (n * pos).sum(-1) / cs
                vel = x * Om * np.stack([-np.sin(Om * tp), np.cos(Om * tp)], -1)
                s = s + m / (1 - (n * vel).sum(-1) / cs)
            return s

        h = 1e-3 / Om
        dot = (8 * (src(t + h) - src(t - h)) - (src(t + 2 * h) - src(t - 2 * h))) / (12 * h)
        tot += (wmu[:, None] * dot**2).sum() * (2 * np.pi / nphi) / nt
    power = F / cs * tot / (4 * np.pi * F) ** 2
    mu = m1 * m2
    return power / (G * mu**2 * a**4 * Om**6 / c**5)


if __name__ == "__main__":
    for cs in (1.0, 2.0, 4.0):
        for v in (0.02, 0.01):
            p = far_power(v, cs)
            print("(1) sag's speed %.0f c, stars' speed %.2f c: power %.6f; 16/15 (c/cs)^5 = %.6f; over the standard theory's 32/5: %.6f" % (cs, v, p, 16 / 15 / cs**5, p / 6.4))
    room = 1.3e-4
    print("(2) at light's speed 1/6 of the standard power, %.0f times the room of %.1e" % (1 / 6 / room, room))
    cs = (1 / 6 / room) ** 0.2
    print("    allowed if faster than %.2f c, so with a store under %.1f per cent of the one that gives light's speed" % (cs, 100 / cs**2))
    print("    Ibison's 2/3 in place of 1/6: faster than %.2f c, store under %.1f per cent" % ((2 / 3 / room) ** 0.2, 100 / (2 / 3 / room) ** 0.4))
