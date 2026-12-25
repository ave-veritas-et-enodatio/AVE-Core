"""Q1742: gravity that reads each voxel's energy from a floor common to the whole vacuum. Does anything measured hang on the floor's height?

The floor is the price of a voxel-tick in a vacuum whose number of voxel-ticks is given. An even energy on every voxel is a price too, so only the
difference of the two can enter. In print this is the trace-free law: only energy plus pull counts, and one constant is left open.

Part 1. A load among 1,458 four-port voxels in a box that repeats, with an even level up to 1e9 times the load.
Part 2. A star at rest and light that passes it, from the trace-free law, with an even level up to 1e9 times the density in the star's middle.
Part 3. The growth of space from a = 1/1100 to 3, the same. Units of parts 2 and 3: G = c = 1. Writes out/floor.json."""
import json
import os

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.integrate import quad, solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))

LEVELS = (0.0, 1.0, 1e3, 1e6, 1e9)
out = {}

# ------------------------------------------------------------------ part 1
Lc = 9
cells = np.stack(np.meshgrid(*[np.arange(Lc)] * 3, indexing="ij"), -1).reshape(-1, 3)
index = lambda c: (c % Lc) @ np.array([Lc * Lc, Lc, 1])
A = index(cells)
rows, cols = [], []
for i in range(4):                                                            # voxel A of cell R touches voxel B of cell R - (d_i - d_0)
    off = np.zeros(3, int)
    if i:
        off[i - 1] = -1
    rows.append(A)
    cols.append(Lc ** 3 + index(cells + off))
rows, cols = np.concatenate(rows), np.concatenate(cols)
n = 2 * Lc ** 3
link = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
link = link + link.T
assert (link.sum(1) == 4).all()
law = sp.diags(np.asarray(link.sum(1)).ravel()) - link
whole = sp.bmat([[law, np.ones((n, 1))], [np.ones((1, n)), None]]).tocsc()    # the last row: the number of voxel-ticks is given
lu = spla.splu(whole)
res = []
base = None
for level in LEVELS:
    for more in (0.0, 1e-3):
        e = np.full(n, level)
        e[0] += 1.0 + more                                                    # one load, and the same load with a change of the noise on it
        y = lu.solve(np.append(-e, 0.0))                                      # paces less their mean, and minus the floor
        y += lu.solve(np.append(-e, 0.0) - whole @ y)
        if base is None:
            base = y[:n].copy()
        res.append(dict(level=level, extra_load=more, floor=-float(y[n]), sag_misses=float(abs(y[:n] - base * (1 + more)).max() / abs(base).max())))
out["net"] = dict(voxels=n, rows=res)
print("on the net:")
for r in res:
    print(f"  even level {r['level']:.0e}, load 1 + {r['extra_load']}: floor {r['floor']:.6f}, the sag misses that of level 0, taken 1 + {r['extra_load']} times, by {r['sag_misses']:.1e}")


# ------------------------------------------------------------------ part 2
def star(level, trace_free, pc=0.1, K=0.1, start=5e-5):
    """p = K rho^2, middle density 1. State: A = 1 - 2m/r, slope of ln(pace), pull with the level in it."""
    def rho_of(p):
        return np.sqrt(max(p, 0) / K)
    rc = rho_of(pc)
    a2, f2 = 8 * np.pi * rc / 3, 4 * np.pi * (rc + 3 * pc) / 3                # the open constant is set so that far away the level counts for nought

    def rhs(r, y):
        A, F, p = y[0], y[1], y[2]
        both = (rho_of(p) + level) + (p - level)                              # energy plus pull, the level left in both
        if trace_free:
            dA = 2 * A * F - 8 * np.pi * r * both
            # the pull is alike in all directions: A(1 + 2 r F)/r^2 - 1/r^2 = A(F' + F^2 + F/r) + A'(F/2 + 1/(2r))
            dF = ((A * (1 + 2 * r * F) - 1) / r ** 2 - dA * (F / 2 + 1 / (2 * r))) / A - F * F - F / r
        else:                                                                 # the standard law without any level
            m = r * (1 - A) / 2
            dA = -8 * np.pi * r * rho_of(p) + 2 * m / r ** 2
            want = (m + 4 * np.pi * r ** 3 * p) / (r * (r - 2 * m))
            dF = 0.0
            F = want
            both = rho_of(p) + p
        return [dA, dF, -both * F, F]
    edge = lambda r, y: y[2] - 1e-9 * pc
    edge.terminal = True
    s = solve_ivp(rhs, (start, 10), [1 - a2 * start ** 2, f2 * start, pc - 2 * np.pi / 3 * (rc + pc) * (rc + 3 * pc) * start ** 2, 0.0], events=edge,
                  method="DOP853", rtol=max(1e-11, 1e-15 * level), atol=1e-13)
    R, (A, F) = s.t[-1], s.y[:2, -1]
    if not trace_free:
        F = (1 - A) / 2 / (A * R)
    return dict(radius=float(R), weight=float(R * (1 - A) / 2), slope_outside=float(F * R * A * 2 / (1 - A)))


def bending(M, b):
    """light past a load M, nearest at r0 = b, by the outside law A = N^2 = 1 - 2M/r"""
    f = lambda t: 2 / np.sqrt(1 - 2 * M / b * (1 + np.sin(t) + np.sin(t) ** 2) / (1 + np.sin(t)))
    return quad(f, 0, np.pi / 2, epsabs=1e-12, epsrel=1e-12, limit=400)[0] - np.pi


plain = star(0.0, False)
stars = []
for level in LEVELS:
    s = star(level, True)
    s.update(level=level, misses=max(abs(s["radius"] / plain["radius"] - 1), abs(s["weight"] / plain["weight"] - 1), abs(s["slope_outside"] - 1)),
             bending_misses=abs(bending(s["weight"], 100 * plain["radius"]) / bending(plain["weight"], 100 * plain["radius"]) - 1))
    stars.append(s)
    print(f"star, even level {level:.0e}: radius {s['radius']:.9f}, weight {s['weight']:.9f}, misses the standard star by {s['misses']:.1e}, light's bending by {s['bending_misses']:.1e}")
out["star"] = dict(standard=plain, rows=stars, light_bent_by=bending(plain["weight"], 100 * plain["radius"]))

# ------------------------------------------------------------------ part 3
Om, Or = 0.315, 9.2e-5
H2 = lambda a: Om / a ** 3 + Or / a ** 4 + 1 - Om - Or
grow = []
for level in LEVELS:
    f = lambda x, y: [-3 * (((Om * np.exp(-3 * x) + Or * np.exp(-4 * x)) + level) + (Or * np.exp(-4 * x) / 3 - level))]
    miss = 0.0
    for end in (np.log(1 / 1100), np.log(3.0)):
        s = solve_ivp(f, (0, end), [1.0], method="DOP853", rtol=max(1e-12, 1e-15 * level), atol=max(1e-14, 1e-15 * level),
                      dense_output=True)
        x = np.linspace(0, end, 400)
        miss = max(miss, abs(s.sol(x)[0] / H2(np.exp(x)) - 1).max())
    grow.append(dict(level=level, misses=float(miss)))
    print(f"growth, even level {level:.0e} of today's whole: the rate squared misses the standard one by {miss:.1e}")
out["growth"] = grow
json.dump(out, open(os.path.join(HERE, "out", "floor.json"), "w"), indent=1)
