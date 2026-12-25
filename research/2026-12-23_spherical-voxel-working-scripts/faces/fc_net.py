"""The wall of two-ended pieces on the four-port net itself. Lines Q558 and Q559, fixed at b608dae1.

Twenty pieces a voxel stand across the level boundary, spread evenly from places drawn by lot (each stands at the middle of the share of the
surface that is nearest to it). Ends A lie on the voxels' side, ends B on the gaps' side, 0.155 R off the middle. Springs, all at rest: like end
to like end of every piece whose share touches one's own (1), crossed to the same pieces, and through the piece itself (1).

lined   half quanta for each voxel with all heavy ends on the voxels' side, on the gaps' side, in twenty drawings by lot (a coin for each piece),
        with the two voxels of a repeat lined up opposite ways, and with each single piece of the lined-up boundary turned over.
bend    the pull that the trembling puts on every spring, for heavy ends on either side, and where the points then come to rest. A spring of
        strength k and length L along n whose ends tremble against each other with mean squares C pulls with
        k / 2 L times { n (tr C - n C n) + 2 (C n less its part along n) }.
        The average bend is the average of K times the outward move of the pieces' middles. C is that times R S. Added after: how much of the
        bend a wall with these neighbors takes on under an even push for a bend, against a wall that flows.
slope   checks the pulls against the change of the half quanta when all points are moved a little.
flow    added after Q559 had failed: the same half quanta for a wall that flows. The boundary is moved outward by h along its own normals, where
        it has the bend M = 2 K h / (1 + K h^2) (the two bends added, counted as positive where voxels bulge) and 1 + K h^2 times the surface,
        and the pieces are spread afresh there. So they may change neighbors, and all strain in the plane of the wall is gone but for what the
        bend itself asks: the springs in the gaps' face are longer than at rest by M times 0.155 R / 2, those in the voxels' face shorter.
        "push" is the change of (heavy on the voxels' side less heavy on the gaps' side) / 2 with the whole of M over the surface.
even    added after: what the same push is on a wall with six neighbors all round, by waves, if it is rolled up (c), and if a wall bent like a
        saddle, whose springs are at rest there, is moved outward with every piece keeping its neighbors.

Usage: fc_net.py lined <seed> <crossed in per cent> | bend <seed> <crossed in per cent> [phases a side, 4] | slope <seed> |
       flow <seed> <crossed in per cent> | even <crossed in per cent> | together
Writes net_<arguments>.json in the current folder. Lengths in R, strengths in that of a spring from like end to like end, weights in the mean
weight of an end."""
import glob, itertools, json, math, os, sys

import numpy as np
import scipy.linalg as la
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "still"), os.path.join(HERE, "..", "tremble")]
from tm_shake import balanced_right                        # noqa: E402
from tm_film import Ripples, Surface                       # noqa: E402

GRID, EACH, OFF, HEAVY, LIGHT = 28, 20, .155, 4 / 3, 2 / 3
NEAR = np.array(list(itertools.product((-1, 0, 1), repeat=3)))


class Net:
    def __init__(self, seed, cross, phases=4, out=0.):
        s = balanced_right(GRID); s.newton(True); f = Surface(s.normals(), s.T, s.X(), None, None); R = s.R
        self.x, self.D, self.cell, part, K = s.x / R, f.D, s.A / R, f.mass / R ** 2, f.bend / f.mass * R ** 2
        self.x, part, K = self.x + out * self.D, part * (1 + K * out ** 2), K / (1 + K * out ** 2); M = 2 * K * out; self.bent = float(part @ M)   # M over the whole repeat
        dice = np.random.default_rng(seed); P = 2 * EACH; at = dice.choice(len(part), P, replace=False, p=part / part.sum())
        y = self.x[at]
        for _ in range(400):                                                   # each piece goes to the middle of its share, until all rest
            own, shift = self.nearest(y); where = self.x - shift @ self.cell
            new = np.array([np.average(where[own == p], axis=0, weights=part[own == p]) for p in range(P)])
            if abs(new - y).max() < 1e-6: break
            y = new
        at = np.array([np.flatnonzero(own == p)[((where[own == p] - y[p]) ** 2).sum(1).argmin()] for p in range(P)])
        own, shift = self.nearest(self.x[at]); self.at, self.P = at, P
        self.share = np.bincount(own, part, P); self.K = np.bincount(own, part * K, P) / self.share; M = np.bincount(own, part * M, P) / self.share
        pairs = set()
        for a, b in ((0, 1), (1, 2), (2, 0)):
            i, j = s.T[:, a], s.T[:, b]; n = shift[j] + s.S[:, b] - shift[i] - s.S[:, a]
            for p, q, m in zip(own[i], own[j], n):
                if p != q or m.any(): pairs.add((p, q, *m) if (p, q) < (q, p) else (q, p, *(-m)))
        self.pairs = sorted(pairs); far = max(np.linalg.norm(self.x[at[q]] + np.array(m) @ self.cell - self.x[at[p]]) for p, q, *m in self.pairs); assert far < 1.3, far
        n = self.D[at]; ends = np.concatenate([self.x[at] - OFF * n, self.x[at] + OFF * n]); rows = []
        for p, q, *m in self.pairs:
            rows += [(p, q, m, 1.), (P + p, P + q, m, 1.), (p, P + q, m, cross), (P + p, q, m, cross)]
        rows += [(p, P + p, [0, 0, 0], 1.) for p in range(P)]
        self.i, self.j = np.array([r[0] for r in rows]), np.array([r[1] for r in rows]); self.step = np.array([r[2] for r in rows]) @ self.cell; self.k = np.array([r[3] for r in rows])
        self.ends = ends; self.rest = np.linalg.norm(self.along(ends), axis=1)
        self.rest *= 1 - np.where((self.i < P) == (self.j < P), np.where(self.i < P, -1, 1), 0) * OFF * (M[self.i % P] + M[self.j % P]) / 4
        u = (np.arange(phases) + .5) / phases; back = 2 * math.pi * np.linalg.inv(self.cell).T
        self.phases = np.array([v for v in itertools.product(u, repeat=3) if v[2] < .5]) @ back; self.net = s

    def nearest(self, y):
        """For every point of the covering the piece nearest to it, and by how many repeats that piece has to be moved to be there."""
        tree = cKDTree((y[None] + (NEAR @ self.cell)[:, None]).reshape(-1, 3)); at = tree.query(self.x)[1]
        return at % len(y), NEAR[at // len(y)]

    def along(self, ends):
        return ends[self.j] + self.step - ends[self.i]

    def springs(self, k, ends=None):
        """The matrix of all springs for a wave with phase k, points in the order voxels' ends, gaps' ends."""
        r = self.along(self.ends if ends is None else ends); L = np.linalg.norm(r, axis=1); n = r / L[:, None]; nn = n[:, :, None] * n[:, None, :]
        B = self.k[:, None, None] * ((1 - self.rest / L)[:, None, None] * (np.eye(3) - nn) + nn); H = np.zeros((2 * self.P, 3, 2 * self.P, 3), complex); ph = np.exp(1j * self.step @ k)[:, None, None]
        for a, b, v in ((self.i, self.i, B), (self.j, self.j, B), (self.i, self.j, -B * ph), (self.j, self.i, -B * ph.conj())):
            np.add.at(H, (a, slice(None), b, slice(None)), v)
        return H.reshape(6 * self.P, 6 * self.P)

    def weights(self, side):
        """side is +1 where the heavy end is on the voxels' side."""
        return np.r_[np.where(side > 0, HEAVY, LIGHT), np.where(side > 0, LIGHT, HEAVY)]

    def half(self, sides, ends=None):
        """Half quanta for each voxel, for several arrangements of the ends."""
        out = np.zeros(len(sides))
        for k in self.phases:
            H = self.springs(k, ends)
            for a, side in enumerate(sides):
                q = np.repeat(1 / np.sqrt(self.weights(side)), 3); out[a] += np.sqrt(np.clip(la.eigvalsh(H * q[:, None] * q), 0, None)).sum() / 2
        return out / len(self.phases) / 2

    def pulls(self, side):
        """What the trembling does to every spring, as pushes on all points, for hbar = 1."""
        C = np.zeros((len(self.k), 3, 3)); q = np.repeat(1 / np.sqrt(self.weights(side)), 3)
        for k in self.phases:
            e, v = la.eigh(self.springs(k) * q[:, None] * q); v = (v * q[:, None]).reshape(2 * self.P, 3, -1)
            d = v[self.j] * np.exp(1j * self.step @ k)[:, None, None] - v[self.i]
            C += np.einsum("saw,sbw,w->sab", d, d.conj(), 1 / (2 * np.sqrt(e))).real / len(self.phases)
        r = self.along(self.ends); L = self.rest; n = r / L[:, None]; Cn = np.einsum("sab,sb->sa", C, n); nCn = (n * Cn).sum(1)
        g = (self.k / 2 / L)[:, None] * (n * (np.trace(C, axis1=1, axis2=2) - nCn)[:, None] + 2 * (Cn - nCn[:, None] * n))
        F = np.zeros((2 * self.P, 3)); np.add.at(F, self.i, g); np.add.at(F, self.j, -g)
        return F


def flat(cross):
    """Stiffness against an even bend, and mass, for each piece of surface of a flat wall with six neighbors, from its slow long ripples."""
    each = 7.6756 / EACH; b = math.sqrt(2 * each / math.sqrt(3)); d = 2 * OFF; q = 1e-2 / b; H = np.zeros((6, 6), complex)
    ways = [np.array([math.cos(t), math.sin(t), 0]) * b for t in (0, math.pi / 3, 2 * math.pi / 3)]; up = np.array([0, 0, d])
    for i, j, r, step, k in [(e, e, w, w, 1.) for w in ways for e in (0, 1)] + [(0, 1, w + up, w, cross) for w in ways] + [(1, 0, w - up, w, cross) for w in ways] + [(0, 1, up, 0 * up, 1.)]:
        n = r / np.linalg.norm(r); v = np.zeros(6, complex); v[3 * i:3 * i + 3] -= n; v[3 * j:3 * j + 3] += n * np.exp(1j * q * step[0]); H += k * np.outer(v.conj(), v)
    return float(la.eigvalsh(H)[0]) * 2 / each / q ** 4, 2 / each               # the slowest wave: sigma w^2 = kappa q^4, both ends weigh one


def lined(seed, cross):
    N = Net(seed, cross / 100); P = N.P; dice = np.random.default_rng(1000 + seed); r = Ripples(N.net, "four")
    centers = np.asarray(r.voxels) / N.net.R; gone = lambda c: np.min(np.linalg.norm(N.ends[:P, None] - (c + NEAR @ N.cell)[None], axis=2), axis=1)
    voxel = np.argmin([gone(c) for c in centers], axis=0); one = np.ones(P); turned = np.ones((P, P)) - 2 * np.eye(P)
    sides = [one, -one, np.where(voxel == 0, 1, -1)] + list(np.where(dice.random((20, P)) < .5, 1, -1)) + (list(turned) if cross < 100 else [])
    e = N.half(sides)
    return {"seed": seed, "crossed": cross / 100, "neighbors": np.bincount(np.array([p[:2] for p in N.pairs]).ravel(), minlength=P).tolist(), "shares of the surface": N.share.tolist(), "pieces in each voxel": np.bincount(voxel).tolist(),
            "all on the voxels' side": e[0], "all on the gaps' side": e[1], "voxels opposite ways": e[2], "by lot": e[3:23].tolist(), "one piece turned over": e[23:].tolist()}


def bend(seed, cross, phases=4):
    N = Net(seed, cross / 100, phases); P = N.P; kappa, sigma = flat(cross / 100); e, v = la.eigh(N.springs(np.zeros(3)).real); assert abs(e[:3]).max() < 1e-9 < 1e-4 < e[3]
    out = {"seed": seed, "crossed": cross / 100, "phases": len(N.phases), "kappa": kappa, "sigma": sigma, "softest move at rest": float(e[3])}
    rest = lambda F: (v[:, 3:] @ ((v[:, 3:].T @ F.ravel()) / e[3:])).reshape(2, P, 3); a = N.share / N.share.sum(); n = N.D[N.at]; middle = lambda u: (u.mean(0) * n).sum(1)
    out["share of the bend that an even push leaves"] = float(2 * a @ (N.K * middle(rest(np.stack([(N.K * N.share)[:, None] * n] * 2))))) * kappa
    for name, side in (("heavy on the voxels' side", np.ones(P)), ("heavy on the gaps' side", -np.ones(P)), ("half and half in each piece", None)):
        if side is None:
            keep = N.weights; N.weights = lambda s: np.ones(2 * P); F = N.pulls(None); N.weights = keep
        else: F = N.pulls(side)
        w = middle(rest(F))
        out[name] = {"average bend": float(a @ (N.K * w)), "C": float(a @ (N.K * w)) * math.sqrt(kappa * sigma), "average move outward": float(a @ w), "all outward pushes together": float((F.reshape(2, P, 3).sum(0) * n).sum()), "left over of the pushes": float(abs(F.sum(0)).max())}
    return out


def flow(seed, cross):
    rows = []
    for a, h in enumerate((-.08, -.04, 0., .04, .08)):
        N = Net(100 * (seed + 1) + a, cross / 100, 4, h); e = N.half([np.ones(N.P), -np.ones(N.P)])
        rows.append({"moved outward by": h, "M over the surface, a voxel": N.bent / 2, "half quanta, heavy on the voxels' side and on the gaps' side": e.tolist(), "half the difference": float(e[0] - e[1]) / 2})
    return {"seed": seed, "crossed": cross / 100, "rows": rows}


def rolled(cross, bent, along=0., across=0., rest="flat", m=36):
    """A wall with six neighbors all round, rolled up to the bend "bent" and stretched along the bend and across it: (heavy on the inner side less
    heavy on the outer) / 2 of the half quanta, for each piece of surface and over the bend. Springs are at rest in the flat wall, or rolled."""
    each = 7.6756 / EACH; b = math.sqrt(2 * each / math.sqrt(3)); off = (-OFF, OFF); r0 = 1 / bent; t = (np.arange(m) + .5) / m; x, y = np.meshgrid(t, t, indexing="ij"); H = np.zeros((m, m, 6, 6), complex)
    ways = [(math.cos(a) * b, math.sin(a) * b, 2 * math.pi * p) for a, p in ((0, x), (math.pi / 3, y), (2 * math.pi / 3, y - x))]
    for i, j, X, Y, p, k in [(e, e, *w, 1.) for w in ways for e in (0, 1)] + [(0, 1, *w, cross) for w in ways] + [(1, 0, *w, cross) for w in ways] + [(0, 1, 0., 0., 0 * x, 1.)]:
        put = lambda e, u, r: np.array([(r + off[e]) * math.cos(bent * u), (r + off[e]) * math.sin(bent * u), 0.]); up = np.array([0., 0., Y])
        v = put(j, X, r0 * (1 + along)) - put(i, 0, r0 * (1 + along)) + up * (1 + across); L = np.linalg.norm(v); n = v / L
        l = math.sqrt(X * X + Y * Y + (off[j] - off[i]) ** 2) if rest == "flat" else np.linalg.norm(put(j, X, r0) - put(i, 0, r0) + up); B = k * ((1 - l / L) * (np.eye(3) - np.outer(n, n)) + np.outer(n, n))
        c, s = math.cos(bent * X), math.sin(bent * X); D = np.zeros((m, m, 3, 6), complex); D[..., :, 3 * i:3 * i + 3] -= np.eye(3); D[..., :, 3 * j:3 * j + 3] += np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]) * np.exp(1j * p)[..., None, None]
        H += np.einsum("...ia,ij,...jb->...ab", D.conj(), B, D)
    half = [np.sqrt(np.clip(np.linalg.eigvalsh(H * q[:, None] * q), 0, None)).sum() / 2 / m ** 2 for q in (np.repeat(1 / np.sqrt(w), 3) for w in ((HEAVY, LIGHT), (LIGHT, HEAVY)))]
    return float(half[0] - half[1]) / 2 / each / bent


def even(cross, bent=.02, h=.002):
    """On a saddle, bends k and -k, an outward move w stretches by w k along the one and shortens as much along the other. If P and Q are the
    answers to a stretch along the bend and across it, the half quanta change by 2 (P - Q) w k^2; on a wall that flows by -2 c w k^2."""
    c = cross / 100; P, Q = ((rolled(c, bent, h * a, h * b, "rolled") - rolled(c, bent, -h * a, -h * b, "rolled")) / 2 / h for a, b in ((1, 0), (0, 1)))
    return {"crossed": c, "push if rolled up, c": rolled(c, bent), "with springs at rest once rolled": rolled(c, bent, rest="rolled"), "push outward on a saddle whose pieces keep their neighbors, over that of one that flows": (Q - P) / rolled(c, bent)}


def slope(seed, h=1e-4):
    N = Net(seed, .25, 2); side = np.ones(N.P); F = N.pulls(side); dice = np.random.default_rng(5); out = []
    for _ in range(3):
        m = dice.standard_normal(F.shape); a, b = (N.half([side], N.ends + z * h * m)[0] * 2 for z in (1, -1)); out.append([(b - a) / 2 / h, float((F * m).sum())])
    return {"change of the half quanta, and by the pulls": out}


def together():
    out = {"lined": {}, "bend": {}}
    for n in sorted(glob.glob("net_lined_*.json")):
        r = json.load(open(n)); top = r["all on the voxels' side"]; other = r["all on the gaps' side"]; low = min(r["by lot"])
        out["lined"]["%d, %.2f" % (r["seed"], r["crossed"])] = {"one side": [top, other], "least by lot, over one side": low - max(top, other) if r["crossed"] < 1 else low - min(top, other), "mean by lot, over one side": float(np.mean(r["by lot"])) - (top + other) / 2,
            "voxels opposite ways, over one side": r["voxels opposite ways"] - (top + other) / 2, "least for one piece turned": min(r["one piece turned over"]) - top if r["one piece turned over"] else None, "neighbors": [min(r["neighbors"]), max(r["neighbors"])]}
    for n in sorted(glob.glob("net_bend_*.json")):
        r = json.load(open(n)); a, b, c = (r[k]["C"] for k in ("heavy on the voxels' side", "heavy on the gaps' side", "half and half in each piece"))
        out["bend"]["%d, %.2f, %d phases" % (r["seed"], r["crossed"], r["phases"])] = {"C, heavy on the voxels' side": a, "on the gaps' side": b, "half and half": c, "half the difference": (a - b) / 2,
            "outward pushes, half the difference": (r["heavy on the voxels' side"]["all outward pushes together"] - r["heavy on the gaps' side"]["all outward pushes together"]) / 2}
    rows = [q for n in sorted(glob.glob("net_flow_*.json")) for q in json.load(open(n))["rows"]]
    if rows:
        x, y = (np.array([q[k] for q in rows]) for k in ("M over the surface, a voxel", "half the difference")); fit, cov = np.polyfit(x, y, 1, cov=True)
        out["spread afresh"] = {"walls": len(rows), "push": float(fit[0]), "its uncertainty": float(math.sqrt(cov[0, 0])), "at the level boundary": float(fit[1]), "scatter": float((y - np.polyval(fit, x)).std())}
        kappa, sigma = flat(.25); out["spread afresh"]["C if the wall flows"] = float(fit[0]) / 2 / kappa * math.sqrt(kappa * sigma); solid = [q["outward pushes, half the difference"] for n, q in out["bend"].items() if n.endswith(" 32 phases")]
        if solid: out["pieces that keep their neighbors"] = {"share of the bend that an even push leaves": [json.load(open("net_bend_%d_25.json" % s))["share of the bend that an even push leaves"] for s in range(5)], "outward pushes over those of a wall that flows": [q / (2 * float(fit[0]) * 8 * math.pi) for q in solid]}
    json.dump(out, open("net_together.json", "w"), indent=1); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "together":
        together()
    else:
        r = {"lined": lined, "bend": bend, "slope": slope, "flow": flow, "even": even}[a[0]](*map(int, a[1:])); json.dump(r, open("net_" + "_".join(a) + ".json", "w"), indent=1)
        if a[0] != "lined": print(json.dumps(r, indent=1))
