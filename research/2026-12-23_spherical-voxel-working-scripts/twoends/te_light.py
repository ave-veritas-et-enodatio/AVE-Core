"""Q1821: does light notice gyrators at the corners?

A gyrator ties the voltage at a wall to the current round a seam of the same corner and stores nothing. With the value g
(in units of e^2/h) its part in light's equations is  I_e = (g / 2 pi) sum_e' (S - S^T)_ee' V_e' , where S is the plainest
table that ties each wall to the seams round the corner, with no length in it (the integral of w_e ^ d w_e' over the corner).
Usage: te_light.py <foam> <voxels or cells>. Writes out/light_<foam>.json."""
import itertools
import sys

import numpy as np
import scipy.sparse as sp

import te_common as te


def sign(p):
    return (-1) ** sum(a > b for a, b in itertools.combinations(p, 2))


def table():
    """S for a corner with voxels 0, 1, 2, 3 that is right-handed."""
    S = np.zeros((6, 6))
    for (a, (i, j)), (b, (k, l)) in itertools.product(enumerate(te.PAIRS), repeat=2):
        for x, y, plus in ((i, j, 1), (j, i, -1)):              # w_ij = x dy - y dx,  d w_kl = 2 dk ^ dl
            rest = {y, k, l}
            if len(rest) == 3:
                m = ({0, 1, 2, 3} - rest).pop()
                S[a, b] += plus * 2 * sign((m, y, k, l)) / 24
    return S


def left_over(foam, g, S):
    """What all corners together leave in light's equations: a table over the walls."""
    hand = np.sign(np.linalg.det(foam.around[:, 1:] - foam.around[:, :1]))
    A = S - S.T
    a, b = np.nonzero(A)
    v = (g * hand)[:, None] * A[a, b]
    return sp.csr_matrix((v.ravel(), (foam.walls[:, a].ravel(), foam.walls[:, b].ravel())), shape=(foam.nw, foam.nw))


if __name__ == "__main__":
    name, size = sys.argv[1], int(sys.argv[2])
    foam = te.Foam(*({"Kelvin": te.kelvin, "Weaire-Phelan": te.weaire_phelan}[name](size) if not name.isdigit() else te.evened(size, int(name))))
    S = table()
    rng = np.random.default_rng(5)
    data = {"voxels": foam.n, "opposite walls: a table and its mirror differ by at most": float(max(abs(S[k, 5 - k] - S[5 - k, k]) for k in range(6))),
            "neighboring walls: a table and its mirror add to at most": float(max(abs(S[a, b] + S[b, a]) for a in range(6) for b in range(6) if a != 5 - b))}
    left = {}
    for g in (1.0, 2.0, 0.3, float(np.pi)):
        M = left_over(foam, np.full(foam.nc, g), S)
        left["%.4g" % g] = float(abs(M).max())
    data["left in light's equations with the same value at all corners, in units e^2/h"] = left
    M = left_over(foam, np.ones(foam.nc), abs(S))
    data["for comparison, one corner alone gives up to"] = float(np.abs(S - S.T).max())

    # a region with one unit more: its borders are rough sheets across the box, or closed bubbles
    x = foam.middle / foam.side % 1
    way, L = foam.way, foam.side
    cases = []
    for trial in range(8):
        amp = rng.uniform(0, .12, 2)
        low = .25 + amp[0] * np.sin(2 * np.pi * (x[:, 0] + rng.random())) * np.cos(2 * np.pi * (x[:, 1] + rng.random())) + .04 * (rng.random(foam.nc) - .5)
        high = .75 + amp[1] * np.sin(2 * np.pi * (x[:, 1] + rng.random())) + .04 * (rng.random(foam.nc) - .5)
        inside = (x[:, 2] > low) & (x[:, 2] < high)
        M = left_over(foam, inside.astype(float), S).tocoo()
        z = (foam.pts[foam.ends[:, 0], 2] + foam.way[:, 2] / 2) / L % 1
        lower = (z[M.row] < .5) & (z[M.col] < .5)               # the walls at the lower border only
        one = sp.csr_matrix((M.data[lower], (M.row[lower], M.col[lower])), shape=M.shape)
        loose = [way[:, k] + foam.d0 @ rng.normal(size=foam.n) for k in (0, 1)]    # even voltages, with any others laid over them
        passes = float(loose[0] @ (one @ loose[1])) / L ** 2
        other = float(way[:, 0] @ (M @ way[:, 1])) / L ** 2
        seams = np.unique(foam.seams[inside], return_counts=True)
        cases.append({"corners inside": int(inside.sum()), "seams in the border": int((seams[1] == 1).sum()), "passes sideways, in units e^2/h": passes, "both borders together": other})
    data["a rough border where the value changes by one unit"] = cases
    ball = np.linalg.norm((x - .5 + .06 * rng.normal(size=x.shape)) * L, axis=1) < .3 * L
    M = left_over(foam, ball.astype(float), S)
    data["a closed bubble with one unit more passes, all round"] = [float(way[:, i] @ (M @ way[:, j])) / L ** 2 for i, j in ((0, 1), (1, 2), (2, 0))]

    # light that crosses such a border head on: field and current on both sides, 377 ohms each way
    h, e, c, mu = 6.62607015e-34, 1.602176634e-19, 299792458.0, 1.25663706127e-6
    Z, G = mu * c, e * e / h
    #   1 + r = t ;  (1 - r) / Z - t / Z = the border's sideways current  G * (t turned by a quarter)
    J = np.array([[0, -1], [1, 0]])
    t = np.linalg.solve(np.eye(2) * 2 / Z + G * J, np.array([2 / Z, 0]))
    data["light turned at one border, degrees"] = float(np.degrees(np.arctan2(-t[1], t[0])))
    data["light sent back there, share of its power"] = float(((t - [1, 0]) ** 2).sum())
    data["average turn of a patchwork of both kinds, degrees"] = data["light turned at one border, degrees"] / 2
    te.save("light_%s.json" % name, data)
    print(name, foam.n, "same value everywhere leaves", left, "| border passes, off one unit by at most %.1e" % max(abs(abs(q["passes sideways, in units e^2/h"]) - 1) for q in cases),
          "both together %.1e" % max(abs(q["both borders together"]) for q in cases), "bubble %.1e" % max(map(abs, data["a closed bubble with one unit more passes, all round"])), "| turn %.4f deg, sent back %.2e" % (data["light turned at one border, degrees"], data["light sent back there, share of its power"]))
