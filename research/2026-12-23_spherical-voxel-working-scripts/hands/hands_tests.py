"""Both hands at one level: a static search over arrangements of touching spheres and hop rules.
Usage: hands_tests.py <folder holding cp_bloch.py and corpus_loader.py> <out json>
Eigenvalues of fixed matrices only. Nothing is stepped in time.
Levels are eigenvalues of the neighbour matrix (the unit's energies are -t times them); lengths in sphere diameters d."""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, sys.argv[1])
from cp_bloch import Cell, PRIM as SRS_PRIM, A_CUBE

T0 = time.time()
TWO_PI = 2 * np.pi
s3 = np.sqrt(3.0)
SX = np.array([[0, 1], [1, 0]], complex); SY = np.array([[0, -1j], [1j, 0]], complex); SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
out = {}
def log(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)

# ------------------------------------------------------------------ arrangements
class Net:
    def __init__(self, A, B):
        self.A = np.array(A, float); self.B = np.array(B, float); self.n = len(self.B)
        self.G = TWO_PI * np.linalg.inv(self.A).T          # rows: reciprocal vectors
        self.Ainv = np.linalg.inv(self.A)
        self.nb = [[] for _ in range(self.n)]
        for s in range(self.n):
            for b in range(self.n):
                for T in itertools.product(range(-2, 3), repeat=3):
                    v = self.B[b] + np.array(T) @ self.A - self.B[s]
                    if abs(np.linalg.norm(v) - 1.0) < 1e-6:
                        self.nb[s].append((b, T, v))
        self.edges = []; self.eidx = {}
        for s in range(self.n):
            for (b, T, v) in self.nb[s]:
                key = (s, b, T); rev = (b, s, tuple(-t for t in T))
                if key in self.eidx or rev in self.eidx: continue
                self.eidx[key] = len(self.edges); self.edges.append((s, b, T))
        # arrays for fast assembly of the plain neighbour matrix (translation phases)
        self.hS = np.array([s for s in range(self.n) for _ in self.nb[s]])
        self.hB = np.array([b for s in range(self.n) for (b, T, v) in self.nb[s]])
        self.hT = np.array([np.array(T) @ self.A for s in range(self.n) for (b, T, v) in self.nb[s]])
        self.hV = np.array([v for s in range(self.n) for (b, T, v) in self.nb[s]])
    def coord(self): return [len(x) for x in self.nb]
    def edge_of(self, s, R, s2, R2):
        """undirected contact between vertex (s,R) and (s2,R2): (index, translation of its first end, sign)"""
        T = tuple(int(y - x) for x, y in zip(R, R2))
        if (s, s2, T) in self.eidx: return self.eidx[(s, s2, T)], tuple(R), +1
        return self.eidx[(s2, s, tuple(-t for t in T))], tuple(R2), -1

def plain_fn(net, sign=None):
    S, Bc, Tv, n = net.hS, net.hB, net.hT, net.n
    amp = np.ones(len(S)) if sign is None else sign
    def M(k):
        m = np.zeros((n, n), complex)
        np.add.at(m, (S, Bc), amp * np.exp(1j * (Tv @ k)))
        return m
    return M

def turn_fn(net, phi):
    n = net.n; c, s = np.cos(phi / 2), np.sin(phi / 2)
    rows, cols, amps, tv = [], [], [], []
    for a, b, T, v in zip(net.hS, net.hB, net.hT, net.hV):
        U = c * I2 - 1j * s * (v[0] * SX + v[1] * SY + v[2] * SZ)
        for i in range(2):
            for j in range(2):
                rows.append(2 * a + i); cols.append(2 * b + j); amps.append(U[i, j]); tv.append(T)
    rows = np.array(rows); cols = np.array(cols); amps = np.array(amps); tv = np.array(tv)
    def M(k):
        m = np.zeros((2 * n, 2 * n), complex)
        np.add.at(m, (rows, cols), amps * np.exp(1j * (tv @ k)))
        return m
    return M

def build_nets():
    C = Cell()
    Bs = C.bpos.copy()
    nets = {}
    nets["srs"] = Net(SRS_PRIM, Bs)
    nets["srs mirror"] = Net(SRS_PRIM, -Bs)
    # the two mirror forms in one cell: the mirror net is the inverse through a point chosen to keep the two farthest apart
    best = None
    for c in itertools.product(np.arange(8) / 8.0, repeat=3):
        cen = np.array(c) * A_CUBE
        B2 = 2 * cen - Bs
        dmin = min(np.linalg.norm(B2[j] + np.array(T) @ SRS_PRIM - Bs[i]) for i in range(4) for j in range(4)
                   for T in itertools.product(range(-1, 2), repeat=3))
        if best is None or dmin > best[0] + 1e-9: best = (dmin, cen, B2)
    out["pair_least_distance_between_the_two_nets"] = float(best[0])
    nets["srs pair"] = Net(SRS_PRIM, np.vstack([Bs, best[2]]))
    nets["ths"] = Net([[s3, 0, 0], [0, s3, 0], [s3 / 2, s3 / 2, 3.0]], [[0, 0, 0], [s3 / 2, 0, -0.5], [0, 0, 1.0], [0, s3 / 2, 1.5]])
    a = 4 / s3; nets["diamond"] = Net((a / 2) * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.0]]), [[0, 0, 0], [a / 4, a / 4, a / 4]])
    nets["simple cubic"] = Net(np.eye(3), [[0, 0, 0]])
    a = 2 / s3; nets["body-centred"] = Net((a / 2) * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.0]]), [[0, 0, 0]])
    a = np.sqrt(2.0); nets["face-centred"] = Net((a / 2) * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.0]]), [[0, 0, 0]])
    return nets

# ------------------------------------------------------------------ rings
def find_rings(net, length):
    """closed paths of the given length with no repeated sphere, one for each kind (kinds: alike up to a translation of the net)"""
    kinds = {}
    def dfs(path, seen):
        s, R = path[-1]
        if len(path) == length:
            for (b, T, v) in net.nb[s]:
                if (b, tuple(x + y for x, y in zip(R, T))) == path[0]:
                    verts = path
                    Rmin = min(v_[1] for v_ in verts)
                    key = frozenset(frozenset(((a[0], tuple(x - y for x, y in zip(a[1], Rmin))), (c[0], tuple(x - y for x, y in zip(c[1], Rmin)))))
                                    for a, c in zip(verts, verts[1:] + verts[:1]))
                    if key not in kinds:
                        kinds[key] = [(a[0], tuple(x - y for x, y in zip(a[1], Rmin))) for a in verts]
            return
        for (b, T, v) in net.nb[s]:
            nxt = (b, tuple(x + y for x, y in zip(R, T)))
            if nxt in seen: continue
            seen.add(nxt); path.append(nxt); dfs(path, seen); path.pop(); seen.discard(nxt)
    for s0 in range(net.n):
        st = (s0, (0, 0, 0)); dfs([st], {st})
    return list(kinds.values())

def doubled(net):
    offs = list(itertools.product((0, 1), repeat=3))
    B2 = np.array([net.B[s] + np.array(r) @ net.A for r in offs for s in range(net.n)])
    return Net(2 * net.A, B2), offs

def ring_rows(net, net2, offs, rings):
    """one row over GF(2) for each kind of ring and each of the eight places in the doubled cell"""
    oidx = {r: i for i, r in enumerate(offs)}
    def site(s, R):
        r = tuple(int(x) % 2 for x in R); T = tuple((int(x) - rr) // 2 for x, rr in zip(R, r))
        return oidx[r] * net.n + s, T
    rows = []
    for q, ring in enumerate(rings):
        for r0 in offs:
            row = np.zeros(len(net2.edges), np.uint8)
            cyc = [(s, tuple(x + y for x, y in zip(R, r0))) for (s, R) in ring]
            for a, c in zip(cyc, cyc[1:] + cyc[:1]):
                sa, Ta = site(*a); sc, Tc = site(*c)
                e, _, _ = net2.edge_of(sa, Ta, sc, Tc)
                row[e] ^= 1
            rows.append(row)
    return np.array(rows, np.uint8)

def gf2_reduce(Rw):
    """row-reduce over GF(2); returns reduced rows, the transform, pivot columns"""
    R = Rw.copy() % 2; m, n = R.shape; Tm = np.eye(m, dtype=np.uint8); piv = []; r = 0
    for c in range(n):
        if r >= m: break
        p = np.nonzero(R[r:, c])[0]
        if len(p) == 0: continue
        p = p[0] + r
        if p != r:
            R[[r, p]] = R[[p, r]]; Tm[[r, p]] = Tm[[p, r]]
        for i in range(m):
            if i != r and R[i, c]:
                R[i] ^= R[r]; Tm[i] ^= Tm[r]
        piv.append(c); r += 1
    return R, Tm, piv

# ------------------------------------------------------------------ the search engine
gfr = np.arange(8) / 8.0
GRID0 = np.array(list(itertools.product(gfr, repeat=3)))
GRID = np.vstack([GRID0, GRID0 + np.random.default_rng(7).random(3) / 8.0])
def fib(n):
    i = np.arange(n) + 0.5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)
DIR200 = fib(200); DIR60 = fib(60)

def lev(M, k): return np.linalg.eigvalsh(M(k))

def nm(f, x0, scale=0.05, maxfev=600):
    sim = np.vstack([x0] + [x0 + scale * e for e in np.eye(3)])
    r = minimize(f, x0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=1e-11, fatol=1e-15, maxfev=maxfev))
    sim = np.vstack([r.x] + [r.x + 1e-4 * e for e in np.eye(3)])
    r = minimize(f, r.x, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=1e-12, fatol=1e-16, maxfev=maxfev))
    return r.x, r.fun

def turning(M, k0, nu, rad=0.01, nth=24, nph=48):
    """flux of the curvature of the levels from index nu upward, out of a small sphere, over 2 pi"""
    th = np.linspace(0, np.pi, nth + 1); ph = TWO_PI * np.arange(nph) / nph
    U = [[None] * nph for _ in range(nth + 1)]
    for i, t in enumerate(th):
        for j in range(nph):
            q = rad * np.array([np.sin(t) * np.cos(ph[j]), np.sin(t) * np.sin(ph[j]), np.cos(t)])
            w, V = np.linalg.eigh(M(k0 + q)); U[i][j] = V[:, nu:]
    d = lambda a, b: np.linalg.det(a.conj().T @ b)
    tot = 0.0
    for i in range(nth):
        for j in range(nph):
            j2 = (j + 1) % nph
            z = d(U[i][j], U[i + 1][j]) * d(U[i + 1][j], U[i + 1][j2]) * d(U[i + 1][j2], U[i][j2]) * d(U[i][j2], U[i][j])
            tot += np.angle(z)
    return tot / TWO_PI
out["turning_convention_upper_branch_of_sigma_dot_q"] = float(turning(lambda k: k[0] * SX + k[1] * SY + k[2] * SZ, np.zeros(3), 1))

def sphere_gaps(M, k0, nu, rad, dirs=DIR200):
    """least and greatest gap on a small sphere; the least is searched for over the sphere, not only sampled"""
    gapf = lambda n: float(np.diff(lev(M, k0 + rad * n)[nu - 1:nu + 1])[0])
    g = np.array([gapf(n) for n in dirs]); gmin = float(g.min())
    f = lambda a: gapf(np.array([np.sin(a[0]) * np.cos(a[1]), np.sin(a[0]) * np.sin(a[1]), np.cos(a[0])]))
    for i in np.argsort(g)[:5]:
        n = dirs[i]; t0 = float(np.arccos(n[2])); p0 = float(np.arctan2(n[1], n[0]))
        r = minimize(f, [t0, p0], method="Nelder-Mead",
                     options=dict(initial_simplex=[[t0, p0], [t0 + 0.1, p0], [t0, p0 + 0.1]], xatol=1e-9, fatol=1e-16, maxfev=300))
        gmin = min(gmin, float(r.fun))
    return gmin, float(g.max())

def point_info(M, G, k0, nu, N):
    w = lev(M, k0); L = 0.5 * (w[nu - 1] + w[nu])
    g1 = sphere_gaps(M, k0, nu, 0.01); g2 = sphere_gaps(M, k0, nu, 0.02)
    r1 = g1[0] / g1[1] if g1[1] > 0 else 0.0; r2 = g2[0] / g2[1] if g2[1] > 0 else 0.0
    grow = g2[1] / g1[1] if g1[1] > 0 else float("nan")
    return dict(frac=[float(x) for x in (k0 @ np.linalg.inv(G)) % 1.0], k=[float(x) for x in k0], level=float(L),
                levels_meeting=int((np.abs(w - L) < 1e-6).sum()), least_over_greatest_gap=[r1, r2], growth=float(grow),
                alone=bool(r1 >= 0.02 and r2 >= 0.02), near_alone=bool(min(r1, r2) >= 0.01),
                straight=bool(1.8 <= grow <= 2.2), near_straight=bool(0.9 <= grow <= 4.4))

def find_meetings(M, G, nu, starts, known):
    """minimise the gap between levels nu-1 and nu from the given starts; returns new places (gap below 1e-8), merged by position"""
    gap = lambda k: float(np.diff(lev(M, k)[nu - 1:nu + 1])[0])
    Ginv = np.linalg.inv(G); new = []
    for x0 in starts:
        x, f = nm(gap, x0)
        if f > 1e-8: continue
        fr = (x @ Ginv) % 1.0; fr[fr > 1 - 1e-6] = 0.0
        if any(np.abs(((fr - p + 0.5) % 1.0) - 0.5).max() < 1e-5 for p in known + new): continue
        new.append(fr)
    return new

def analyse(M, G, N, full=True, label=""):
    """for every whole filling: the sea's top against the empty levels"""
    K = GRID @ G
    W = np.array([lev(M, k) for k in K])
    res = {}
    rng = np.random.default_rng(11)
    for nu in range(1, N):
        top_i = np.argsort(-W[:, nu - 1])[:6]; bot_i = np.argsort(W[:, nu])[:6]
        ov = float(W[:, nu - 1].max() - W[:, nu].min())
        if ov > 1e-7:
            res[nu] = dict(verdict="surface", overlap_on_grid=ov); continue
        top = max(-nm(lambda k: -lev(M, k)[nu - 1], K[i])[1] for i in top_i)
        bot = min(nm(lambda k: lev(M, k)[nu], K[i])[1] for i in bot_i)
        ov2 = float(top - bot)
        if ov2 > 1e-7:
            res[nu] = dict(verdict="surface", overlap_on_grid=ov, overlap_refined=ov2, note="pockets between grid points"); continue
        if ov2 < -1e-7:
            res[nu] = dict(verdict="gap", gap=-ov2); continue
        # the two meet: where?
        gi = np.argsort(W[:, nu] - W[:, nu - 1])[:20]
        pts = find_meetings(M, G, nu, [K[i] for i in gi], [])
        if len(pts) == 0:
            res[nu] = dict(verdict="meet, place not found", overlap_refined=ov2); continue
        infos = []
        for p in pts:
            infos.append(point_info(M, G, p @ G, nu, N))
            if not infos[-1]["alone"]: break
        if not all(i["alone"] for i in infos):
            und = all(i["near_alone"] for i in infos)
            res[nu] = dict(verdict="undecided" if und else "meet on lines or a surface", overlap_refined=ov2, places_tried=len(pts),
                           least_ratio=float(min(min(i["least_over_greatest_gap"]) for i in infos)))
            continue
        if not full:
            res[nu] = dict(verdict="meet at points (not carried further)", overlap_refined=ov2, places=len(pts)); continue
        more = find_meetings(M, G, nu, [rng.random(3) @ G for _ in range(300)], pts); pts += more
        again = find_meetings(M, G, nu, [rng.random(3) @ G for _ in range(300)], pts)
        infos = [point_info(M, G, p @ G, nu, N) for p in pts + again]
        lv = [i["level"] for i in infos]
        d = dict(overlap_refined=ov2, places=len(pts), new_places_in_second_search=len(again), level_spread=float(max(lv) - min(lv)))
        if max(lv) - min(lv) > 1e-7:
            d["verdict"] = "surface"; d["note"] = "meeting points at different levels: pockets"; d["points"] = infos; res[nu] = d; continue
        P2 = all(i["alone"] for i in infos) and len(again) == 0
        P3 = all(i["straight"] for i in infos)
        for i in infos:
            i["turning"] = float(turning(M, np.array(i["k"]), nu))
            m = i["levels_meeting"] // 2
            sp = np.array([np.abs(lev(M, np.array(i["k"]) + 1e-3 * n)[nu - m:nu + m] - i["level"]) / 1e-3 for n in DIR60])
            i["speed_least"] = float(sp.min()); i["speed_greatest"] = float(sp.max())
        cs = [round(i["turning"]) for i in infos]
        P4 = (any(c > 0 for c in cs) and any(c < 0 for c in cs)) or any(i["levels_meeting"] >= 4 and abs(round(i["turning"])) < i["levels_meeting"] // 2 for i in infos)
        smin = min(i["speed_least"] for i in infos); smax = max(i["speed_greatest"] for i in infos)
        P5 = bool(smax - smin <= 0.01 * smax)
        # largest slope of any level over the grid, by central differences
        h = 1e-5; vmax = 0.0
        for k in K:
            g = np.array([(lev(M, k + h * e) - lev(M, k - h * e)) / (2 * h) for e in np.eye(3)])
            vmax = max(vmax, float(np.sqrt((g ** 2).sum(0)).max()))
        P6 = bool(vmax <= smax * (1 + 1e-6))
        und = (not (P2 and P3)) and all(i["near_alone"] and i["near_straight"] for i in infos) and len(again) == 0
        d.update(P1=True, P2=bool(P2), P3=bool(P3), P4=bool(P4), P5=P5, P6=P6, speed=[smin, smax], largest_slope_on_grid=vmax,
                 turning_sum=float(sum(i["turning"] for i in infos)), points=infos,
                 verdict="FOUND" if (P2 and P3 and P4) else ("undecided" if und else "meet at points, not found"))
        res[nu] = d
    return res, W

def summary(res):
    """short form: the verdict at each filling and the nearest miss"""
    v = {str(nu): r["verdict"] for nu, r in res.items()}
    ovs = [(r.get("overlap_refined", r.get("overlap_on_grid")), nu) for nu, r in res.items() if r["verdict"] == "surface"]
    return dict(verdicts=v, least_overlap=(list(min(ovs)) if ovs else None), found=[int(nu) for nu, r in res.items() if r["verdict"] == "FOUND"],
                undecided=[int(nu) for nu, r in res.items() if r["verdict"] == "undecided"])

# ------------------------------------------------------------------ build
nets = build_nets()
out["arrangements"] = {}
for name, net in nets.items():
    out["arrangements"][name] = dict(spheres_in_a_cell=net.n, contacts_to_a_sphere=sorted(set(net.coord())), contacts_in_a_cell=len(net.edges),
                                     contacts_less_spheres=len(net.edges) - net.n)
log("arrangements", {k: (v["spheres_in_a_cell"], v["contacts_to_a_sphere"]) for k, v in out["arrangements"].items()},
    "pair distance", out["pair_least_distance_between_the_two_nets"])

# ------------------------------------------------------------------ H0 (a), (b)
srs = nets["srs"]; Ms = plain_fn(srs); Mm = plain_fn(nets["srs mirror"])
Ppt = (np.pi / A_CUBE) * np.array([1.0, 1.0, 1.0])
H0 = dict(levels_centre=[float(x) for x in lev(Ms, np.zeros(3))], levels_P=[float(x) for x in lev(Ms, Ppt)])
H0["turning"] = {}
for nm_, M_ in (("srs", Ms), ("srs mirror", Mm)):
    for pn, kp in (("P", Ppt), ("-P", -Ppt)):
        H0["turning"][f"{nm_}, {pn}, level +root3"] = float(turning(M_, kp, 3, rad=0.05, nth=48, nph=96))
        H0["turning"][f"{nm_}, {pn}, level -root3"] = float(turning(M_, kp, 1, rad=0.05, nth=48, nph=96))
out["H0ab"] = H0; log("H0ab", H0)

# ------------------------------------------------------------------ Rule 0: the plain hop (H1), and the pair (H2)
out["rule0"] = {}
for name, net in nets.items():
    M = plain_fn(net)
    if net.n == 1:
        out["rule0"][name] = dict(levels=1, note="one level; no whole filling"); continue
    res, W = analyse(M, net.G, net.n, label=name)
    out["rule0"][name] = dict(levels=net.n, per_filling=res, **summary(res))
    log("rule 0", name, summary(res))
# the pair against srs on the grid, and the refined overlap at the two-part level
Kg = GRID @ srs.G; Mp = plain_fn(nets["srs pair"])
dev = max(np.abs(lev(Mp, k) - np.repeat(lev(Ms, k), 2)).max() for k in Kg)
def refined_overlap(M, G, nu):
    K = GRID @ G; W = np.array([lev(M, k) for k in K])
    top = max(-nm(lambda k: -lev(M, k)[nu - 1], K[i])[1] for i in np.argsort(-W[:, nu - 1])[:6])
    bot = min(nm(lambda k: lev(M, k)[nu], K[i])[1] for i in np.argsort(W[:, nu])[:6])
    return float(top - bot)
out["H2"] = dict(pair_levels_against_srs_twice=float(dev), overlap_filled_to_upper_two_part_level=refined_overlap(Mp, srs.G, 6),
                 overlap_filled_to_lower_two_part_level=refined_overlap(Mp, srs.G, 2), root3_minus_1=float(s3 - 1),
                 levels_at_P=[float(x) for x in lev(Mp, Ppt)])
log("H2", out["H2"])

# ------------------------------------------------------------------ Rule 1: half-turn rings alike by kind
out["rule1"] = {}
RINGS = {}
for name in ("srs", "ths", "diamond", "simple cubic", "body-centred", "face-centred"):
    net = nets[name]
    net2, offs = doubled(net)
    need = len(net2.edges) - net2.n + 1 - 3
    rings = []; L = 3; lens = []
    while True:
        r = find_rings(net, L)
        if r:
            rings += r; lens.append(L)
            rows = ring_rows(net, net2, offs, rings)
            Rr, Tm, piv = gf2_reduce(rows)
            if len(piv) >= need: break
        L += 1
        if lens and L > lens[0] + 2: break      # stop two lengths past the shortest; the rank is recorded as it stands
    if name not in RINGS: RINGS[name] = find_rings(net, lens[0])
    nk = len(rings)
    info = dict(ring_lengths=lens, kinds_of_ring=nk, rank=len(piv), needed=need, doubled_cell_spheres=net2.n, doubled_cell_contacts=len(net2.edges))
    # map each directed hop of the doubled net to its contact
    hop_edge = []
    for s in range(net2.n):
        for (b, T, v) in net2.nb[s]:
            key = (s, b, T)
            hop_edge.append(net2.eidx[key] if key in net2.eidx else net2.eidx[(b, s, tuple(-t for t in T))])
    hop_edge = np.array(hop_edge)
    pats = []
    for bits in itertools.product((0, 1), repeat=nk):
        F = np.repeat(np.array(bits, np.uint8), 8)
        Fp = (Tm.astype(int) @ F.astype(int)) % 2
        if Fp[len(piv):].any(): continue
        x = np.zeros(len(net2.edges), np.uint8)
        for r_, c_ in enumerate(piv): x[c_] = Fp[r_]
        assert (((rows.astype(int) @ x.astype(int)) % 2) == F).all()
        pats.append((bits, x))
    info["patterns_that_can_be_laid"] = len(pats); info["patterns"] = []
    log("rule 1", name, {k: v for k, v in info.items() if k != "patterns"})
    kinds = {}
    for bits, x in pats:
        sg = 1.0 - 2.0 * x[hop_edge]
        M = plain_fn(net2, sign=sg)
        res, W = analyse(M, net2.G, net2.n, label=f"{name} {bits}")
        key = tuple(np.round(np.sort(W[:512].ravel()), 6))
        kid = kinds.setdefault(key, len(kinds))
        topi = np.argsort(-W[:, -1])[:6]
        top = max(-nm(lambda k: -lev(M, k)[-1], (GRID @ net2.G)[i])[1] for i in topi)
        sm = summary(res)
        rec = dict(half_turn_kinds=list(bits), kind_by_levels=kid, largest_level=float(top), largest_level_on_centred_grid=float(W[:512, -1].max()), **sm)
        rec["meets"] = {str(nu): r for nu, r in res.items() if r["verdict"] != "surface" and r["verdict"] != "gap"}
        rec["gaps"] = {str(nu): r["gap"] for nu, r in res.items() if r["verdict"] == "gap"}
        info["patterns"].append(rec)
        log("  pattern", bits, "kind", kid, "largest level %.5f" % top, "found", sm["found"], "undecided", sm["undecided"],
            "least overlap", sm["least_overlap"], "other meets", {nu: r["verdict"] for nu, r in rec["meets"].items()}, "gaps", list(rec["gaps"]))
    info["kinds_by_levels"] = len(kinds)
    out["rule1"][name] = info

# ------------------------------------------------------------------ Rule 2: a two-state unit that turns as it hops
ANG = [7.5 * i for i in range(25)] + [float(np.degrees(np.arccos(1 / 3))), float(np.degrees(np.arccos(-1 / 3)))]
out["rule2"] = {}
for name in ("simple cubic", "body-centred", "face-centred", "diamond", "ths"):
    net = nets[name]; out["rule2"][name] = {}
    for a in sorted(ANG):
        M = turn_fn(net, np.radians(a))
        res, W = analyse(M, net.G, 2 * net.n, label=f"{name} {a}")
        sm = summary(res)
        rec = dict(**sm)
        rec["meets"] = {str(nu): r for nu, r in res.items() if r["verdict"] != "surface" and r["verdict"] != "gap"}
        rec["gaps"] = {str(nu): r["gap"] for nu, r in res.items() if r["verdict"] == "gap"}
        out["rule2"][name]["%.4f" % a] = rec
        log("rule 2", name, "%.4f" % a, "found", sm["found"], "undecided", sm["undecided"], "least overlap", sm["least_overlap"],
            "other meets", {nu: r["verdict"] for nu, r in rec["meets"].items()}, "gaps", list(rec["gaps"]))

# H8(b): simple cubic, the eight points at every angle
sc = nets["simple cubic"]; H8b = {}
for a in sorted(ANG):
    if a == 0.0: continue
    M = turn_fn(sc, np.radians(a)); rec = []
    for corner in itertools.product((0, 1), repeat=3):
        k0 = np.pi * np.array(corner, float); w = lev(M, k0); m = sum(corner)
        rec.append(dict(m=m, levels=[float(x) for x in w], formula=float(2 * np.cos(np.radians(a) / 2) * (3 - 2 * m)), turning=float(turning(M, k0, 1))))
    H8b["%.4f" % a] = rec
out["H8b"] = H8b
log("H8b worst level deviation", max(abs(x - r["formula"]) for v in H8b.values() for r in v for x in r["levels"]))

# ------------------------------------------------------------------ H0(d) and H10: our net, two-state unit at 120 degrees
M120 = turn_fn(srs, np.radians(120.0))
rng = np.random.default_rng(5)
pts = find_meetings(M120, srs.G, 4, [rng.random(3) @ srs.G for _ in range(300)], [])
pts += find_meetings(M120, srs.G, 4, [rng.random(3) @ srs.G for _ in range(300)], pts)
rec = []
for p in pts:
    k0 = p @ srs.G; w = lev(M120, k0)
    # nearest image to the origin, to read the place along a body diagonal
    cand = [k0 + np.array(T) @ srs.G for T in itertools.product(range(-2, 3), repeat=3)]
    kk = min(cand, key=lambda v: np.linalg.norm(v))
    u = kk * A_CUBE / TWO_PI
    rec.append(dict(k_in_2pi_over_a=[float(x) for x in u], level=float(0.5 * (w[3] + w[4])), gap=float(w[4] - w[3]), turning=float(turning(M120, k0, 4, rad=0.004)),
                    on_body_diagonal=bool(np.abs(np.abs(u) - np.abs(u).mean()).max() < 1e-6)))
out["H10"] = rec
log("H10", len(rec), "points; levels", sorted(set(round(r["level"], 6) for r in rec)), "turning by level",
    {lv: sorted(set(round(r["turning"]) for r in rec if round(r["level"], 6) == lv)) for lv in sorted(set(round(r["level"], 6) for r in rec))})

# ------------------------------------------------------------------ H11: light on each net (one number on each contact; ring sums)
D21 = [np.array(v, float) / np.linalg.norm(v) for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [2, 1, 0], [3, 2, 1])] + \
      [v / np.linalg.norm(v) for v in np.random.default_rng(11).normal(size=(16, 3))]
out["light"] = {}
for name in ("srs", "ths", "diamond", "simple cubic", "body-centred", "face-centred"):
    net = nets[name]; rings = RINGS[name]; E = len(net.edges)
    def curl(k):
        Bm = np.zeros((len(rings), E), complex)
        for q, ring in enumerate(rings):
            for a, c in zip(ring, ring[1:] + ring[:1]):
                e, R, sg = net.edge_of(a[0], a[1], c[0], c[1])
                Bm[q, e] += sg * np.exp(1j * (k @ (np.array(R) @ net.A)))
        return Bm
    def w2(k):
        Bm = curl(k); return np.linalg.eigvalsh(Bm.conj().T @ Bm)
    rec = dict(ring_length=len(rings[0]), kinds_of_ring=len(rings), contacts_less_spheres=E - net.n)
    cnt = []; c2 = []
    for n_ in D21:
        w = w2(1e-3 * n_); sel = (w > 1e-12) & (w < 1e-3)
        cnt.append(int(sel.sum())); c2 += [float(x / 1e-6) for x in w[sel]]
    rec["waves_going_to_zero_by_direction"] = sorted(set(cnt)); rec["c2_least"] = min(c2) if c2 else None; rec["c2_greatest"] = max(c2) if c2 else None
    rgen = np.random.default_rng(3); nz = []
    for _ in range(50):
        k = rgen.random(3) @ net.G; w = w2(k); nz.append(int((w > 1e-9).sum()))
    rec["waves_at_a_general_wave_vector"] = sorted(set(nz))
    if name == "simple cubic":
        worst = 0.0
        for _ in range(50):
            k = rgen.uniform(-np.pi, np.pi, 3); w = w2(k); f = 4 * (np.sin(k / 2) ** 2).sum()
            worst = max(worst, abs(w[0]), abs(w[1] - f), abs(w[2] - f))
        rec["worst_deviation_from_formula"] = float(worst)
    out["light"][name] = rec; log("light", name, rec)

out["seconds"] = time.time() - T0
json.dump(out, open(sys.argv[2], "w"), indent=1)
log("done")
