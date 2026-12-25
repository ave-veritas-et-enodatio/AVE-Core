"""Q1711: does the sag's own energy load the line? Stars at rest in the static law of section 4 of the test note.

    E = (F/2) int e^{qu} (grad u)^2 + int rho e^{(3g-1)u},   g = 1 with extra voxels near a load, 0 without.

Units F = 1. Held in balance the star obeys p' = (rho + p) u' and
    div(e^{qu} grad u) = (q/2) e^{qu} (grad u)^2 - (rho + 3 g p) e^{(3g-1)u}.
Compared: the load read off from the sag far away, M = 4 pi r^2 (-u'), and the whole energy E. By head:
    M - E = (g - q - 1) E_sag.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def matter(kind, p):
    """Energy density at pressure p, in units of the density at the middle where that is even."""
    if kind == "even":
        return 1.0
    if kind == "soft":  # rho0 ~ p^(3/5) plus the gas's own heat, as in a cold star of light weight
        r0 = (max(p, 0) / 0.6) ** 0.6
        return r0 + 1.5 * p
    if kind == "stiff":  # rho0 ~ p^(1/2) plus the gas's own heat, a rough neutron star
        r0 = np.sqrt(max(p, 0) / 0.5)
        return r0 + p
    raise ValueError(kind)


def star(kind, pc, g, q, uc):
    """Integrate outward from the middle. Returns sag outside carried to infinity, and the pieces of the energy."""

    def rhs(r, y):
        u, v, p, es, em, pv = y  # v = r^2 e^{qu} u'
        rho = matter(kind, p) if p > 0 else 0.0
        press = max(p, 0.0)
        du = v * np.exp(-q * u) / r**2
        w = np.exp((3 * g - 1) * u)
        dv = r**2 * (0.5 * q * np.exp(q * u) * du**2 - (rho + 3 * g * press) * w)
        return [du, dv, (rho + press) * du if p > 0 else 0.0, 4 * np.pi * r**2 * 0.5 * np.exp(q * u) * du**2,
                4 * np.pi * r**2 * rho * w, 4 * np.pi * r**2 * press * w]

    r0 = 1e-4
    rho = matter(kind, pc)
    v0 = -(rho + 3 * g * pc) * np.exp((3 * g - 1) * uc) * r0**3 / 3
    edge = lambda r, y: y[2] - 1e-14 * pc
    edge.terminal = True
    s = solve_ivp(rhs, (r0, 1e3), [uc, v0, pc, 0, 4 * np.pi / 3 * r0**3 * rho * np.exp((3 * g - 1) * uc), 0], events=edge, rtol=1e-11, atol=1e-16)
    R = s.t[-1]
    u, v, _, es, em, pv = s.y[:, -1]
    # outside: with y = e^{qu/2} (or u itself for q = 0) the law is the plain one over distance
    if q == 0:
        far_u, M = u + v / R, -4 * np.pi * v
        out = 0.5 * 4 * np.pi * v**2 / R
    else:
        # y' = (q/2) e^{-qu/2} v / r^2, so y = y_inf + b / r
        y = np.exp(q * u / 2)
        b = -(q / 2) * np.exp(-q * u / 2) * v
        yi = y - b / R
        far_u = 2 / q * np.log(yi)
        # energy outside: (1/2) e^{qu} u'^2 = (2/q^2) y'^2
        out = 4 * np.pi * (2 / q**2) * b**2 / R
        M = 4 * np.pi * (2 / q) * b * yi  # flux e^{qu} u' at infinity
    return R, far_u, M, es + out, em, pv, u


def solve(kind, pc, g, q):
    f = lambda uc: star(kind, pc, g, q, uc)[1]
    lo, hi = 0.0, 0.05
    while f(hi) < 0:
        hi *= 1.5
        if hi > 6:
            return None
    uc = brentq(f, lo, hi, xtol=1e-14, rtol=1e-14)
    return (uc,) + star(kind, pc, g, q, uc)


if __name__ == "__main__":
    print("kind, pressure at the middle, extra voxels g, spring q | sag at the middle, at the edge | own sag / E | far load / E - 1 | by head (g-q-1) own sag / E | virial own sag / (3 int p) - 1")
    for kind, pc in (("even", 0.05), ("soft", 0.02), ("stiff", 0.10)):
        for g in (0, 1):
            for q, name in ((g - 1, "a part of the voxel"), (g, "does not slow with the voxel")):
                r = solve(kind, pc, g, q)
                if r is None:
                    print(kind, pc, g, q, "no star")
                    continue
                uc, R, fu, M, es, em, pv, ue = r
                E = es + em
                print("%-6s %.2f  g=%d q=%+d  %-28s | %.4f %.4f | %.5f | %+.3e | %+.3e | %+.1e" % (kind, pc, g, q, name, uc, ue, es / E, M / E - 1, (g - q - 1) * es / E, es / (3 * pv) - 1))
