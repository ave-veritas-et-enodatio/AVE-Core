"""What is left of the offset when the voxels are not held fast but loaded with lumps, linked to one another, or both. Lines Q545 to
Q547. (The slow waves of line Q544 are in st_strain.py, the net's sound is checked in st_check.py.)

A voxel's place is U = 3/A times the sum over its own piece of boundary of (outward direction x move), A being its surface; a gap's
place is defined in the same way. A link ties the places of two neighbors with a spring K that resists every direction alike; a lump
is a mass m that goes with a place. K is in the stiffness of the boundary over R squared, m in the boundary's mass per surface times R
squared, speeds in X = the root of stiffness over mass, over R.

The offset is worked as in ../tremble/tm_offset.py, first way: the slope of the ripples' half quanta with the voxels' share, along films
of constant bend, with tm_sums.py's count without an edge.

Swapping voxels and gaps turns the offset round. A covering is not quite alike on both sides, so each offset is worked twice, once with
the parts of voxels and gaps swapped, and half the difference is kept. The half sum, which should be nought, is kept too.

Usage: st_hold.py matrices <grid> <m> <part> <of>     each phase on both films, on the slowest 300 ripples and the places themselves
       st_hold.py offsets  <grid> <m> <part> <of> [1]     reads those and works the offsets for many lumps and links, or for a few
Writes <arguments>.npz or .json in the current folder."""
import glob, itertools, json, math, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tremble"))
from tm_shake import balanced_right, places                 # noqa: E402
from tm_film import Ripples, carried                        # noqa: E402

SHARE = .02
KEEP = 300


def neighbors(s, spots):
    """The repeats in which the four neighbors of the first of two places lie."""
    shifts = np.array(list(itertools.product(range(-2, 3), repeat=3)))
    far = np.linalg.norm(spots[1] + shifts @ s.A - spots[0], axis=1); o = np.argsort(far, kind="stable")[:4]
    assert np.allclose(far[o], math.sqrt(3) * s.R, rtol=1e-6), far[o] / s.R
    return shifts[o]


def tie(s, spots, k):
    """The links of one net as a matrix between its two places in the repeat, for links of strength one."""
    f = np.exp(1j * (neighbors(s, spots) @ s.A) @ k).sum()
    return np.kron(np.array([[4, -f], [-np.conj(f), 4]]), np.eye(3))


def whole(w, k):
    """For a film of constant bend: L, whose square is the ripples' matrix in the stiffness over the boundary's mass, the places of
    voxels and of gaps, and the links of strength one between voxels and between gaps."""
    f = w.f; r = Ripples(w, "four"); q = sp.diags(1 / r.root)
    L = (q @ (w.flat(k) - sp.diags(4 * w.H0 ** 2 * f.mass - 2 * f.bend)) @ q * w.R ** 2).tocsc()
    B = [6 / f.A.sum() * w.R * r.holds(k, False, (side,)) for side in (0, 1)]      # a repeat holds two voxels; U over R for a move over R
    return (L + L.conj().T) / 2, B, [tie(w, spots, k) for spots in (r.voxels, r.gaps)]


def small(w, k, keep=KEEP):
    """The same on the slowest ripples and the places themselves."""
    L, B, T = whole(w, k)
    if L.shape[0] < (1500 if keep > 100 else 1000):
        v = la.eigh((L @ L).toarray(), subset_by_index=[0, keep - 1])[1]
    else:
        v = eigsh(L, min(keep, 240), sigma=-.0123, v0=np.cos(3 * w.x @ w.B[0] + 1) + .3 + 0j)[1]
        v = la.qr(v, mode="economic")[0]
    rest = np.concatenate(B, 1); rest = rest - v @ (v.conj().T @ rest)
    u, size, _ = la.svd(rest, full_matrices=False); v = np.concatenate([v, u[:, size > 1e-9 * size[0]]], 1)
    Lv = L @ v; Q = Lv.conj().T @ Lv
    return (Q + Q.conj().T) / 2, np.array([v.conj().T @ b for b in B]), np.array(T)


def matrices(grid, m, part, of):
    s = balanced_right(grid); out = {}
    points = places(m)
    for sign in (1, -1):
        w = carried(s, s.share + sign * SHARE)
        for n in range(part, len(points), of):
            tag = "%+d_%d_" % (sign, n)
            out.update({tag + x: y for x, y in zip("QBT", small(w, points[n][0]))}); out[tag + "times"] = points[n][1]
        out["%+d_bend" % sign] = w.H0 * w.R
    out["surface"] = s.f.A.sum() / 2 / s.R ** 2
    np.savez("matrices_%d_%d_%d_%d.npz" % (grid, m, part, of), **out)


def rates(Q, B, T, links, lumps, want=240):
    """The slowest rates with links and lumps on voxels and on gaps. A link of infinite strength holds its net fast."""
    Q = Q.copy(); fast = []
    for b, t, K in zip(B, T, links):
        if math.isinf(K):
            fast.append(b)
        elif K:
            Q = Q + K * b @ t @ b.conj().T
    V = np.concatenate([math.sqrt(m) * b for b, m in zip(B, lumps)], 1)
    if any(lumps):
        u, size, _ = la.svd(V, full_matrices=False)
        turn = lambda A: A + u @ ((1 / np.sqrt(1 + size ** 2) - 1)[:, None] * (u.conj().T @ A))
        Q = turn(turn(Q).conj().T); fast = [turn(b) for b in fast]
    if fast:
        c, size, _ = la.svd(np.concatenate(fast, 1), full_matrices=False); c = c[:, size > 1e-7 * size[0]]
        free = la.null_space(c.conj().T); Q = free.conj().T @ Q @ free
    Q = (Q + Q.conj().T) / 2
    return np.sqrt(np.clip(la.eigvalsh(Q, subset_by_index=[0, min(want, len(Q)) - 1]), 0, None))


def edgeless(w, times, N, p=3):
    """Half the sum of the rates for each voxel with a count that has no edge, as in tm_sums.py."""
    from scipy.optimize import brentq
    F = lambda top: np.exp(-(w / top) ** p) * times[:, None]
    zero, one = math.gamma(1 / p) / p, math.gamma(2 / p) / p
    top = brentq(lambda top: F(top).sum() - 2 * N, 1, w.max())
    return (w * F(top)).sum() / 4 * zero ** 2 / (2 * one)


class Films:
    """Everything the runs of "matrices" have left behind for one covering and one set of phases."""

    def __init__(self, grid, m, folder="."):
        self.runs = [np.load(f) for f in glob.glob(os.path.join(folder, "matrices_%d_%d_*.npz" % (grid, m)))]
        first = self.runs[0]
        self.surface = float(first["surface"]); self.turn = (float(first["+1_bend"]) - float(first["-1_bend"])) / 2 / SHARE
        self.at = {}
        for d in self.runs:
            for key in d.files:
                if key.endswith("_Q"):
                    sign, n, _ = key.split("_"); self.at[int(sign), int(n)] = [d[key[:-1] + x] for x in ("Q", "B", "T", "times")]
        self.count = len(self.at) // 2
        assert sorted(self.at) == sorted((s, n) for s in (1, -1) for n in range(self.count))

    def offset(self, links, lumps, numbers=(10, 20, 30, 40)):
        """The average bend left over, times the stillness, for each number of ripples a voxel; positive where the voxels swell."""
        half = {}
        for sign in (1, -1):
            sets = [self.at[sign, n] for n in range(self.count)]
            t = np.array([float(x[3]) for x in sets]); w = np.array([rates(x[0], x[1], x[2], links, lumps) for x in sets])
            half[sign] = [edgeless(w, t / t.sum(), N) for N in numbers]
        return [-(a - b) / 2 / SHARE / (4 * abs(self.turn) * self.surface) for a, b in zip(half[1], half[-1])]


OUT = 7.683 / 3                                             # the boundary's mass that goes with a voxel's place, outward moves only
WAYS = [np.array(d) / np.linalg.norm(d) for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1))]


class Sound:
    """How fast the net's three long waves run, in X, taken at a phase of 0.1 over R along three directions."""

    def __init__(self, grid, phase=.1):
        s = balanced_right(grid); self.phase = phase; self.at = [small(s, phase / s.R * d, 60) for d in WAYS]

    def speeds(self, links, lumps):
        return [(rates(Q, B, T, links, lumps, 3) / self.phase).tolist() for Q, B, T in self.at]

    def link(self, speed, lump, both):
        """The weakest links with which none of the three runs slower than the given speed. By head it is (OUT + lump) speed^2 over 2
        for links on the voxels alone and over 4 for links on both."""
        K = (OUT + lump) * speed ** 2 / (4 if both else 2)
        for _ in range(30):
            slowest = min(map(min, self.speeds((K, K if both else 0), (lump, 0))))
            K *= (speed / slowest) ** 2
            if abs(slowest / speed - 1) < 1e-4:
                return K
        raise ValueError((speed, lump, both, slowest))


SPEEDS_ONE, SPEEDS_BOTH = (.5, 1, 2, 4), (.5, 1, 2)
LUMPS_ALONE = (1, 2, 4, 8, 12, 16, 30, 60, 120, 250, 1000, 1e4)
LUMPS_LINKED = (2, 4, 8, 15, 30, 45, 60, 90, 120, 250, 500, 1000)
NUMBERS = (7, 10, 17, 20, 27, 30, 37, 40)


def offsets(grid, m, part, of, few=0):
    f = Films(grid, m); heard = Sound(grid); inf = math.inf
    jobs = [("held", 0, 0), ("nothing", 0, 0)] + [("lumps", 0, x) for x in LUMPS_ALONE] + [("links on voxels", v, 0) for v in SPEEDS_ONE]
    jobs += [("links on both", v, x) for v in SPEEDS_BOTH for x in LUMPS_LINKED]
    if few:                                                 # what the test lines need, for finer coverings and other sets of phases
        jobs = [("held", 0, 0), ("links on voxels", 1, 0)] + [("lumps", 0, x) for x in (4, 8, 12, 16)] + [("links on both", 1, x) for x in (15, 30, 45, 60, 90, 120)]
    rows = []
    for kind, speed, lump in jobs[part::of]:
        K = heard.link(speed, lump, kind == "links on both") if speed else 0
        links = {"held": (inf, 0), "links on voxels": (K, 0), "links on both": (K, K)}.get(kind, (0, 0))
        one, two = (np.array(f.offset(l, x, NUMBERS)) for l, x in ((links, (lump, 0)), (links[::-1], (0, lump))))
        rows.append({"kind": kind, "speed": speed, "lump": lump, "link": K, "offset": ((one - two) / 2).tolist(), "covering": ((one + two) / 2).tolist()})
        print(kind, "speed", speed, "lump", lump, "link %.5g" % K, "offset", np.round((one - two) / 2, 4).tolist(), "covering", np.round((one + two) / 2, 4).tolist(), flush=True)
    return {"grid": grid, "m": m, "numbers": NUMBERS, "surface": f.surface, "rows": rows}


if __name__ == "__main__":
    a = sys.argv[1:]; run = {"matrices": matrices, "offsets": offsets}[a[0]]
    result = run(*[int(x) for x in a[1:]])
    if a[0] != "matrices":
        json.dump(result, open("_".join(a) + ".json", "w"), indent=1)
