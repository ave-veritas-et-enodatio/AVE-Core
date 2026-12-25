"""How far the electron falls behind when the boundary shakes, with the ripples' own rates counted. Line Q548.

The electron's wave gives a ripple to the boundary and takes it back. To second order its level moves, for each ripple q, by
    a_q^2 { <n| H2 |n> + sum over m |<m| H1 |n>|^2 [ (1 - f_m) / (E_n - E_m - w_q) + f_m / (E_n - E_m + w_q) ] },
with H1 and H2 the first and half the second change of the rate with the ripple's size, f the half-full sea, w_q the ripple's own rate
and a_q^2 its mean square size at rest, one over 2 S rate. With w_q = 0 this is the average level on shapes that stand still.

The wave goes along with the points of the boundary: its two numbers at a point are kept as the point moves outward, divided by the
root of the surface round the point.

The four waves nearest to nought are left out of the sum. A ripple couples them in two ways. It may change the average bend: for one
repeat alone that is the shaking of the weight, not of the speed. Or it may change the top speed along some line in proportion to its
size: that part of the coupling falls with the electron's wave number and so drops out for a slow electron. ../tremble/tm_shapes.py took
the mean of the speed squared on whole films, which counts the second kind; "speed's own swing" below is what has to be taken off here
to compare.

own: the same sum for a wave that stands still, half the difference between the wave whose spin points the same way everywhere and the
one whose spin turns with the outward direction. That is what the ripples add to the electron's weight directly, bend and steps together.

Usage: st_lag.py <grid> <ripples> <waves of each kind> <held> <way 0 to 2>      one direction of the electron's wave
       st_lag.py own <grid> <ripples> <waves of each kind> <held>               the level at rest
       st_lag.py together                                                       averages the three ways and prints
<held> is voxels, both, none, or linked: links and lumps as given in LINKED. Writes lag_<arguments>.json in the current folder. Levels
in the electron's speed on the boundary over R."""
import glob, json, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tremble")]
from tm_shake import film, slowest                         # noqa: E402
from tm_shapes import moved                                # noqa: E402
from st_hold import whole                                  # noqa: E402

SPIN = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
SPEEDS = (0., .00666, .0666, .333, .666, 1.332, 2., 6.66, 1e6)             # ripples' speed X over the electron's on the boundary
LINKED = (11.9, 45.)                                                       # the link on voxels and gaps alike, and the lump on voxels


def turner(s, k):
    """The electron's rate between the two numbers at each point, divided by the roots of the surface round the points, times R."""
    f = s.f; n = f.n; rows, cols, vals = [], [], []
    ph = np.exp(1j * (s.S @ s.A) @ k)
    for b in range(3):
        step = -1j * np.einsum("ti,iab->tab", np.cross(f.nt, f.g[b]), SPIN) * (f.A / 3)[:, None, None]
        for a in range(3):
            block = step * (ph[:, a].conj() * ph[:, b])[:, None, None]
            for i in (0, 1):
                for j in (0, 1):
                    rows.append(2 * f.T[:, a] + i); cols.append(2 * f.T[:, b] + j); vals.append(block[:, i, j])
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (2 * n, 2 * n)) + sp.diags(np.repeat(f.H, 2))
    q = sp.diags(np.repeat(1 / np.sqrt(f.mass), 2))
    return (q @ M @ q).tocsr() * s.R


def waves(s, k, want):
    """Levels and waves, smooth ones only, from the lowest of each of the two kinds; one row for each point and part."""
    _, U, _, W, M = s.waves(k, want)
    zero = np.zeros_like(M)
    E, Y = la.eigh(np.block([[zero, M.conj().T], [M, zero]]))
    psi = np.concatenate([U, W], 2) @ Y * np.sqrt(s.f.mass)[:, None, None]
    return E * s.R, psi.reshape(-1, psi.shape[2])


def linked(s, count):
    """Squared rates and shapes of the slowest ripples alike in every repeat, with links on both nets and a lump on every voxel."""
    K, lump = LINKED
    L, B, T = whole(s, np.zeros(3)); L, B, T = L.toarray().real, [b.real for b in B], [t.real for t in T]
    Q = L @ L + K * sum(b @ t @ b.T for b, t in zip(B, T))
    e, y = la.eigh(Q, np.identity(len(Q)) + lump * B[0] @ B[0].T, subset_by_index=[0, count - 1])
    return e, y / np.sqrt(s.f.mass)[:, None]


def lag(grid, count, want, held, way, phase=.1, size=.02):
    b, push = film(grid, 0.); s = b.film
    e, u = linked(s, count) if held == "linked" else slowest(b, push, np.zeros(3), count, held, shapes=True)
    keep = np.flatnonzero(e > 1e-2); rate = np.sqrt(e[keep])
    a = size * s.R / abs(u[:, keep]).max(0)                                # the largest move is 0.02 R
    k = phase / s.R * np.eye(3)[way]
    E, psi = waves(s, k, want); H0 = turner(s, k)
    four = np.argsort(abs(E))[:4]; low, high = (four[np.sign(E[four]) == z] for z in (-1, 1)); assert len(low) == len(high) == 2
    rest = np.setdiff1d(np.arange(len(E)), four); f = E[rest] < 0
    v0 = float(E[high].mean() / phase); weight = 1 / (2 * rate)            # mean square size at rest, times the stillness
    out = {"grid": grid, "points": int(s.f.n), "held": held, "waves": want, "phase": phase, "way": way, "rates": rate.tolist(), "speed": v0,
           "the same from the matrix": float(np.mean([(psi[:, n].conj() @ (H0 @ psi[:, n])).real for n in high]) / phase), "next level": float(np.sort(abs(E))[4]),
           "fixed": [], "steps": {str(x): [] for x in SPEEDS}, "swing": [], "bend": [], "surface": []}
    for i, q in enumerate(keep):
        small = a[i] / s.R ** 2                                            # a size of one is 1 over the repeat, in voxel radii
        t = [moved(s, x * a[i] * u[:, q]) for x in (1, -1)]
        up, down = (turner(x, k) for x in t)
        fixed, same, other, steps = 0., 0., 0., dict.fromkeys(SPEEDS, 0.)
        for ends, sign in ((high, 1), (low, -1)):
            v = psi[:, ends]
            first = psi.conj().T @ ((up - down) @ v) / 2 / small
            fixed += sign * np.einsum("aw,aw->w", v.conj(), (up + down - 2 * H0) @ v).real.mean() / 2 / small ** 2
            same += (abs(first[ends]) ** 2).sum() / 4 / phase ** 2; other += (abs(first[np.setdiff1d(four, ends)]) ** 2).sum() / 4 / phase ** 2
            for c, n in enumerate(ends):
                d = E[n] - E[rest]; m = abs(first[rest, c]) ** 2
                for x in SPEEDS:
                    steps[x] += sign / 2 * float(m @ np.where(f, 1 / (d + x * rate[i]), 1 / (d - x * rate[i])))
        bend = (t[0].f.H.sum() / t[0].area - t[1].f.H.sum() / t[1].area) / 2 * s.R / small
        lost = -weight[i] / (2 * phase) / v0                               # both ends together make twice the phase times the speed
        out["fixed"].append(fixed * lost); [out["steps"][str(x)].append(z * lost) for x, z in steps.items()]
        if bend ** 2 * weight[i] > 1e-6:                                   # a ripple alike in all directions: the rest is the average bend's
            other = 0.
        out["swing"].append(float((same + other) * weight[i] / 2 / v0 ** 2)); out["bend"].append(float(bend ** 2 * weight[i]))
        out["surface"].append(float((t[0].area + t[1].area - 2 * s.area) / 2 / s.area / small ** 2 * weight[i]))
    return out


def own(grid, count, want, held, size=.02):
    b, push = film(grid, 0.); s = b.film; f = s.f
    e, u = linked(s, count) if held == "linked" else slowest(b, push, np.zeros(3), count, held, shapes=True)
    keep = np.flatnonzero(e > 1e-2); rate = np.sqrt(e[keep]); a = size * s.R / abs(u[:, keep]).max(0); k = np.zeros(3)
    E, psi = waves(s, k, want); H0 = turner(s, k)
    rest = np.setdiff1d(np.arange(len(E)), np.argsort(abs(E))[:4]); full = E[rest] < 0
    root = np.sqrt(f.mass / s.area)[:, None, None]
    ends = [(root * z).reshape(-1, 2) for z in (np.tile(np.eye(2), (f.n, 1, 1)), np.einsum("ai,ixy->axy", f.D, SPIN))]
    out = {"grid": grid, "held": held, "waves": want, "rates": rate.tolist(), "bend": [], "level": {str(x): [] for x in SPEEDS}}
    for i, q in enumerate(keep):
        small = a[i] / s.R ** 2; weight = 1 / (2 * rate[i]); t = [moved(s, x * a[i] * u[:, q]) for x in (1, -1)]
        up, down = (turner(x, k) for x in t); level = dict.fromkeys(SPEEDS, 0.)
        for v, sign in zip(ends, (1, -1)):
            m = (abs(psi[:, rest].conj().T @ ((up - down) @ v) / 2 / small) ** 2).mean(1)
            still = np.einsum("aw,aw->w", v.conj(), (up + down - 2 * H0) @ v).real.mean() / 2 / small ** 2
            for x in SPEEDS:
                level[x] += sign / 2 * (still + float(m @ np.where(full, 1 / (x * rate[i] - E[rest]), 1 / (-E[rest] - x * rate[i]))))
        for x in SPEEDS:
            out["level"][str(x)].append(level[x] * weight)
        out["bend"].append(float((t[0].f.H.sum() / t[0].area + t[1].f.H.sum() / t[1].area - 2 * f.H.sum() / s.area) / 2 * s.R / small ** 2 * weight))
    return out


def together():
    top = 2 * np.array([10, 20, 30, 40]); sets = {}
    for name in sorted(glob.glob("lag_[0-9]*_*_*_*_[012].json")):
        sets.setdefault(name.rsplit("_", 1)[0][4:], []).append(json.load(open(name)))
    out = {}
    for name, runs in sets.items():
        if len(runs) < 3:
            continue
        mean = lambda key: np.mean([key(r) for r in runs], 0); c = lambda v: np.cumsum(v)[np.minimum(top, len(v)) - 1].tolist()
        fixed = mean(lambda r: r["fixed"]); row = {"points": runs[0]["points"], "ripples": len(fixed), "speed": [r["speed"] for r in runs], "speed from the matrix": [r["the same from the matrix"] for r in runs],
               "next level": min(r["next level"] for r in runs), "surface gained": c(mean(lambda r: r["surface"])), "speed's own swing": c(mean(lambda r: r["swing"])), "slowed, X/v": {}}
        for x in runs[0]["steps"]:
            row["slowed, X/v"][x] = c(fixed + mean(lambda r: r["steps"][x]))
        row["slowed, by way, X/v 0.666"] = [c(np.array(r["fixed"]) + np.array(r["steps"]["0.666"])) for r in runs]
        out[name] = row
        print(name, {k: (np.round(v, 4).tolist() if isinstance(v, list) else v) for k, v in row.items() if k != "slowed, X/v"})
        for x, v in row["slowed, X/v"].items(): print("    X/v", x, np.round(v, 4).tolist())
    for name in sorted(glob.glob("lag_own_*.json")):
        r = json.load(open(name)); c = lambda v: np.cumsum(v)[np.minimum(top, len(v)) - 1].tolist()
        out[name[4:-5]] = {"bend": c(r["bend"]), "level, X/v": {x: c(v) for x, v in r["level"].items()}}
        print(name[4:-5], "bend", np.round(c(r["bend"]), 4).tolist())
        for x, v in r["level"].items(): print("    X/v", x, np.round(c(v), 4).tolist())
    json.dump(out, open("lag_together.json", "w"), indent=1)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "together":
        together()
    elif a[0] == "own":
        json.dump(own(*[x if x.isalpha() else int(x) for x in a[1:]]), open("lag_" + "_".join(a) + ".json", "w")); print("lag", *a)
    else:
        json.dump(lag(*[x if x.isalpha() else int(x) for x in a]), open("lag_" + "_".join(a) + ".json", "w")); print("lag", *a)
