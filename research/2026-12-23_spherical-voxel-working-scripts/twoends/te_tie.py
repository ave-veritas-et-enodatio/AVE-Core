"""Q1820: what ties a line's end to a partner's end, and what does a partner's end cost?

The partner's end rests at a corner in the middle of a ball of foam, its turn goes out freely. The line's end runs through the
ball (voxels outside it are shut). Asked for: its lowest level with and without the partner's end, and the hold on the four
voxels round the corner at which a level first drops below the lowest level of the whole foam alone. The shut outside makes the
hold too large by a share that falls as the radius to the power 1.732 (a half unit's lowest wave), which is taken off.
The cost: rings that hold as K (1 - cos), a partner's end and its opposite far apart, at rest; the pull between the two and the
box that repeats are taken off with the law for small turns.
Usage: te_tie.py <foam> <voxels or cells> <crossings: alike or area> <corners> <radius> [more radii]. Writes out/tie_<foam>_<crossings>.json."""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import minimize

import te_common as te

EWALD = 2.837297479                                             # a charge in a cube that repeats, with an even background


def far_corner(foam, c):
    off = foam.middle - foam.middle[c]
    off -= foam.side * np.round(off / foam.side)
    return int(np.argmax(np.linalg.norm(off, axis=1)))


def carried(foam, field, links, start, goal):
    """Phases of all walls with a partner's end at `goal` and its opposite at `start`, and the string between."""
    _, before = te.graph.dijkstra(links, indices=start, return_predecessors=True)
    b, fs, ss = goal, [], []
    while b != start:
        a = before[b]
        f = next(f for f in foam.seams[a] if f in foam.seams[b])
        fs.append(f)
        ss.append(foam.d2[a, f])
        b = a
    s = np.zeros(foam.ns)
    np.add.at(s, fs, ss)
    return field.shift(np.array(fs), np.array(ss)), s


def inside(foam, c, radius):
    off = foam.pts - foam.middle[c]
    off -= foam.side * np.round(off / foam.side)
    return np.nonzero(np.linalg.norm(off, axis=1) < radius)[0]


def ball(foam, keep, t, phase):
    """The hops of a line's end between the voxels of a ball."""
    a, b = foam.ends.T
    H = sp.csr_matrix((-t * np.exp(1j * phase), (b, a)), shape=(foam.n, foam.n))
    return (H + H.getH())[keep][:, keep].tocsc()


def hold(H, four, level):
    """The hold on each of the four voxels at which a level comes down to `level`."""
    solve = spla.splu(H - level * sp.identity(H.shape[0], format="csc", dtype=complex))
    rhs = np.zeros((H.shape[0], 4), complex)
    rhs[four, range(4)] = 1
    g = solve.solve(rhs)[four]
    return 1 / np.linalg.eigvalsh((g + g.conj().T) / 2)[-1]


def lowest(H, below):
    return float(spla.eigsh(H, k=1, sigma=below, which="LM", return_eigenvectors=False, tol=1e-10)[0])


def cost(foam, a, s, K, c, far):
    """Energy of the two at rest with rings K (1 - cos), the same for small turns only, and whether both stay at their corners."""
    d1, dT = foam.d1, foam.d1.T.tocsr()

    def energy(x):
        turn = d1 @ x
        return float((K * (1 - np.cos(turn))).sum()), dT @ (K * np.sin(turn))

    got = minimize(energy, a, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxfun=6000, ftol=1e-15, gtol=1e-7, maxcor=30))
    turn = d1 @ got.x
    out = foam.d2 @ (turn - te.TURN * np.rint(turn / te.TURN)) / te.TURN
    stays = bool(abs(out[c] - 1) < 1e-6 and abs(out[far] + 1) < 1e-6)
    ends = [int(x) for x in np.nonzero(np.abs(out) > .5)[0]]
    return float(got.fun), 0.5 * float((K * (d1 @ a - te.TURN * s) ** 2).sum()), stays, len(ends), float(np.abs(got.jac).max())


if __name__ == "__main__":
    name, size, kind, tries = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    radii = [float(x) for x in sys.argv[5:]]
    foam = te.Foam(*(te.kelvin(size) if name == "Kelvin" else te.evened(size, int(name))))
    t = foam.crossing(kind == "area")
    field, links = te.Field(foam), te.along_seams(foam)
    G = spla.splu(foam.corner_net()[1:, 1:])                    # turn spreads along seams; one corner is held at nought
    whole = np.arange(foam.n)
    floor = -np.bincount(foam.ends.ravel(), np.repeat(t, 2)).max() - .1
    bottom = lowest(ball(foam, whole, t, np.zeros(foam.nw)), floor)     # the foam alone
    K = foam.coil / foam.coil.mean()
    rng = np.random.default_rng(3)
    rows = []
    for c in rng.choice(foam.nc, tries, replace=False):
        c = int(c)
        far = far_corner(foam, c)
        a, s = carried(foam, field, links, far, c)
        row = {"with a partner's end and its opposite in the box, lowest level higher by": lowest(ball(foam, whole, t, a), floor) - bottom, "hold needed": {}, "hold needed without a partner's end": {}}
        for r in radii:
            keep = inside(foam, c, r)
            four = np.searchsorted(keep, foam.voxels[c])
            row["hold needed"]["radius %g" % r] = hold(ball(foam, keep, t, a), four, bottom)
            row["hold needed without a partner's end"]["radius %g" % r] = hold(ball(foam, keep, t, 0 * a), four, bottom)
        for key, power in (("hold needed", 3 ** .5), ("hold needed without a partner's end", 1.)):
            y = list(row[key].values())
            row[key]["endless foam"] = float(np.polyfit(np.array(radii) ** -power, y, 1)[1])
        real, small, stays, ends, rest = cost(foam, a, s, K, c, far)
        alone = []
        for x in (c, far):                                      # small turns, one end alone in an endless foam
            q = np.full(foam.nc, -1 / foam.nc)
            q[x] += 1
            lam = np.r_[0, G.solve(q[1:])]
            alone.append(0.5 * te.TURN ** 2 * float(lam[x] - lam.mean() + EWALD / (4 * np.pi * foam.side)) / foam.coil.mean())
        row["cost, in what holds a ring"] = {"pair in the box": real, "small turns only, pair in the box": small, "small turns only, each alone": alone,
                                             "one end alone": (real - small + sum(alone)) / 2, "both stay at their corners": stays, "ends found": ends, "rest force": rest}
        rows.append(row)
    data = {"voxels": foam.n, "side": foam.side, "crossings": kind, "lowest level of the foam alone": bottom, "corners": rows}
    te.save("tie_%s_%s.json" % (name, kind), data)
    key = "with a partner's end and its opposite in the box, lowest level higher by"
    print(name, kind, "voxels", foam.n, "bottom %.4f" % bottom, "| with the two in it higher by at least %.4f" % min(x[key] for x in rows))
    for k in ("hold needed", "hold needed without a partner's end"):
        print("  ", k, {r: ["%.2f" % f([x[k][r] for x in rows]) for f in (min, np.median, max)] for r in rows[0][k]})
    price = [x["cost, in what holds a ring"] for x in rows]
    print("   one partner's end costs", ["%.2f" % f([p["one end alone"] for p in price]) for f in (min, np.median, max)], "| stays", [p["both stay at their corners"] for p in price], "ends", [p["ends found"] for p in price], "| small turns only %.2f" % np.median([p["small turns only, each alone"][0] for p in price]))
