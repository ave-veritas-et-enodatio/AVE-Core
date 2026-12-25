"""The small steady bend that is left when the boundary's own weight sits a little off its middle. Lines Q550, Q551 and Q557.

The mass for each piece of surface is taken as sigma (1 + lambda M), with M twice the bend, and nothing holds either side. On the level
film M is nought, so its ripples keep their rates w_j and shapes f_j (size 1 over the repeat). To first order in lambda and in Planck's
constant the bend that is left is hbar lambda / (8 kappa) times the sum of w_j |f_j|^2, a sum worked here at every point.

In formulas (the second one added after the first runs): a surface has (4 pi n / A) = w + (5/3) |K| for the n-th rate w, with |K| the size of
the product of its two bends, so the bend comes to hbar lambda w^2 / (64 pi root(kappa sigma)) with w at the last ripple counted.

level   that sum on the level film of a net, or of the four-port net stretched by a few per cent along a cube's edge: its average, how far
        it differs from point to point, and what of the bend is left if the voxels' share of space is held. A count without an edge as in
        ../tremble/tm_sums.py. All phases k, one of each pair k and -k.
bent    a second way: the slope of the half quanta with the voxels' share, on films of constant bend a little to either side, with the
        mass sigma (1 + lambda M) in place; and, on a film whose bend differs from point to point, the change of the half quanta against
        the one that the sum at every point foretells.

Lengths in voxel radii, rates in the root of stiffness over mass per surface over R squared.

Usage: fc_bend.py level <net> <grid> <m> <want> <stretch in per cent> <part> <of>
       fc_bend.py bent <grid> <m> <want> <part> <of>
       fc_bend.py together                     reads all runs in the current folder, prints, and writes bend_together.json
<net> is four, three or six; 4 m^3 phases for the four-port net and as many for each voxel on the others. Each run writes
<arguments>.npz or .json in the current folder."""
import glob, itertools, json, math, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.optimize import brentq
from scipy.sparse.linalg import eigsh, splu

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "still"), os.path.join(HERE, "..", "tremble")]
from st_strain import stretch                               # noqa: E402
from tm_shake import balanced_right, film, places           # noqa: E402
from tm_film import Surface, balanced, carried              # noqa: E402
from fm_tests import NETS                                   # noqa: E402

NETS["six"] = (lambda x: np.cos(x).sum(1), 2 * math.pi * np.eye(3), 1)
NUMBERS, PORTS = (10, 15, 20, 30, 40), {"four": 4, "six": 6, "three": 3}
SHARE = .02


def slowness(s, k):
    """L for small outward moves u on a film of constant bend, times R squared and between the roots of the points' surfaces. Half of
    u L u is the surface gained, and the ripples' rates are the sizes of L's levels."""
    f = s.f; q = sp.diags(1 / np.sqrt(f.mass))
    L = (q @ (s.flat(k) - sp.diags(4 * s.H0 ** 2 * f.mass - 2 * f.bend)) @ q * s.R ** 2).tocsc()
    return (L + L.conj().T) / 2


def lowest(L, want, shapes):
    """The levels of L next to nought and, if asked, their waves. L has only a few levels below nought, the lowest at about -3."""
    if L.shape[0] < 1500:
        r = la.eigh(L.toarray(), subset_by_index=[0, want - 1], eigvals_only=not shapes)
        return r if shapes else (r, None)
    e, v = eigsh(L, want, sigma=-4., v0=np.cos(np.arange(L.shape[0]) * 1.7) + .3 + 0j)
    o = np.argsort(e)
    return e[o], v[:, o] if shapes else None


def phases(s, net, m):
    """All phases of the repeat on an even grid set off from the middle, one of each pair k and -k. The four-port net takes them along the
    cube's axes, 4 m^3 of them; the others along the repeat's own, with about as many for each voxel. With an odd m a few phases are their own
    opposites and count twice as much as they should; m = 2 and m = 3 agree to 2 parts in 10,000."""
    if net == "four":
        cube = np.linalg.inv(np.array([s.A[1] + s.A[2] - s.A[0], s.A[0] + s.A[2] - s.A[1], s.A[0] + s.A[1] - s.A[2]])).T * 2 * math.pi
        seen, out = set(), []
        for v in itertools.product(range(2 * m), repeat=3):
            k = (np.array(v) + .5) / m @ cube
            own = lambda q: tuple(np.round(np.linalg.solve(s.B.T, q) % 1, 6) % 1)
            if own(k) in seen or own(-k) in seen:
                continue
            seen.add(own(k)); out.append(k)
        return out
    u = (np.arange(m) + .5) / m
    return [np.array(v) @ s.B for v in itertools.product(u, repeat=3) if v[2] < .5]


def level(net, grid, m, want, stretched=0, part=0, of=1):
    s = balanced_right(grid) if net == "four" else balanced(net, grid)
    s.newton(True)
    s.f = Surface(s.normals(), s.T, s.X(), None, None)
    if stretched:
        s, _ = stretch(s, (1, 0, 0), stretched / 100)
    f = s.f; s.H0 = 0.; out = dict(surface=f.A.sum() / s.R ** 2, voxels=round(s.V / 8 / s.R ** 3), mass=f.mass / s.R ** 2, squared=[], rates=[])
    todo = phases(s, net, m); out["phases"] = len(todo)
    for k in todo[part::of]:
        e, v = lowest(slowness(s, k), want, True)
        out["rates"].append(abs(e)); out["squared"].append(abs(v) ** 2 / (f.mass / s.R ** 2)[:, None])
    slide = sp.csc_matrix(f.D * f.mass[:, None])
    own = s.flat(np.zeros(3)).real + sp.diags(2 * f.bend)                    # -L of the note, summed over each point's surface
    held = splu(sp.bmat([[own, slide], [slide.T, None]], format="csc"))
    out["answer"] = -held.solve(np.r_[f.mass, np.zeros(3)])[:f.n] / s.R ** 2  # the move whose bend changes by one everywhere
    out["product"] = f.bend / f.mass * s.R ** 2
    np.savez_compressed("level_%s_%d_%d_%d_%d_%d_%d.npz" % (net, grid, m, want, stretched, part, of), **{k: np.array(v) for k, v in out.items()})


def weights(w, times, count, p=3):
    """A weight for each wave without a sharp edge, adding up to the count, and the factor that gives evenly spaced rates the sum of a
    sharp count."""
    F = lambda top: np.exp(-(w / top) ** p) * times[:, None]
    zero, one = math.gamma(1 / p) / p, math.gamma(2 / p) / p
    return F(brentq(lambda top: F(top).sum() - count, 1, w.max())), zero ** 2 / (2 * one)


def bent(grid, m, want, part=0, of=1, length=.1):
    """Half quanta for each voxel on both bent films, with the mass 1 + lambda M; M in 1/R, lambda in R."""
    s = balanced_right(grid); s.newton(True); out = {"surface": float(s.f.A.sum() / 2 / s.R ** 2), "share": SHARE, "length": length, "rows": []}
    films = {}
    for sign in (1, -1):
        w = carried(s, s.share + sign * SHARE); films["%+d" % sign] = (w, w.H0 * w.R)
    out["bend"] = {k: b for k, (w, b) in films.items()}
    b, push = film(grid, SHARE); t = b.film; M = b.M * t.R; root = 1 / np.sqrt(1 + length * M)
    out["uneven film: least, average, most of M"] = [float(M.min()), float(M @ t.f.mass / t.f.A.sum()), float(M.max())]
    for k, times in places(m)[part::of]:
        row = {"times": times, "rates": {}}
        for name, (w, h) in films.items():
            row["rates"][name] = (abs(lowest(slowness(w, k), want, False)[0]) / math.sqrt(1 + 2 * h * length)).tolist()
        q = sp.diags(1 / np.sqrt(t.f.mass)); Q = (q @ b.ripple(k, 1., 0., push) @ q * t.R ** 4).toarray(); Q = (Q + Q.conj().T) / 2
        e, v = la.eigh(Q, subset_by_index=[0, want - 1])
        row["rates"]["uneven, even mass"] = np.sqrt(np.clip(e, 0, None)).tolist()
        row["foretold"] = (-length / 2 * np.sqrt(np.clip(e, 0, None)) * (M @ abs(v) ** 2)).tolist()
        row["rates"]["uneven"] = np.sqrt(np.clip(la.eigvalsh(root[:, None] * Q * root, subset_by_index=[0, want - 1]), 0, None)).tolist()
        out["rows"].append(row)
    json.dump(out, open("bent_%d_%d_%d_%d_%d.json" % (grid, m, want, part, of), "w"))


def together():
    out = {}
    sets = {}
    for name in sorted(glob.glob("level_*.npz")):
        sets.setdefault(name.rsplit("_", 2)[0], []).append(np.load(name))
    for name, runs in sets.items():
        d = runs[0]; mass, a = d["mass"], float(d["surface"]); voxels = int(d["voxels"]); each = a / voxels
        w = np.concatenate([r["rates"] for r in runs]); assert len(w) == int(d["phases"]), name
        bowl = 2 * math.pi * (PORTS[name.split("_")[1]] - 2) / each                # size of the product of the two bends, on average
        shape = [r["squared"] for r in runs]; t = np.full(len(w), 1 / len(w)); row = {"points": len(mass), "surface for each voxel": each, "phases": len(w)}
        for N in NUMBERS:
            count = N * a / 7.683                                              # as many for each piece of surface as N a voxel on the four-port net
            try:
                F, scale = weights(w, t, count)
            except ValueError:
                continue
            if F[:, -1].max() > 2e-3 * F.max():
                continue                                                       # not enough rates for this count
            G = w * F * scale; at = 0; there = np.zeros(len(mass))
            for q in shape:
                there += np.einsum("kpj,kj->p", q, G[at:at + len(q)]); at += len(q)
            even = there @ mass / a; row[str(N)] = {"C over lambda": even / 8, "spread from point to point": float(np.sqrt(((there / even - 1) ** 2) @ mass / a)),
                "furthest off": [float(there.min() / even - 1), float(there.max() / even - 1)], "by the formula of the test note": math.pi * N ** 2 / 4 / 7.683 ** 2,
                "with the surface's own curvature counted": (4 * math.pi * N / 7.683 - 5 / 3 * bowl) ** 2 / 64 / math.pi}
            u = d["answer"]                                                    # with the share held: M = there - p u, with the sum of M u nought
            for label, source in (("left if the share is held", there), ("the same for a source alike everywhere", np.full(len(mass), even))):
                p = (source * u) @ mass / ((u * u) @ mass); row[str(N)][label] = float((source - p * u) @ mass / a / even)
        out[name] = row
        print(name, json.dumps(row, indent=None)[:1500])
    sets = {}
    for name in sorted(glob.glob("bent_*.json")):
        sets.setdefault(name.rsplit("_", 2)[0], []).append(json.load(open(name)))
    for name, runs in sets.items():
        rows = sum([r["rows"] for r in runs], []); t = np.array([r["times"] for r in rows], float); t /= t.sum(); d = runs[0]
        turn = (d["bend"]["+1"] - d["bend"]["-1"]) / 2 / d["share"]; row = {}
        for N in NUMBERS:
            def half(key):
                w = np.array([r["rates"][key] for r in rows]); F, scale = weights(w, t, 2 * N); return (w * F).sum() * scale / 4
            w = np.array([r["rates"]["uneven, even mass"] for r in rows]); F, scale = weights(w, t, 2 * N)
            slope = (half("+1") - half("-1")) / 2 / d["share"]
            c = -slope / (4 * turn * d["surface"]) / d["length"]
            foretold = (np.array([r["foretold"] for r in rows]) * F).sum() * scale / 4
            row[str(N)] = {"C over lambda": c, "uneven film: change of the half quanta, and foretold": [half("uneven") - half("uneven, even mass"), foretold]}
        out[name] = row; print(name, json.dumps(row))
    json.dump(out, open("bend_together.json", "w"), indent=1)


if __name__ == "__main__":
    a = [x if x.isalpha() else int(x) for x in sys.argv[1:]]
    {"level": level, "bent": bent, "together": together}[a[0]](*a[1:])
