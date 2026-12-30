"""A second model that can be solved: many-component Gross-Neveu on a two-dimensional grid, constant field.

Raised by a reader of the independent check (2026-12-30); this is a separate script, not theirs.

Per component the box weighs a constant field s with exp(-V f(s)),
    f(s) = b s^2/2 - (1/2) <ln(s^2 + sin^2 k1 + sin^2 k2)>,
and the resting state solves the gap equation  b = <1/(s^2 + sin^2 k1 + sin^2 k2)>.  s is the mass gap.
There is a second resting state, s = 0.  Its extra energy per cell goes with s^2, so it turns twice as fast
as the gap when b is made complex.  The poles of ever larger boxes sit where the two states balance,
Re f(s) = Re f(0).  On the model's own "line" the gap has turned by 90 degrees.

What the table shows: at the balance the gap has turned by 45 degrees on fine grids, half of the line.
It is a constant-field sum.  Fields that vary from place to place are left out.  Needs numpy.
"""
import cmath
import math

import numpy as np

K = 1200
q = (np.arange(K) + .5) * (math.pi / 2) / K
S = (np.sin(q) ** 2)[:, None] + (np.sin(q) ** 2)[None, :]


def at(r, phi):
    rho = r * cmath.exp(1j * phi)  # rho = s^2, so the gap has turned by phi/2
    b = np.mean(1 / (rho + S))
    return b, (b * rho / 2 - .5 * np.mean(np.log(1 + rho / S))).real


print("|s|^2    Re b     Im b at the balance   turn of the gap there (degrees)")
for r in (.1, .03, .01, .003, .001):
    lo, hi = .5, 3.
    start = at(r, lo)[1]
    for _ in range(50):
        m = (lo + hi) / 2
        if (at(r, m)[1] > 0) == (start > 0):
            lo = m
        else:
            hi = m
    b, _ = at(r, lo)
    print(f"{r:<7g} {b.real:7.4f}  {abs(b.imag):8.4f} {math.degrees(lo) / 2:24.2f}")
