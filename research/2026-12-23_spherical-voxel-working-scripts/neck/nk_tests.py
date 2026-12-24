"""One smooth surface with a neck at every port: tests of the seven lines. Lengths in voxel radii, levels in wave speed over voxel radius.
Usage: nk_tests.py ball | scan <shape> <covering step> | at <shape> <covering step> | zone <shape> <covering step> <part> <of> | depth <covering step>"""
import sys, json, math, itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.spatial import ConvexHull, cKDTree
from scipy.optimize import minimize, brentq
from store_net import E4, G, SG
MEET = math.sqrt(3.); SHAPES = dict(touching=2., apart=2.2, overlapping=1.8, deep=1.7, deeper=1.6); MIX = dict(formula=(0., 0.), odd=(.15, 0.), odd2=(-.15, 0.), lopsided=(0., .1)); NOW = ["formula"]
def frame(e): t = np.cross(e, [0, 0, 1.]); t /= np.linalg.norm(t); return t, np.cross(e, t)
def even(fixed, keep, h, seed=0, rounds=60):
    """Points spread evenly over the sphere outside the caps, the rims held."""
    N = int(4 * math.pi / (h * h * .866)); i = np.arange(N) + .5; z = 1 - 2 * i / N; ph = math.pi * (1 + 5 ** .5) * i; x = np.c_[np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z]; x = x[keep(x)]
    for _ in range(rounds):
        al = np.r_[x, fixed]; d, j = cKDTree(al).query(x, 7); d, j = d[:, 1:], j[:, 1:]; f = ((x[:, None] - al[j]) * np.clip(1.25 * h / d - 1, 0, None)[..., None]).sum(1); y = x + .25 * f; y /= np.linalg.norm(y, axis=1)[:, None]; ok = keep(y); x = np.where(ok[:, None], y, x)
    return x
def voxel(waist_ring, D, h):
    """One voxel of radius 1 with its four half necks. waist_ring is the radius of the ring's inner side. Returns points, outward directions, triangles and, for each port, the indices round the waist."""
    ro = waist_ring; ca = D / 2 / (1 + ro); al = math.acos(ca); y0 = math.sqrt((1 + ro) ** 2 - D * D / 4); m = 2 * max(6, int(round(math.pi * math.sin(al) / h))); nr = max(2, int(math.ceil(ro * (math.pi / 2 - al) / (h * .866)))); pts, nor, tri, waists, rims = [], [], [], [], []; base = 0
    for e in E4:
        t, b = frame(e); rows = []
        for r in range(nr + 1):                                                                 # r = 0 at the waist, nr at the sphere
            be = math.pi / 2 - (math.pi / 2 - al) * r / nr; f = 2 * math.pi * (np.arange(m) + .5 * (r % 2)) / m; c = np.cos(f)[:, None] * t + np.sin(f)[:, None] * b; pts.append((D / 2 - ro * math.cos(be)) * e + (y0 - ro * math.sin(be)) * c); nor.append(math.cos(be) * e + math.sin(be) * c); rows.append(np.arange(base, base + m)); base += m
        for r in range(nr):
            a, c = rows[r], rows[r + 1]
            for j in range(m):
                k = (j + 1) % m
                tri += [(a[j], a[k], c[j]), (a[k], c[k], c[j])] if r % 2 == 0 else [(a[j], a[k], c[k]), (a[j], c[k], c[j])]
        waists.append(rows[0]); rims.append(rows[-1])
    P = np.concatenate(pts); rim = np.concatenate(rims); lim = math.cos(min(al + .75 * h, .5 * (al + math.acos(-1 / 3) - al) if al + .75 * h > math.acos(-1 / 3) / 2 else al + .75 * h)); keep = lambda x: (x @ E4.T).max(1) < lim; q = even(P[rim], keep, h); idx = np.r_[rim, np.arange(base, base + len(q))]; al_ = np.r_[P[rim], q]; P = np.r_[P, q]; N = np.r_[np.concatenate(nor), q]; which = np.r_[np.repeat(np.arange(4), m), np.full(len(q), -1)]
    for s in ConvexHull(al_).simplices:
        w = which[s]
        if w[0] >= 0 and w[0] == w[1] == w[2]: continue
        tri.append(tuple(idx[s]))
    T = np.array(tri); x = P[T]; fl = np.einsum("ij,ij->i", np.cross(x[:, 1] - x[:, 0], x[:, 2] - x[:, 0]), N[T].sum(1)) < 0; T[fl] = T[fl][:, [0, 2, 1]]
    ed = np.sort(np.r_[T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], 1); u, c = np.unique(ed, axis=0, return_counts=True); assert c.max() == 2 and (c == 1).sum() == 4 * m, ("cover", c.max(), (c == 1).sum(), 4 * m); return P, N, T, waists
def join(P, N, T, waists, shift):
    """The whole repeat: the voxel and its image turned inside out about the first neck. shift[p] is the way from this voxel to its neighbor through port p. Returns directions, triangles with positions, and the partner of each point."""
    n = len(P); m = len(waists[0]); isw = np.full(n, -1)
    for w in waists: isw[w] = np.roll(w, -m // 2)                                                # the point across the waist
    ne = np.cumsum(isw < 0) - 1 + n; glob = np.where(isw < 0, ne, isw); part = np.zeros(n + (isw < 0).sum(), int); part[:n] = glob; part[ne[isw < 0]] = np.flatnonzero(isw < 0); D = np.zeros((len(part), 3)); D[:n] = N; D[ne[isw < 0]] = -N[isw < 0]
    return D, np.r_[T, glob[T][:, [0, 2, 1]]], np.r_[P[T], shift[0] - P[T][:, [0, 2, 1]]], part
class Surface:
    def __init__(s, D, T, X, part, c0):
        s.D, s.T, s.X, s.part, s.c0 = D, T, X, part, c0; s.n = len(D); e = [X[:, (a + 2) % 3] - X[:, (a + 1) % 3] for a in range(3)]; nt = np.cross(e[2], -e[1]); s.A = np.linalg.norm(nt, axis=1) / 2; s.nt = nt / (2 * s.A[:, None]); s.cot = np.array([-np.einsum("ij,ij->i", e[(a + 1) % 3], e[(a + 2) % 3]) / (2 * s.A) for a in range(3)]).T; ang = np.arctan2(1, s.cot); s.mass = np.bincount(T.ravel(), np.repeat(s.A / 3, 3), s.n); s.bend = 2 * math.pi - np.bincount(T.ravel(), ang.ravel(), s.n); s.g = np.array([np.cross(s.nt, e[a]) / (2 * s.A[:, None]) for a in range(3)])
        c = np.array([1 + D[:, 2], D[:, 0] + 1j * D[:, 1]]).T; o = D[:, 2] < 0; c[o] = np.array([D[:, 0] - 1j * D[:, 1], 1 - D[:, 2]]).T[o]; s.chi = c / np.linalg.norm(c, axis=1)[:, None]
        w = np.zeros((s.n, 3))
        for a in range(3): i, j = (a + 1) % 3, (a + 2) % 3; d = (X[:, i] - X[:, j]) * s.cot[:, a][:, None] / 2; np.add.at(w, T[:, i], d); np.add.at(w, T[:, j], -d)
        s.H = np.einsum("ij,ij->i", w, D) / 2
    def squared(s, k):
        """The squared rate on waves whose spin points outward, by the angle that the outward direction gives from point to point, with half the bend added."""
        I, J, V = [np.arange(s.n)], [np.arange(s.n)], [s.bend / 2 + 0j]
        for a in range(3):
            i, j = (a + 1) % 3, (a + 2) % 3; ti, tj = s.T[:, i], s.T[:, j]; r = np.einsum("ij,ij->i", s.chi[ti].conj(), s.chi[tj]); r = r / abs(r) * np.exp(1j * (s.X[:, j] - s.X[:, i]) @ k); w = s.cot[:, a] / 2; I += [ti, tj, ti, tj]; J += [ti, tj, tj, ti]; V += [w + 0j, w + 0j, -w * r, -w * r.conj()]
        q = 1 / np.sqrt(s.mass); return sp.csc_matrix((np.concatenate(V) * q[np.concatenate(I)] * q[np.concatenate(J)], (np.concatenate(I), np.concatenate(J))), (s.n, s.n))
    def levels(s, k, want=6, vec=False):
        r = eigsh(s.squared(np.asarray(k, float)), want, sigma=-.02, which="LM", return_eigenvectors=vec, v0=np.ones(s.n) + 0j, tol=1e-10)
        if not vec: return np.sort(r)
        o = np.argsort(r[0]); return r[0][o], r[1][:, o] / np.sqrt(s.mass)[:, None]
    def signed(s, k, want=4):
        """At a place that stays put: the levels with their sign, from the rate itself between a wave and its image turned inside out."""
        k = np.asarray(k, float); e, u = s.levels(k, want, True); psi = u[:, None, :] * s.chi[:, :, None]; pos = np.zeros((s.n, 3)); pos[s.T.ravel()] = s.X.reshape(-1, 3); at = np.exp(1j * s.X @ k); out = np.zeros((want, want), complex)
        # image of the wave at a corner at x: the wave at the partner point, whose place is 2 c0 - x
        img = lambda x, idx: psi[s.part[idx]] * np.exp(1j * (2 * s.c0 - x) @ k)[:, None, None]; Pp = [img(s.X[:, a], s.T[:, a]) for a in range(3)]; Ps = [psi[s.T[:, a]] * at[:, a][:, None, None] for a in range(3)]; kp = np.zeros((len(s.T), 2, want), complex)
        for a in range(3): kp += np.einsum("ti,iab,tbw->taw", np.cross(s.nt, s.g[a]), -1j * SG, Ps[a])
        for a in range(3): out += np.einsum("taw,tax,t->wx", Pp[a].conj(), kp, s.A / 3)
        pp = img(pos, np.arange(s.n)); ps = psi * np.exp(1j * pos @ k)[:, None, None]; out += np.einsum("iaw,iax,i->wx", pp.conj(), ps, s.H); return np.sqrt(np.clip(e, 0, None)), np.linalg.eigvals(out)
def ball(h=.08):
    """The plain sphere, where the levels are known: 1 and 2."""
    q = even(np.zeros((0, 3)), lambda x: np.ones(len(x), bool), h); T = ConvexHull(q).simplices.copy(); x = q[T]; fl = np.einsum("ij,ij->i", np.cross(x[:, 1] - x[:, 0], x[:, 2] - x[:, 0]), x.sum(1)) < 0; T[fl] = T[fl][:, [0, 2, 1]]; S = Surface(q, T, q[T], np.arange(len(q)), np.zeros(3)); return {"step": h, "points": len(q), "levels": np.sqrt(S.levels(np.zeros(3), 6)).tolist()}
def level(x):
    """The formula, measured from a voxel's middle, and its slope. Added after: two terms may be mixed in, one that changes sign when voxels and gaps trade places (odd) and one that does not (lopsided)."""
    b, d = MIX[NOW[0]]; F, g = plain(x + math.pi / 4)
    if b: F3, g3 = plain(3 * (x + math.pi / 4)); F, g = F + b * F3, g + 3 * b * g3
    if d: y = 4 * (x + math.pi / 4); F, g = F + d * np.cos(y).sum(1), g - 4 * d * np.sin(y)
    return F, g
def plain(y):
    s, c = np.sin(y).T, np.cos(y).T; F = s[0] * s[1] * s[2] + s[0] * c[1] * c[2] + c[0] * s[1] * c[2] + c[0] * c[1] * s[2]
    g = np.array([c[0] * s[1] * s[2] + c[0] * c[1] * c[2] - s[0] * s[1] * c[2] - s[0] * c[1] * s[2], s[0] * c[1] * s[2] - s[0] * s[1] * c[2] + c[0] * c[1] * c[2] - c[0] * s[1] * s[2], s[0] * s[1] * c[2] - s[0] * c[1] * s[2] - c[0] * s[1] * s[2] + c[0] * c[1] * c[2]]).T; return F, g
def onto(P, T, waists, c, rounds=25):
    """Moves a covering onto the level surface F = c, spreading its points evenly along it; the waist points move by the formula alone, so that they still meet their partners."""
    w = np.zeros(len(P), bool); w[np.concatenate(waists)] = True; e = np.unique(np.sort(np.r_[T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], 1), axis=0); n = np.bincount(e.ravel(), minlength=len(P))
    def pull(x):
        for _ in range(12): F, g = level(x); d = ((F - c) / (g ** 2).sum(1))[:, None] * g; l = np.linalg.norm(d, axis=1)[:, None]; x = x - d * np.minimum(1, .3 / np.maximum(l, 1e-12))
        return x
    P = pull(P)
    for _ in range(rounds): a = np.zeros_like(P); np.add.at(a, e[:, 0], P[e[:, 1]]); np.add.at(a, e[:, 1], P[e[:, 0]]); P = np.where(w[:, None], P, pull(.5 * P + .5 * a / n[:, None]))
    g = level(P)[1]; assert abs(level(P)[0] - c).max() < 1e-9; return P, -g / np.linalg.norm(g, axis=1)[:, None]
def surface(shape, x, h):
    """The whole repeat. For spheres x is the waist; for the formula x is its level. Also the way between neighbors, the waist and the mean radius of a voxel."""
    if shape not in MIX:
        D = SHAPES[shape]; ring = brentq(lambda r: math.sqrt((1 + r) ** 2 - D * D / 4) - r - x, max(0, D / 2 - 1) + 1e-12, D / 2 * MEET - 1 + 1e-9); P, N, T, w = voxel(ring, D, h); return Surface(*join(P, N, T, w, D * E4), D * E4[0] / 2), D, x, 1.
    NOW[0] = shape; D = math.pi / 2 * MEET; f = D / 2; top = brentq(lambda t: level(f * E4[:1] + t * np.array([frame(E4[0])[0]]))[0][0] - x, 1e-6, 1.6); P, N, T, w = voxel(brentq(lambda r: math.sqrt((1 + r) ** 2 - 1) - r - min(max(top / f, .15), .6), 1e-9, .73), 2., h); P, N = onto(P * f, T, w, x); r = np.linalg.norm(P, axis=1); R = float(np.average(r, weights=np.bincount(T.ravel(), np.repeat(np.linalg.norm(np.cross(P[T][:, 1] - P[T][:, 0], P[T][:, 2] - P[T][:, 0]), axis=1), 3), len(P)))); s = Surface(*join(P, N, T, w, D * E4), D * E4[0] / 2); return s, D, float(np.linalg.norm(P[w[0]] - f * E4[0], axis=1).mean()), R
def places(D): return {"middle": np.zeros(3), "face": G[0] / 2 / D, "edge": (G[0] + G[1]) / 2 / D}
def widest(shape): D = SHAPES[shape]; return math.sqrt(MEET ** 2 * D * D / 4 - D * D / 4) - (D / 2 * MEET - 1)
def scan(shape, h):
    """Lowest levels, with their sign, as the neck widens, at each kind of place that stays put."""
    out = []; xs = [.95, .85, .7, .55, .4, .25, .12, 0.] if shape == "formula" else np.linspace(.1 if SHAPES[shape] >= 2 else math.sqrt(1 - SHAPES[shape] ** 2 / 4) + .01, widest(shape) - .004, 9 if shape in ("touching", "apart", "overlapping") else 5)
    for x in xs:
        s, D, a, R = surface(shape, float(x), h); row = {"at": float(x), "waist": a, "mean radius": R, "waist over radius": a / R, "points": s.n, "whole bend over 2 pi": float(s.bend.sum() / 2 / math.pi), "share of the voxels": share(s, D, a)}
        for p, k in places(D).items(): e, sg = s.signed(k, 4); row[p] = [(e * R).tolist(), (np.sort(sg.real) * R).tolist()]
        out.append(row)
    return out
def share(s, D, a):
    """The voxels' share of all space: what the surface encloses, over the repeat."""
    from store_net import VOL
    n = len(s.T) // 2; X = s.X[:n]; return float(2 * (np.einsum("ij,ij,i->", X.mean(1), s.nt[:n], s.A[:n]) + 2 * D * math.pi * a * a) / 3 / (VOL * D ** 3))
def alike(shape, x, h):
    """Added after. The lowest levels at the middle for one surface, with the voxels' share of space."""
    s, D, a, R = surface(shape, float(x), h); e, sg = s.signed(np.zeros(3), 4); return {"shape": shape, "level": x, "step": h, "points": s.n, "waist over radius": a / R, "share of the voxels": share(s, D, a), "levels": (e * R).tolist(), "signed": (np.sort(sg.real) * R).tolist()}
def balanced(h):
    """Added after. Speed by direction and the next level on the balanced surface, where voxels and gaps are alike."""
    s, D, a, R = surface("formula", 0., h); e0 = s.levels(np.zeros(3), 4); q = .15 / D; return {"levels at the middle": np.sqrt(np.clip(e0, 0, None) * R * R).tolist(), "speed by direction": [float(math.sqrt(s.levels(q * np.array(d) / np.linalg.norm(d), 2)[0] - e0[0]) / q) for d in ([1, 0, 0], [0, 0, 1], [1, 1, 0], [1, 1, 1], [1, 2, 3])]}
def zone(h, part, of):
    """Added after. The lowest level anywhere in the repeat, more than half a unit away from the middle, on the balanced surface."""
    s, D, a, R = surface("formula", 0., h); sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = lambda k: float(np.sqrt(((k - sh) ** 2).sum(1)).min()); u = (np.arange(6) + .5) / 6 - .5; pts = [np.array(v) @ G for v in itertools.product(u, repeat=3) if v[0] > 0][part::of]; pts = [k for k in pts if dist(k) > .5]; f = lambda k: math.sqrt(max(0, s.levels(k / D, 2)[0])) * R; v = [f(k) for k in pts]; r = minimize(lambda k: f(k) + 10 * max(0, .5 - dist(k)), pts[int(np.argmin(v))], method="Nelder-Mead", options=dict(maxiter=60, xatol=1e-3, fatol=1e-4)); return {"places": len(pts), "least on them": min(v), "after a search": float(r.fun), "there": dist(r.x), "half a unit out": f(np.array([.5, 0, 0]))}
def depth(h):
    """A coat of nested surfaces, each lifted evenly off the last: the voxels grow and the rings' inner sides shrink by the same amount."""
    ring = brentq(lambda r: math.sqrt((1 + r) ** 2 - 1) - r - .4, 1e-9, .7); out = []
    for up in np.linspace(0, ring - .02, 5): f = 1 + up; P, N, T, w = voxel((ring - up) / f, 2. / f, h); s = Surface(*join(P * f, N, T, w, 2. * E4), E4[0]); out.append({"lift": float(up), "radius": f, "waist": .4 + float(up), "levels": np.sqrt(s.levels(np.zeros(3), 2)).tolist(), "signed": np.sort(s.signed(np.zeros(3), 2)[1].real).tolist()})
    return out
if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[(float(x) if "." in x else int(x)) if x.lstrip('-')[0].isdigit() else x for x in a[1:]]); json.dump(r, open("_".join(a) + ".json", "w"), indent=1)
    if a[0] == "scan": [print(a[1], round(q["at"], 3), round(q["waist over radius"], 3), q["points"], round(q["share of the voxels"], 3), *[(p, np.round(q[p][0], 3).tolist(), np.round(q[p][1], 3).tolist()) for p in ("middle", "face", "edge")]) for q in r]
    else: print("_".join(a), json.dumps(r)[:1500])
