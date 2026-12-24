"""Numbers and small tools shared by the scripts of the melted-skin step.

Constants come from ../yield/yi_common.py, which loads the books' own file of constants.
Measured numbers carry the page they were read from.

Words used in all scripts of this folder. Close to a black hole's edge the clock rate falls in
step with the distance left, rho. A wave's measure W is its rate over the edge's own rate
(c^3/4GM without spin): a wave there is rho^(-i W) going in and rho^(+i W) coming back.
"""
import cmath
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "yield"))
import yi_common as Y                                                # noqa: E402

c, G, hbar, e = Y.c, Y.G, Y.hbar, Y.e
D = Y.D_GRAIN                                                        # m, the coarsest spacing used on this branch
SUN, MSUN_LEN = Y.SUN, Y.MSUN_LEN
MSUN_T = MSUN_LEN / c                                                # GM/c^3 of one sun, s

M = {
    "return_limit": (0.059, "https://arxiv.org/pdf/2610.12429"),      # share of the height, 90 per cent
    "searched_ms": ((12.0, 300.0), "https://arxiv.org/pdf/2610.12429"),
    "GW250114_suns_far": (67.93, "https://arxiv.org/pdf/2610.12429"), # as seen by us, stretched by 1+z
    "GW250114_z": (0.085, "https://arxiv.org/pdf/2610.12429"),
    "GW250114_spin": (0.6725, "https://arxiv.org/pdf/2610.12429"),
    "pitch": ((0.02, 0.02, 0.02), "https://arxiv.org/html/2509.08099v1"),
    "damping": ((-0.01, 0.09, 0.10), "https://arxiv.org/html/2509.08099v1"),
    "light_PeV": (2.48, "https://arxiv.org/html/2310.10100v4"),
    "light_way_kpc": (1.4, "https://arxiv.org/html/2310.10100v4"),
    "EHT_hz": (2.3e11, "https://arxiv.org/pdf/2311.09484"),
}


def val(name):
    return M[name][0]


LIMIT = val("return_limit")
LIMIT_BEFORE = Y.val("echo_limit_amp")**2                             # power, as used in section 9EA, before dividing by what passes the hump


# ------------------------------------------------------------------ the ring-down with spin, standard (Leaver's continued fraction)
def angular(cc, m, s, l, size=12):
    """Separation constant A of the spin-weighted spheroidal wave, by a small matrix."""
    l0 = max(abs(m), abs(s))
    ls = np.arange(l0, l0 + size)
    u = np.zeros((size + 1, size + 1), complex)
    full = np.arange(l0, l0 + size + 1)
    for i, q in enumerate(full):
        u[i, i] = -m * s / (q * (q + 1))
        if i + 1 < len(full):
            p = q + 1
            u[i, i + 1] = u[i + 1, i] = math.sqrt((p * p - m * m) * (p * p - s * s) / (p * p * (2 * p - 1) * (2 * p + 1)))
    h = np.diag((full * (full + 1) - s * (s + 1)).astype(complex)) - cc**2 * (u @ u) + 2 * cc * s * u
    h = h[:size, :size]
    ev = np.linalg.eigvals(h)
    return ev[np.argmin(abs(ev - (l * (l + 1) - s * (s + 1))))]


def kerr_ring(spin, l=2, m=2, s=-2, guess=0.5 - 0.09j, terms=300):
    """Lowest ring-down rate of a hole of given spin, in c^3/GM."""
    a = spin / 2
    b = math.sqrt(1 - 4 * a * a)

    def f(w1):
        w = 2 * w1                                                   # Leaver's unit: 2GM/c^3
        A = angular(a * w, m, s, l)
        k = w / 2 - a * m
        c0 = 1 - s - 1j * w - 2j / b * k
        c1 = -4 + 2j * w * (2 + b) + 4j / b * k
        c2 = s + 3 - 3j * w - 2j / b * k
        c3 = w * w * (4 + 2 * b - a * a) - 2 * a * m * w - s - 1 + (2 + b) * 1j * w - A + (4 * w + 2j) / b * k
        c4 = s + 1 - 2 * w * w - (2 * s + 3) * 1j * w - (4 * w + 2j) / b * k
        al = lambda n: n * n + (c0 + 1) * n + c0
        be = lambda n: -2 * n * n + (c1 + 2) * n + c3
        ga = lambda n: n * n + (c2 - 3) * n + c4 - c2 + 2
        t = 0
        for n in range(terms, 0, -1):
            t = al(n - 1) * ga(n) / (be(n) - t)
        return be(0) - t
    return newton(f, guess)


def newton(f, x, h=1e-6, tol=1e-13, rounds=60):
    for _ in range(rounds):
        y = f(x)
        dx = y * 2 * h / (f(x + h) - f(x - h))
        x -= dx
        if abs(dx) < tol * max(1, abs(x)):
            return x
    raise RuntimeError("no root")


def edge_of(spin):
    """Radius, inner radius, turning rate and own rate of the edge, in GM/c^2 and c^3/GM."""
    rp, rm = 1 + math.sqrt(1 - spin**2), 1 - math.sqrt(1 - spin**2)
    return rp, rm, spin / (2 * rp), (rp - rm) / (4 * rp)


def measure(w, spin=0.0, m=2):
    """A wave's measure at the edge, for someone who turns with the hole."""
    rp, rm, turn, own = edge_of(spin)
    return (w - m * turn) / own


def report(name, lines, numbers):
    for q, ok, text in lines:
        print(f"{q}  {'HOLDS' if ok else 'FAILS'}  {text}")

    def plain(x):
        if isinstance(x, complex) or isinstance(x, np.complexfloating):
            return [float(x.real), float(x.imag)]
        if isinstance(x, (np.floating, np.integer, np.bool_)):
            return x.item()
        return float(x)
    out = {"lines": {q: {"holds": bool(ok), "text": text} for q, ok, text in lines}, "numbers": numbers}
    (HERE / name).write_text(json.dumps(out, indent=1, default=plain) + "\n")
