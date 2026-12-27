"""How far light's own short waves fall behind, on every net we have and in two drawings of light (Q2747 to Q2749).
Four parts, each with a file of its own: python cr_light.py order | evened | dual | walls  writes out/light_<part>.json (order: nets in good order; evened: large boxes, area over gap;
dual: corners for voxels; walls: boxes without order with light in the walls). Without a word it runs all four.

rate^2 = k^2 [1 - b (ks)^2], s the side of a cube with one voxel's room, light's long waves at speed 1.

area over gap   each wall a capacitor (area over the way between its two middles), each seam a coil (triangle or loop of the middles over the seam's length)
in the walls    the voltage is a smooth function of place on each wall, and adds up to nought round a seam (section 9YB, foamcell/fc_lib.py)

Nets in good order: b of both waves by direction from two wave numbers, the mean over the sphere, and the kindest great circle's worst direction.
Nets without order: boxes that repeat; the twelve slowest waves of boxes of five sizes and a straight line to a box without end (as strain/st_light.py)."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
sys.path[:0] = [os.path.join(HERE, "..", x) for x in ("flowing_net", "twoends", "foamcell")]
import fc_lib as fc                                                                                           # noqa: E402
import fn_common as fn                                                                                        # noqa: E402
import te_common as te                                                                                        # noqa: E402

SPECIAL = {"edge": (1, 0, 0), "face diagonal": (1, 1, 0), "body diagonal": (1, 1, 1)}


# ------------------------------------------------------------------------------------------------ area over gap, one cell

class Loops:
    """capacitors on the walls (or contacts), a coil round each seam (or ring); one cell that repeats"""

    def __init__(self, cap, inv, terms, voxels, volume, speed=1.0):
        self.cap, self.inv = np.asarray(cap, float), np.asarray(inv, float) / speed ** 2
        self.r, self.c, self.v = (np.array([t[i] for t in terms]) for i in range(3))
        self.T = np.array([t[3] for t in terms], float)                                       # shift of the copy that is meant, as a vector
        self.s = (volume / voxels) ** (1 / 3)
        self.still = voxels - 1 if voxels > 1 else 0
        self.voxels = voxels

    def two(self, k):
        """squares of the rates of light's two waves; the still ones come first, one for each voxel"""
        R = np.zeros((len(self.inv), len(self.cap)), complex)
        np.add.at(R, (self.r, self.c), self.v * np.exp(1j * (self.T @ k)))
        half = 1 / np.sqrt(self.cap)
        w = np.linalg.eigvalsh(half[:, None] * ((R.conj().T * self.inv) @ R) * half)
        assert abs(w[:self.voxels]).max() < 1e-10 and w[self.voxels] > 0.2 * k @ k
        return w[self.voxels:self.voxels + 2]


def loops_of(f):
    """from a foam of foamcell/fc_lib.py; the same parts as as_nodes in foamcell/fc_light.py, with the shifts kept"""
    where = {(w.a, w.b): n for n, w in enumerate(f.walls)}
    less = lambda c, T: (c[0], tuple(x - y for x, y in zip(c[1], T)))
    seams, terms, inv = {}, [], []
    for w in f.walls:
        m = len(w.poly)
        for n, cells in enumerate(w.seams):
            T0 = min(cells)[1]
            name = tuple(sorted(less(c, T0) for c in cells)), tuple(sorted(tuple(sorted(less(c, T0) for c in e)) for e in (w.corners[n], w.corners[(n + 1) % m])))
            seams.setdefault(name, (w.poly[(n + 1) % m] - w.poly[n], w.poly[n] - np.array(T0) @ f.cell))
    for n, (name, (edge, x0)) in enumerate(seams.items()):
        L = np.linalg.norm(edge)
        t, cells = edge / L, list(name[0])
        P = np.array([f.pts[c[0]] + np.array(c[1]) @ f.cell for c in cells]) - x0
        e1 = np.linalg.svd(t[None])[2][1]
        P = np.c_[P @ e1, P @ np.cross(t, e1)]
        o = np.argsort(np.arctan2(P[:, 1], P[:, 0]))
        P, cells = P[o], [cells[i] for i in o]
        nx = np.roll(P, -1, 0)
        inv.append(L / (abs((P[:, 0] * nx[:, 1] - P[:, 1] * nx[:, 0]).sum()) / 2))
        for i in range(len(cells)):
            a, b = cells[i], cells[(i + 1) % len(cells)]
            for (p, q), sg in (((a, b), 1.0), ((b, a), -1.0)):
                key = (less(p, p[1]), less(q, p[1]))
                if key in where:
                    terms.append((n, where[key], sg, np.array(p[1], float) @ f.cell))
                    break
            else:
                raise KeyError((a, b))
    return Loops([w.area / w.h for w in f.walls], inv, terms, f.N, f.V)


def four_ports():
    """the four-port net in good order: one like capacitor at each contact, one like coil round each ring of six"""
    r = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 4.0                    # out of a voxel of the first kind
    terms = []
    for n in range(4):
        i, j, m = [q for q in range(4) if q != n]
        x = np.zeros(3)                                                                         # the first-kind end of each contact, where the contact is numbered
        for step, (q, sg) in enumerate(((i, 1), (j, -1), (m, 1), (i, -1), (j, 1), (m, -1))):
            here = x if sg > 0 else x - r[q]
            terms.append((n, q, float(sg), here.copy()))
            x = x + sg * r[q]
        assert abs(x).max() < 1e-15
    net = Loops(np.ones(4), np.ones(4), terms, 2, 0.25)
    k = 1e-3 * np.array([0.36, 0.48, 0.8])
    net.inv = net.inv * (k @ k) / net.two(k).mean()                                             # light's long waves at speed 1
    return net


# ------------------------------------------------------------------------------------------------ light in the walls

class Walls:
    def __init__(self, f, cuts):
        self.sh, self.th, self.s, self.voxels = fc.Sheets(f, cuts), f.share("share"), f.d, f.N

    def two(self, k):
        """three vectors turned toward the two waves by solving near their rate over and over (a wall's own waves run 1.41 times as fast as light, so light sits near k^2/2)"""
        A, S, _ = self.sh.matrices(k, self.th)
        k2 = k @ k
        lu = spla.splu((A - 0.55 * k2 * S).tocsc())
        X = np.random.default_rng(1).standard_normal((A.shape[0], 3)) + 0j
        old = np.zeros(2)
        for _ in range(40):
            Y = lu.solve(np.asarray(S @ X))
            w, V = sla.eigh(Y.conj().T @ (A @ Y), Y.conj().T @ (S @ Y))
            X = Y @ V
            w = np.sort(w[np.argsort(abs(w / k2 - 0.55))[:2]])
            if abs(w - old).max() < 1e-13 * k2:
                break
            old = w
        assert w[0] > 0.4 * k2 and w[1] < 0.6 * k2 and abs(w - old).max() < 1e-9 * k2, w / k2
        return 2 * w


# ------------------------------------------------------------------------------------------------ b by direction, and what it comes to

def lag(net, n, ks=(0.15, 0.3)):
    """b of light's two waves along n, from two wave numbers, drawn out to a wave without end"""
    n = np.asarray(n, float) / np.linalg.norm(n)
    y = []
    for q in ks:
        k = q / net.s
        y.append((1 - net.two(k * n) / k ** 2) / q ** 2)
    q1, q2 = ks[0] ** 2, ks[1] ** 2
    return np.sort((q2 * y[0] - q1 * y[1]) / (q2 - q1))


def sphere(nz=10, nf=20):
    z, w = np.polynomial.legendre.leggauss(nz)
    f = 2 * np.pi * (np.arange(nf) + 0.31) / nf
    return np.array([[np.sqrt(1 - a * a) * np.cos(b), np.sqrt(1 - a * a) * np.sin(b), a] for a in z for b in f]), np.repeat(w, nf) / 2 / nf


def axes(m=5):
    """normals of great circles, over the part of the sphere that cubic order repeats (both halves of it)"""
    out = []
    for i in range(m + 1):
        for j in range(m + 1 - i):
            a = (np.array([0, 0, 1.0]) * (m - i - j) + np.array([0, 1, 1]) / np.sqrt(2) * i + np.array([1, 1, 1]) / np.sqrt(3) * j) / m
            out.append(a / np.linalg.norm(a))
            if abs(a[0]) > 1e-12 and abs(a[0] - a[1]) > 1e-12:
                b = np.array([a[1], a[0], a[2]])
                out.append(b / np.linalg.norm(b))
    return np.array(out)


def circle(a, m=24):
    e1 = np.linalg.svd(a[None])[2][1]
    e2 = np.cross(a, e1)
    f = np.pi * np.arange(m) / m                                                                # n and -n have the same b
    return np.cos(f)[:, None] * e1 + np.sin(f)[:, None] * e2


NETS = {
    "cubes": lambda: fc.cubes(), "Kelvin": lambda: fc.kelvin(), "rhombic dodecahedra": lambda: fc.rhombic(), "Weaire and Phelan": lambda: fc.weaire_phelan(), "four ports": None}


def build(name, how, cuts=2):
    if how == "gap":
        return four_ports() if name == "four ports" else loops_of(NETS[name]())
    return Walls(NETS[name](), cuts)


def ordered(a):
    name, how, cuts, m = a
    t = time.time()
    net = build(name, how, cuts)
    n, w = sphere()
    b = np.array([lag(net, x) for x in n])
    out = dict(net=name, how=how, cuts=cuts, mean=float(w @ b.mean(1)), slow_mean=float(w @ b[:, 1]), least=float(b.min()), most=float(b.max()), directions=len(n),
               part=float((b[:, 1] - b[:, 0]).max()), special={q: lag(net, x).tolist() for q, x in SPECIAL.items()})
    worst = []
    for ax in axes(m):
        c = np.array([lag(net, x)[1] for x in circle(ax)])
        worst.append((float(c.max()), float(c.min())))
    i = int(np.argmin([x[0] for x in worst]))
    out["kindest circle"] = dict(worst=worst[i][0], axis=axes(m)[i].tolist(), circles=len(worst))
    out["seconds"] = time.time() - t
    return out


# ------------------------------------------------------------------------------------------------ boxes without order

def box(a):
    """as strain/st_light.py, for foams that were evened out"""
    n, seed = a
    net = fn.blocks(*te.evened(n, 5000 + seed))
    cap, coil = net["dual_area"] / net["len"], net["dual_len"] / net["area"]
    curl = net["ring"].T
    q2 = (2 * np.pi / net["side"]) ** 2
    K, M = (curl.T @ sp.diags(coil) @ curl).tocsc(), sp.diags(cap).tocsc()
    w = spla.eigsh(K, k=16, M=M, sigma=0.97 * q2, which="LM", tol=1e-10, return_eigenvectors=False, v0=np.random.default_rng(1).standard_normal(K.shape[0]))
    w = np.sort(w)
    w = w[w > 0.3 * q2]
    return n, q2, float((1 - w[:12].mean() / q2) / q2)


def dual(a):
    """the same foam with its corners for voxels: capacitor on each triangle, coil round each wall. All levels of both."""
    kind, n, seed = a
    net = fn.blocks(*(te.evened(n, 5000 + seed) if kind == "evened" else fn.throw(n, 77000 + 1000 * n + seed)))
    C = net["ring"].T.toarray()                                                                 # triangles by walls
    cap, coil = net["dual_area"] / net["len"], net["dual_len"] / net["area"]
    h = C / np.sqrt(cap)
    one = np.linalg.eigvalsh((h.T * coil) @ h)
    cap2, coil2 = net["area"] / net["dual_len"], net["len"] / net["dual_area"]                  # triangle over the seam's length; wall's edge over the wall
    h = C.T / np.sqrt(cap2)
    two = np.linalg.eigvalsh((h.T * coil2) @ h)
    m = min(len(one), len(two))
    one, two = np.sort(one)[::-1][:m], np.sort(two)[::-1][:m]
    live = one > 1e-8 * one[0]
    return dict(kind=kind, bubbles=n, corners=net["nt"], levels=int(live.sum()), off=float(np.max(np.abs(one[live] - two[live]) / one[live])), corners_a_bubble=net["nt"] / n)


def thrown(a):
    """light in the walls on a box without order: b along a few ways, by waves of any length in the pattern that repeats"""
    kind, n, seed, cuts = a
    pts, side = te.evened(n, 5000 + seed) if kind == "evened" else fn.throw(n, 77000 + 1000 * n + seed)
    f = fc.Foam(pts, side * np.eye(3), kind, reach=1)
    ways = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, -1, 0), (0, 1, -1), (1, 0, -1), (1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1)]
    wt = np.array([10] * 3 + [16] * 6 + [9] * 4, float)                                         # right for all quartics over the sphere
    out = {}
    for how, net in (("walls", Walls(f, cuts)), ("gap", loops_of(f))):
        b = np.array([lag(net, w, (0.2, 0.4)) for w in ways])
        out[how] = dict(mean=float(wt @ b.mean(1) / wt.sum()), least=float(b.min()), most=float(b.max()))
    return dict(kind=kind, voxels=n, seed=seed, cuts=cuts, **out)


def finer(a):
    """good order along three ways only, on finer triangles"""
    name, cuts = a
    net = build(name, "walls", cuts)
    return dict(net=name, cuts=cuts, special={q: lag(net, x).tolist() for q, x in SPECIAL.items()})


def part_order(p):
    ord_ = p.map_async(ordered, [("Weaire and Phelan", "walls", 1, 4), ("Weaire and Phelan", "gap", 0, 4), ("Kelvin", "walls", 2, 4), ("rhombic dodecahedra", "walls", 2, 4), ("cubes", "walls", 3, 4),
                                 ("cubes", "gap", 0, 6), ("Kelvin", "gap", 0, 6), ("rhombic dodecahedra", "gap", 0, 6), ("four ports", "gap", 0, 6)], chunksize=1)
    out = dict(finer=p.map(finer, [("Weaire and Phelan", 2), ("Kelvin", 3), ("rhombic dodecahedra", 3), ("cubes", 4)], chunksize=1), order=ord_.get())
    for r in out["order"]:
        print(f"{r['net']:20s} {r['how']:5s} cuts {r['cuts']}  mean {r['mean']:.5f}  from {r['least']:+.5f} to {r['most']:+.5f}  the two part by {r['part']:.5f}  kindest circle's worst {r['kindest circle']['worst']:.5f}",
              {q: np.round(x, 5).tolist() for q, x in r["special"].items()}, f"{r.pop('seconds'):.0f} s", flush=True)
    for r in out["finer"]:
        print("finer triangles, in the walls:", r["net"], "cuts", r["cuts"], {q: np.round(x, 5).tolist() for q, x in r["special"].items()}, flush=True)
    return out


def part_evened(p):
    PLAN = {125: 32, 216: 24, 343: 16, 512: 10, 729: 6}
    got = p.map(box, sorted([(n, s) for n in PLAN for s in range(PLAN[n])], key=lambda j: -j[0]), chunksize=1)
    rows = []
    for n in PLAN:
        b = np.array([g[2] for g in got if g[0] == n])
        rows.append(dict(bubbles=n, q2=(2 * np.pi) ** 2 / n ** (2 / 3), b=float(b.mean()), pm=float(b.std(ddof=1) / np.sqrt(len(b)))))
    x, y, e = (np.array([r[k] for r in rows]) for k in ("q2", "b", "pm"))
    c, cov = np.polyfit(x, y, 1, w=1 / e, cov="unscaled")
    print("evened, area over gap:", [(r["bubbles"], round(r["b"], 5), round(r["pm"], 5)) for r in rows], f"without end {c[1]:.5f} +- {np.sqrt(cov[1,1]):.5f}", flush=True)
    return dict(rows=rows, b=float(c[1]), pm=float(np.sqrt(cov[1, 1])))


def part_dual(p):
    out = p.map(dual, [(kind, 64, s) for kind in ("evened", "fell") for s in range(3)], chunksize=1)
    for r in out:
        print("corners for voxels:", r, flush=True)
    return out


def part_walls(p):
    out, jobs = dict(boxes=[]), [(kind, 40, s, 1) for s in range(8) for kind in ("evened", "fell")] + [(kind, 16, s, c) for kind in ("evened", "fell") for s in range(2) for c in (2, 1)]
    for r in p.imap(thrown, jobs, chunksize=1):
        out["boxes"].append(r)
        print("box of", r["voxels"], r["kind"], r["seed"], "cuts", r["cuts"], {h: {q: round(v, 5) for q, v in r[h].items()} for h in ("walls", "gap")}, flush=True)
    for kind in ("evened", "fell"):
        for how in ("walls", "gap"):
            b = np.array([r[how]["mean"] for r in out["boxes"] if r["kind"] == kind and r["voxels"] == 40])
            out[f"{kind} {how}"] = dict(b=float(b.mean()), pm=float(b.std(ddof=1) / np.sqrt(len(b))), boxes=len(b))
            print(kind, how, out[f"{kind} {how}"], flush=True)
    return out


PARTS = dict(order=part_order, evened=part_evened, dual=part_dual, walls=part_walls)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(PARTS):
        t0 = time.time()
        with Pool(4) as p:
            got = PARTS[name](p)
        json.dump(got, open(os.path.join(OUT, f"light_{name}.json"), "w"), indent=1)
        print(f"{name}: {time.time()-t0:.0f} s", flush=True)
