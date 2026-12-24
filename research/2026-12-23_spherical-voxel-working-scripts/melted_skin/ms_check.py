"""Three known-answer checks of ms_common.py and ms_net.py, each by another road.

1. The ring-down's rate against the published values, without spin and at spin 0.7 (Berti, Cardoso and Starinets 2009).
2. Skins drawn at random, layer by layer (ms_net.py) against the whole net solved at once as one sparse system.
3. The mean over patches so broad that each is alone, against the sum it should be.
Usage: python ms_check.py   (some 5 s; needs numpy, scipy)
"""
import cmath
import math

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

import ms_net as net
from ms_common import kerr_ring


def whole(W, L, drawn, top=1500):
    """The return of the same net solved in one piece, up to a driven layer far out. The two waves out there are taken as plain rho^(-+iW)."""
    at = lambda n, i: (n - 1) * L + i
    i = np.arange(L)
    j = np.roll(i, -1)
    rows, cols, vals, diag = [], [], [], np.zeros((top, L), complex)
    layer = [drawn[n - 1] if n <= len(drawn) else net.in_order((L,))(n) for n in range(1, top + 1)]

    def tie(a, b, w):
        rows.extend((a, b)); cols.extend((b, a)); vals.extend((-w, -w))
    for n in range(1, top + 1):
        rho = n - 0.5
        there, x, side, up = layer[n - 1]
        w = rho * side[0] * np.exp((x + x[j]) / 2) * there * there[j]
        diag[n - 1] += w - W * W * np.exp(-x) / rho * there + ~there
        diag[n - 1][j] += w
        tie(at(n, i), at(n, j), w)
        if n == top:
            diag[n - 1] += n                                         # tied to a drive of height 1 above
            break
        there2, x2 = layer[n][:2]
        w = n * up * np.exp((x + x2) / 2) * there * there2
        diag[n - 1] += w
        diag[n] += w
        tie(at(n, i), at(n + 1, i), w)
    every = np.arange(top * L)
    A = sp.csc_matrix((np.concatenate(vals + [diag.ravel()]), (np.concatenate(rows + [every]), np.concatenate(cols + [every]))))
    push = np.zeros(top * L, complex)
    push[at(top, i)] = top
    u = sl.spsolve(A, push).reshape(top, L).mean(1)
    n = top - 5
    wave = lambda r, sign: cmath.exp(sign * 1j * W * math.log(r))
    inward, outward = np.linalg.solve([[wave(r, -1), wave(r, 1)] for r in (n + 0.5, n - 0.5)], [u[n], u[n - 1]])
    return outward / inward


if __name__ == "__main__":
    for spin, known in ((0.0, 0.3736717 - 0.0889623j), (0.7, 0.5326002 - 0.0807929j)):
        got = kerr_ring(spin)
        print(f"ring at spin {spin}: {got:.7f}, published {known:.7f}, off by {abs(got - known):.0e}")
    rng, L, worst = np.random.default_rng(3), 30, 0
    for k, s in (("clocks", 3), ("missing", 0.2), ("cut", 0.5)):
        drawn = [net.scrambled(k, s)(rng, (L,), 12)(n) for n in range(1, 13)]
        for W in (net.RING, net.STILL + 0.1j):
            a, b = net.straight_back(W, (L,), 12, lambda n: drawn[n - 1]), whole(W, L, drawn)
            worst = max(worst, abs(a - b))
            print(f"{k:8s} measure {W:<10.3g} layer by layer {a:.6f}, all at once {b:.6f}")
    print(f"six skins, largest difference {worst:.0e}")
    W = net.STILL + 0.1j
    alone = sum(math.log(min(b + 0.5, 12) / max(b - 0.5, 1.5)) / math.log(8)
                * net.straight_back(W, (4,), 12, lambda n: (np.ones(4) * n > b, np.zeros(4), [np.ones(4)], np.ones(4))) for b in range(2, 13))
    print(f"patches without end: {abs(alone) / net.in_step(W, 12):.3f} of the height; the formula for a smooth spread, "
          f"{abs(math.sin(net.STILL * math.log(8)) / (net.STILL * math.log(8))):.3f}")
