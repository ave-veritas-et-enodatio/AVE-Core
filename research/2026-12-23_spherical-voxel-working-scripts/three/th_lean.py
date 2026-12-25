"""How far a wave on one side of the boundary leans to one hand. Lines Q587 to Q593.

The wave has its spin tied to the surface it runs on: H = v (-i s.(n x grad) + bend), with n the direction from voxel to gap. H turns waves whose
spin points along n into waves whose spin points against it, so the square of H on the first kind (Surface.squared in ../neck/nk_tests.py)
holds all levels. At rest the lowest level holds two waves. In slow motion they part as E0 +- v1 k. The lean is v1 over 2/3 v, the speed of the
light electron on the matched boundary. Plus means that the upper level runs with its spin along the way it goes.

mirrors                          Q587: which turns and mirrors keep the voxels' side, for nets with three, four and six ports.
held <net> <share> <grid> <times> Q588: boundaries that tension and an even push hold.
sheets <net> <grid> <times>      Q589, Q590, Q592: sheets at one depth below the matched boundary, on both sides. Each triangle of the first
                                 covering is cut into four, <times> times over, so that what the covering adds shrinks evenly.
higher <net> <grid> <times> <depth>  Q593: the higher levels at rest on the matched boundary, or on a sheet below it.
face <grid of the medium> <grid> <times> Q591: the faces of the layer that the published medium makes on three ports.
again <net> <grid> <times> <reach>  a second way, by quite another road: waves written as sums of plain waves in space, no slopes taken on the covering.
Lengths in the output in R, half the way from one voxel to the next; levels in v/R. Writes <task>_<...>.json into out/."""
import itertools, json, math, os, pickle, sys, time
from multiprocessing import Pool

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "film"), os.path.join(HERE, "..", "neck"), os.path.join(HERE, "..", "layer")]
from fm_tests import NETS, Film                              # noqa: E402
from nk_tests import Surface                                 # noqa: E402

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
SIX = lambda x: np.cos(x).sum(1)                             # the six-port net's formula
CUBE = 2 * math.pi
NETS["six"] = (SIX, CUBE * np.eye(3), 1)
KEEP = "/tmp/bowork"                                         # coverings are kept here once worked
os.makedirs(KEEP, exist_ok=True)
HALF = {"three": CUBE * 2 ** .5 / 8, "four": CUBE * 3 ** .5 / 8, "six": CUBE / 2}


def slopes(f):
    """The three slopes of Surface.squared with the wave number, at rest."""
    q = 1 / np.sqrt(f.mass)
    out = []
    for c in range(3):
        I, J, V = [], [], []
        for a in range(3):
            i, j = (a + 1) % 3, (a + 2) % 3
            ti, tj = f.T[:, i], f.T[:, j]
            r = np.einsum("ij,ij->i", f.chi[ti].conj(), f.chi[tj])
            d = -f.cot[:, a] / 2 * r / abs(r) * 1j * (f.X[:, j] - f.X[:, i])[:, c]
            I += [ti, tj]
            J += [tj, ti]
            V += [d, d.conj()]
        I, J = np.concatenate(I), np.concatenate(J)
        out.append(sp.csr_matrix((np.concatenate(V) * q[I] * q[J], (I, J)), (f.n, f.n)))
    return out


def waves(f, want):
    e, u = eigsh(f.squared(np.zeros(3)), want, sigma=-.02, which="LM", v0=np.ones(f.n) + 0j, tol=1e-11)
    o = np.argsort(e)
    return e[o], np.linalg.qr(u[:, o])[0]


def parting(D, u, level):
    """How a twofold level at rest parts in slow motion, over the light electron's speed; the hand; and how alike it is in all directions."""
    A = pauli(D, u)
    s = np.linalg.svd(A, compute_uv=False)
    return float(math.sqrt((s ** 2).mean()) / (2 * level) / (2 / 3)), int(np.sign(np.linalg.det(A))), [float(s.min() / (2 * level) * 1.5), float(s.max() / (2 * level) * 1.5)]


def pauli(D, u, turn=np.eye(2)):
    """The three slopes on two waves, each written out in the three directions of their spin."""
    return np.array([[np.trace(turn @ (u.conj().T @ (d @ u)) @ turn.conj().T @ p).real / 2 for p in PAULI] for d in D])


def lean(f, R, second=True):
    """The lean of the lowest level at rest, and the same from the two levels at a small wave number.

    The two waves are close to a spin that points the same way everywhere. That names their spin directions, and a cube's turns leave
    only the part that is alike in all directions. What is left over comes from the covering and is given on the side."""
    e, u = waves(f, 6)
    level = math.sqrt(max(e[:2].mean(), 1e-30))
    a, s, b = np.linalg.svd((np.sqrt(f.mass)[:, None] * f.chi).T @ u[:, :2])
    A = pauli(slopes(f), u[:, :2], a @ b) / (2 * level) * 1.5
    v = float(np.trace(A) / 3)
    K = f.bend / f.mass
    H = f.H / f.mass
    row = {"level at rest": level * R, "the two, apart": float((math.sqrt(max(e[1], 0)) - math.sqrt(max(e[0], 0))) * R), "next level": math.sqrt(e[2]) * R,
           "lean": v, "left over": float(np.linalg.norm(A - v * np.eye(3)) / 3 ** .5), "share of the evenly pointing spin": float((s ** 2).mean() / f.mass.sum() * 2), "mean bend": float(f.H.sum() / f.mass.sum() * R), "bend, spread": float(np.sqrt((f.H ** 2 / f.mass).sum() / f.mass.sum() - (f.H.sum() / f.mass.sum()) ** 2) * R),
           "bend, least and most": [float(np.quantile(H, .001) * R), float(np.quantile(H, .999) * R)], "saddle bend, least and most": [float(np.quantile(K, .001) * R * R), float(np.quantile(K, .999) * R * R)]}
    if second:
        two = []
        for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3]):
            q = .04 / R
            g = f.levels(q * np.array(d) / np.linalg.norm(d), 2)
            two.append(float((math.sqrt(g[1]) - math.sqrt(g[0])) / (2 * q) * 1.5))
        row["lean, from two levels at 0.04/R, four directions"] = two
    return row


def finer(s, share):
    """Every triangle cut into four, the new points then brought onto the surface of least area."""
    free = share == 0
    if not free:
        s.want = share
    split(s)
    for _ in range(8):
        s.left = s.newton(free)
        if s.left < 1e-11:
            break
    s.f = Surface(s.normals(), s.T, s.X(), None, None)
    s.area = s.f.A.sum()
    return s


def split(s):
    """Every triangle cut into four at the middles of its sides."""
    T, S, n = s.T, s.S, len(s.x)
    key, new, at = {}, [], np.empty((len(T), 3), int)
    off = np.empty((len(T), 3, 3), int)
    for t in range(len(T)):
        for a in range(3):
            i, j = (a + 1) % 3, (a + 2) % 3
            p, q, d = T[t, i], T[t, j], S[t, j] - S[t, i]
            first = (p, q, *d) < (q, p, *(-d))
            k = (p, q, *d) if first else (q, p, *(-d))
            if k not in key:
                key[k] = n + len(new)
                new.append((s.x[k[0]] + s.x[k[1]] + np.array(k[2:]) @ s.A) / 2)
            at[t, a], off[t, a] = key[k], S[t, i] if first else S[t, j]
    s.x = np.r_[s.x, new]
    pick = lambda c: (np.stack([T[:, c[0]] if c[0] < 3 else at[:, c[0] - 3], T[:, c[1]] if c[1] < 3 else at[:, c[1] - 3], T[:, c[2]] if c[2] < 3 else at[:, c[2] - 3]], 1),
                      np.stack([S[:, k] if k < 3 else off[:, k - 3] for k in c], 1))
    parts = [pick(c) for c in ((0, 5, 4), (5, 1, 3), (4, 3, 2), (3, 4, 5))]
    s.T, s.S = np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts])


def film(net, share, n, times=0):
    """The boundary from ../film/fm_tests.py, kept once worked."""
    path = os.path.join(KEEP, "th_film_%s_%s_%d_%d.pkl" % (net, share, n, times))
    if not os.path.exists(path):
        s = finer(film(net, share, n, times - 1), float(share)) if times else Film(net, float(share), n)
        pickle.dump({k: getattr(s, k) for k in ("x", "T", "S", "A", "B", "R", "V", "H0", "share", "left", "area")}, open(path, "wb"))
    s = Film.__new__(Film)
    s.__dict__.update(pickle.load(open(path, "rb")))
    s.f = Surface(s.normals(), s.T, s.X(), None, None)
    return s


def below(s, depth):
    """A sheet: the boundary moved by one depth toward the voxels' middles. Its outward directions are those of the boundary."""
    N = s.f.D
    return Surface(N, s.T, s.X() - depth * N[s.T], None, None)


def smooth(f, s):
    """Whether no triangle of the sheet has turned over or shrunk to nothing."""
    side = np.einsum("ij,ij->i", f.nt, s.f.nt)
    return bool(side.min() > .5 and (f.A / s.f.A).min() > .02)


def held(net, share, n, times=0):
    s = film(net, share, n, times)
    R = HALF[net]
    return {"net": net, "voxels' share": s.share, "grid": n, "cut into four, times": times, "points": s.f.n, "bend put on": s.H0 * R, "last step of the search": s.left, **lean(s.f, R)}


DEPTHS = (.05, .08, .1, .15, .2, .25, .3, .35, .4, .45, .5, .6, .7, -.08, -.2, -.4)


def sheet(job):
    net, n, times, d = job
    s = film(net, 0, n, times)
    f = below(s, d * HALF[net])
    ok = smooth(f, s)
    return {"depth": d, "smooth": ok} | (lean(f, HALF[net], times < 3) if ok else {})


def sheets(net, n, times=0):
    s = film(net, 0, n, times)
    R = HALF[net]
    K = -s.f.bend / s.f.mass
    with Pool(4) as pool:
        rows = pool.map(sheet, [(net, n, times, d) for d in DEPTHS], chunksize=1)
    return {"net": net, "grid": n, "cut into four, times": times, "points": s.f.n, "R": R, "last step of the search": s.left, "mean of the bend squared, times R squared": float(-s.f.bend.sum() / s.f.mass.sum() * R * R),
            "depth where the sharpest place turns over, in R": float(1 / math.sqrt(np.quantile(K, .9995)) / R), "sheets": rows}


def higher(net, n, times=0, depth=0., want=40):
    """All levels at rest up to the want-th, on the matched boundary or on a sheet below it, and how each set of like waves parts in slow motion."""
    s = film(net, 0, n, times)
    R = HALF[net]
    f = below(s, depth * R) if depth else s.f
    e, u = waves(f, want)
    r = np.sqrt(np.clip(e, 0, None)) * R
    D = slopes(f)
    cuts = [0] + [i for i in range(1, want) if r[i] - r[i - 1] > (.004 if depth else .02)] + [want]
    rows = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b == want:
            break                                            # the last set may be cut short
        row = {"level": float(r[a:b].mean()), "level times the root of the repeat's surface": float(r[a:b].mean() / R * math.sqrt(f.A.sum())), "waves": b - a, "apart by": float(r[b - 1] - r[a])}
        if row["level"] > .1:
            w = u[:, a:b]
            for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
                d = np.array(d) / np.linalg.norm(d)
                V = w.conj().T @ (sum(x * y for x, y in zip(d, D)) @ w)
                row.setdefault("speeds over the light electron's: along an edge, a face's and the cube's diagonal", []).append((np.linalg.eigvalsh(V) / (2 * row["level"] / R) * 1.5).round(5).tolist())
            # -i Vx Vy Vz over their size is +1 for a right-handed pair of waves and -1 for a left-handed one; the mean over the set
            V = [w.conj().T @ (d @ w) for d in D]
            size = math.sqrt(sum(np.trace(v @ v).real for v in V) / 3 / (b - a))
            turn = sum(s * V[i] @ V[j] @ V[k] for i, j, k, s in ((0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1), (0, 2, 1, -1), (2, 1, 0, -1), (1, 0, 2, -1))) / 6
            row["right less left"] = float((-1j * np.trace(turn)).real / (b - a) / size ** 3)
            if b - a == 2:
                v, hand, spread = parting(D, w, row["level"] / R)
                row |= {"lean": v, "hand": hand, "least and most by direction": spread}
        rows.append(row)
    return {"net": net, "grid": n, "cut into four, times": times, "depth": depth, "points": s.f.n, "levels at rest": rows}


def again(net, n, times=2, reach=12):
    """The lean once more. On the surface a wave is written as a sum of e^{iG.x} times a spin, and of the same turned by s.n. H turns the
    first kind into (s.(n x G) + bend) e^{iG.x}, and it changes sign on passing s.n. The sums that make the size of H on them smallest are the
    waves of the lowest level. The bend and the area of a sheet come from the direction n alone: the sheet of least area with these symmetries
    has kappa^2 proportional to the product of the sines of the angles between n and the four diagonals of a cube (standard, after Schwarz)."""
    s = film(net, 0, n, times)
    R = HALF[net]
    g = np.array(list(itertools.product(range(-5, 6), repeat=3))) @ s.B
    G = g[(g ** 2).sum(1) < reach + 1e-9]
    N, area = s.f.D, s.f.mass
    diag = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3 ** .5
    k2 = np.sqrt(np.clip(1 - (N @ diag.T) ** 2, 0, None)).prod(1)
    k2 *= 8 * math.pi / (area @ k2)                          # the whole bend of one repeat is -8 pi
    near = np.average(abs(k2 - (-s.f.bend / area)), weights=area) / np.average(k2, weights=area)
    sn = np.einsum("pi,iab->pab", N, PAULI)
    turned = np.einsum("pgi,iab->pgab", np.cross(N[:, None], G[None]), PAULI)
    flat = lambda a: a.transpose(0, 2, 1, 3).reshape(2 * len(N), 2 * len(G))
    past = lambda a: np.einsum("pab,pbj->paj", sn, a.reshape(len(N), 2, -1)).reshape(2 * len(N), -1)
    out = {"net": net, "grid": n, "cut into four, times": times, "points": len(N), "plain waves": len(G), "sharpest bend, times R": float(math.sqrt(k2.max()) * R), "covering's own bend against this, mean difference": float(near), "sheets": []}
    for depth in (.08, .2, .4, -.4):
        d = depth * R
        m, bend = np.sqrt(area * (1 - d * d * k2)), d * k2 / (1 - d * d * k2)
        e = np.exp(1j * (s.x - d * N) @ G.T) * m[:, None]
        B = flat(e[:, :, None, None] * np.eye(2))
        F = flat(e[:, :, None, None] * (turned + bend[:, None, None, None] * np.eye(2)))
        full, moved = np.hstack([B, past(B)]), np.hstack([F, -past(F)])
        w, U = np.linalg.eigh(full.conj().T @ full)
        U = U[:, w > 1e-8 * w.max()] / np.sqrt(w[w > 1e-8 * w.max()])
        e2, V = np.linalg.eigh(U.conj().T @ (moved.conj().T @ moved) @ U)
        P, Q = full @ (U @ V[:, :4]), moved @ (U @ V[:, :4])
        h = P.conj().T @ Q
        E, W = np.linalg.eigh((h + h.conj().T) / 2)
        spin = (P @ W[:, 2:]).reshape(len(N), 2, 2)          # the upper level
        a, _, b = np.linalg.svd(np.einsum("pax,p->ax", spin, m))
        W = a @ b
        A = np.empty((3, 3))
        for c in range(3):
            v = np.einsum("pi,iab->pab", np.cross(N, np.eye(3)[c]), PAULI)
            q = W @ np.einsum("pax,pab,pby->xy", spin.conj(), v, spin) @ W.conj().T
            A[c] = [np.trace(q @ z).real / 2 for z in PAULI]
        A *= 1.5
        out["sheets"].append({"depth": depth, "waves in the sum": U.shape[1], "level at rest": float(math.sqrt(e2[:4].mean()) * R), "levels, from H itself": (E * R).tolist(), "next level": float(math.sqrt(e2[4]) * R),
                              "lean": float(np.trace(A) / 3), "left over": float(np.linalg.norm(A - np.trace(A) / 3 * np.eye(3)) / 3 ** .5)})
        print(json.dumps(out["sheets"][-1]), flush=True)
    return out


def mirrors():
    """All 48 turns and mirrors of a cube: is there a shift that brings the voxels' side back onto itself, or onto the gaps' side?"""
    rng = np.random.default_rng(1)
    x = rng.uniform(0, CUBE, (400, 3))
    steps = np.array(list(itertools.product(range(8), repeat=3))) * CUBE / 8
    out = {}
    for name, F in (("three", NETS["three"][0]), ("four", NETS["four"][0]), ("six", SIX)):
        keep, swap = [0, 0], [0, 0]
        here = F(x)
        for p in itertools.permutations(range(3)):
            for sg in itertools.product((1, -1), repeat=3):
                O = np.eye(3)[list(p)] * np.array(sg)[:, None]
                mirror = int(np.linalg.det(O) < 0)
                y = x @ O.T
                both = np.array([[abs(F(y + t) - here).max(), abs(F(y + t) + here).max()] for t in steps]).min(0)
                keep[mirror] += int(both[0] < 1e-9)
                swap[mirror] += int(both[1] < 1e-9)
        out[name] = {"keep the voxels' side: turns, mirrors": keep, "trade the sides: turns, mirrors": swap}
    return out


class Level(Film):
    """A covering of the place where a medium's number has one value, with the same care for the shape of its triangles as in Film."""

    def __init__(s, number, slope, box, value, n, times=0):
        s.A = box
        s.V = abs(np.linalg.det(box))
        s.B = 2 * math.pi * np.linalg.inv(box).T
        from skimage.measure import marching_cubes
        g = np.arange(n + 1) / n
        q = np.array(list(itertools.product(g, repeat=3)))
        v, t, _, _ = marching_cubes(number(q @ box).reshape((n + 1,) * 3), value)
        v = v / n
        key = np.round((v % 1.) * 1e5).astype(int) % 100000
        _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
        inv = inv.ravel()
        s.x = v[first] % 1.
        off = np.round(v - s.x[inv]).astype(int)
        s.x = s.x @ box
        s.T, s.S = inv[t], off[t]
        ok = (s.T[:, 0] != s.T[:, 1]) & (s.T[:, 1] != s.T[:, 2]) & (s.T[:, 2] != s.T[:, 0])
        s.T, s.S = s.T[ok], s.S[ok]
        s.share = 0.
        X = s.X()
        nt = np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0])
        if np.einsum("ij,ij->", nt, slope(X.mean(1))) > 0:   # outward is where the number falls
            s.T, s.S = s.T[:, [0, 2, 1]], s.S[:, [0, 2, 1]]
        for _ in range(40):
            s.flip()
            s.even()
            s.onto(number, slope, value)
        for k in range(times + 1):
            if k:
                split(s)
            for _ in range(5):
                s.left = s.onto(number, slope, value)
        G = slope(s.x)
        s.f = Surface(-G / np.linalg.norm(G, axis=1)[:, None], s.T, s.X(), None, None)

    def onto(s, number, slope, value):
        G = slope(s.x)
        d = ((number(s.x) - value) / (G ** 2).sum(1))[:, None] * G
        s.x = s.x - d
        return float(np.linalg.norm(d, axis=1).max())


def one_face(job):
    F, K, box, R, value, n, times, second = job
    many = lambda x, w: np.concatenate([np.einsum("pk,kc->pc", np.exp(1j * y @ K.T), w).real for y in np.array_split(x, max(1, len(x) * len(K) // 4000000 + 1))])
    s = Level(lambda x: many(x, F[:, None])[:, 0], lambda x: many(x, F[:, None] * 1j * K), box, value, n, times)
    return {"value": value, "points": s.f.n, "last step": s.left, "whole bend over 2 pi": float(s.f.bend.sum() / 2 / math.pi)} | lean(s.f, R, second)


def face(m, n, times=0):
    """The published medium at g0 = 3, f0 = 0 on the net with three ports, settled at its own repeat (../layer/la_ripple.py)."""
    from la_ripple import FACE, best
    M, f, L, e, left = best("G", 3., 0., 10.08, m)
    F = np.fft.fftn(f) / f.size
    k = np.fft.fftfreq(m, 1 / m)
    K = np.array(np.meshgrid(k, k, k, indexing="ij")).reshape(3, -1).T
    F = F.ravel()
    big = abs(F) > 1e-7 * abs(F).max()
    K, F = K[big] * 2 * math.pi / L, F[big]
    box = L / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])
    R = L * 2 ** .5 / 8
    out = {"medium's grid": m, "repeat": L, "energy per volume": e, "left": left, "largest number": float(f.max()), "waves kept": int(big.sum()), "R": R, "grid": n, "cut into four, times": times}
    where = {"middle": 0., "voxels' face": FACE, "gaps' face": -FACE}
    with Pool(3) as pool:
        return out | dict(zip(where, pool.map(one_face, [(F, K, box, R, v, n, times, times < 2) for v in where.values()], chunksize=1)))


if __name__ == "__main__":
    t = time.time()
    a = sys.argv[1:]
    r = globals()[a[0]](*[int(x) if x.isdigit() else float(x) if x.replace(".", "").isdigit() else x for x in a[1:]])
    r["seconds"] = round(time.time() - t, 1)
    json.dump(r, open(os.path.join(HERE, "out", "_".join(a) + ".json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in r.items() if k != "sheets"})[:3000])
