"""Linking the two hands: the fixed lines J0 to J11 and the reported items R1 of the test note.
Usage: link_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json>
Eigenvalues and null spaces of small fixed matrices, static solves and searches for least values of fixed functions.
Nothing is stepped in time. Levels are eigenvalues of the neighbour matrix (hop t = 1); lengths in sphere diameters d."""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh as geigh

CP, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0], CP, OUT]
exec(compile(open(SRC).read().split("# ------------------------------------------------------------------ build")[0], "hands_tests_definitions", "exec"), globals())
res = {}
RNG = np.random.default_rng(20261223)
fro = np.linalg.norm

# ------------------------------------------------------------------ matrices as lists of hops
class Hops:
    """a matrix function of the wave vector: entry [r, c] is the sum of amp * exp(i disp.k)"""
    def __init__(self, n, rows, cols, amps, disp):
        self.n = n; self.rows = np.array(rows, int); self.cols = np.array(cols, int)
        self.amps = np.array(amps, complex); self.disp = np.array(disp, float).reshape(-1, 3)
    def __call__(self, k):
        m = np.zeros((self.n, self.n), complex)
        np.add.at(m, (self.rows, self.cols), self.amps * np.exp(1j * (self.disp @ k)))
        return m
    def d(self, k, i):
        m = np.zeros((self.n, self.n), complex)
        np.add.at(m, (self.rows, self.cols), 1j * self.disp[:, i] * self.amps * np.exp(1j * (self.disp @ k)))
        return m
    def scaled(self, c): return Hops(self.n, self.rows, self.cols, c * self.amps, self.disp)
    def strength(self):
        """the root of the summed squares of the link's hops and levels: its size as a link, whatever the place in the zone"""
        tot = {}
        for r, c, a, d in zip(self.rows, self.cols, self.amps, self.disp):
            key = (int(r), int(c)) + tuple(np.round(d, 6)); tot[key] = tot.get(key, 0) + a
        return float(np.sqrt(sum(abs(a) ** 2 for a in tot.values())))
def combo(hl, cs):
    n = hl[0].n
    return Hops(n, np.concatenate([h.rows for h in hl]), np.concatenate([h.cols for h in hl]),
                np.concatenate([c * h.amps for h, c in zip(hl, cs)]), np.vstack([h.disp for h in hl]))
def level_on(n, s): return Hops(n, [s], [s], [1.0], [[0, 0, 0]])
def join(n, s, b, v, tau=1.0): return Hops(n, [s, b], [b, s], [tau, np.conj(tau)], [v, -np.array(v)])

# ------------------------------------------------------------------ the meeting space and the three parts
def herm_basis(n):
    B = []
    for i in range(n):
        E = np.zeros((n, n), complex); E[i, i] = 1; B.append(E)
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((n, n), complex); E[i, j] = -1j / np.sqrt(2); E[j, i] = 1j / np.sqrt(2); B.append(E)
    return B
def null_proj(maps, HB, tol=1e-9):
    L = np.array([np.concatenate([np.concatenate([f(b).real.ravel(), f(b).imag.ravel()]) for f in maps]) for b in HB]).T
    u, s, vt = np.linalg.svd(L)
    s = np.concatenate([s, np.zeros(vt.shape[0] - len(s))])
    N = vt[s < tol * s.max()].T
    return N @ N.T, N.shape[1]

class Meeting:
    def __init__(self, M, k0, idx, v):
        self.M = M; self.k0 = np.array(k0, float); self.v = v
        w, U = np.linalg.eigh(M(self.k0)); self.P = U[:, idx]; self.n = len(idx); self.level = float(w[idx].mean())
        self.spread = float(w[idx].max() - w[idx].min()); self.wall = w
        P = self.P
        self.G = [P.conj().T @ M.d(self.k0, i) @ P for i in range(3)]
        self.clifford = float(max(fro(self.G[i] @ self.G[j] + self.G[j] @ self.G[i] - 2 * v * v * (i == j) * np.eye(self.n)) for i in range(3) for j in range(3)))
        X = -1j * self.G[0] @ self.G[1] @ self.G[2] / v ** 3; self.X = 0.5 * (X + X.conj().T)
        self.X_antiherm = float(fro(X - X.conj().T)); self.xe = np.linalg.eigvalsh(self.X)
        self.HB = herm_basis(self.n)
        self.PiR, self.dR = null_proj([lambda W, g=g: W @ g + g @ W for g in self.G], self.HB)
        self.PiS, self.dS = null_proj([lambda W, g=g: W @ g - g @ W for g in self.G], self.HB)
        self.cross = float(fro(self.PiR @ self.PiS))
    def coef(self, W): return np.array([np.trace(b @ W).real for b in self.HB])
    def mat(self, c): return sum(ci * b for ci, b in zip(c, self.HB))
    def act(self, V): return self.P.conj().T @ V(self.k0) @ self.P
    def parts(self, V):
        """size of the link at the meeting place; norms of its rest-rate part, level part, remainder; its part along X; the rest rates"""
        W = self.act(V); c = self.coef(W); cm = self.PiR @ c; cs = self.PiS @ c; cr = c - cm - cs
        return dict(size=float(fro(V(self.k0))), action=float(fro(W)), rest=float(fro(cm)), level=float(fro(cs)), remainder=float(fro(cr)),
                    alongX=float(abs(np.trace(self.X @ W).real) / np.sqrt(self.n)), rates=self.rates(self.mat(cm)))
    def rates(self, Wm):
        ev = np.sort(np.clip(np.linalg.eigvalsh(Wm @ Wm).real, 0, None)); h = self.n // 2
        return [float(np.sqrt(ev[h:].mean())), float(np.sqrt(ev[:h].mean()))] if self.n == 8 else [float(np.sqrt(ev.mean()))]
    def family(self, Vs, tol=1e-9):
        """ranks of the actions of a family, and the clean links in it"""
        A = np.array([self.coef(self.act(V)) for V in Vs]).T
        sz = np.array([fro(V(self.k0)) for V in Vs]); A = A / sz
        rk = lambda Mx: int((np.linalg.svd(Mx, compute_uv=False) > tol * max(1.0, np.linalg.svd(A, compute_uv=False).max())).sum()) if Mx.size else 0
        AR = self.PiR @ A; AS = self.PiS @ A
        xrow = np.array([abs(np.trace(self.X @ self.mat(A[:, j])).real) for j in range(A.shape[1])])
        Aperp = A - AR
        u, s, vt = np.linalg.svd(Aperp); s = np.concatenate([s, np.zeros(vt.shape[0] - len(s))])
        Nc = vt[s < tol * np.linalg.svd(A, compute_uv=False).max()].T          # coefficient vectors of links with no level part and no remainder
        acts = A @ Nc if Nc.size else np.zeros((A.shape[0], 0))
        if acts.size:
            ua, sa, vta = np.linalg.svd(acts, full_matrices=False); keep = sa > tol * max(1.0, sa.max())
            basis = [self.mat(ua[:, j]) for j in np.nonzero(keep)[0]]
            best = Nc @ vta[0]                                                   # the clean mixture with the largest action for its coefficient length
        else: basis = []; best = None
        single = float(max(fro(AR[:, j]) for j in range(A.shape[1])))
        return dict(numbers=len(Vs), actions=rk(A), rest=rk(AR), level=rk(AS), alongX=bool(xrow.max() > 1e-9), clean=len(basis),
                    largest_rest_part_of_one_element_over_its_size=single), basis, (best / sz if best is not None else None)

def copies(mt, basis):
    """are the two copies' rest rates equal in every mixture of these clean actions; if not, the largest contrast"""
    if not basis: return dict(clean=0)
    n = mt.n; dev = 0.0
    for a in range(len(basis)):
        for b in range(a, len(basis)):
            C = basis[a] @ basis[b] + basis[b] @ basis[a]; dev = max(dev, float(fro(C - np.trace(C) / n * np.eye(n))))
    def con(c):
        W = sum(ci * b for ci, b in zip(c, basis)); r = mt.rates(W)
        return (r[0] - r[1]) / (r[0] + r[1]) if r[0] + r[1] > 1e-14 else 0.0
    best = 0.0; cb = None
    for _ in range(40):
        c0 = RNG.normal(size=len(basis)); r = minimize(lambda c: -con(c), c0, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxfev=4000))
        if -r.fun > best: best = float(-r.fun); cb = r.x
    return dict(clean=len(basis), largest_miss_of_an_anticommutator=dev, equal=bool(dev < 1e-9), differ=bool(dev > 1e-6), largest_contrast=best,
                one_copy_left_with_none=bool(best > 1 - 1e-6)), cb

def lay_sign(net, bits):
    net2, offs = doubled(net); L = 3
    while True:
        rings = find_rings(net, L)
        if rings: break
        L += 1
    rows = ring_rows(net, net2, offs, rings); Rr, Tm, piv = gf2_reduce(rows)
    hop_edge = []
    for s in range(net2.n):
        for (b, T, v) in net2.nb[s]:
            key = (s, b, T); hop_edge.append(net2.eidx[key] if key in net2.eidx else net2.eidx[(b, s, tuple(-t for t in T))])
    hop_edge = np.array(hop_edge)
    F = np.repeat(np.array(bits, np.uint8), 8); Fp = (Tm.astype(int) @ F.astype(int)) % 2
    assert not Fp[len(piv):].any()
    x = np.zeros(len(net2.edges), np.uint8)
    for r_, c_ in enumerate(piv): x[c_] = Fp[r_]
    return net2, offs, 1.0 - 2.0 * x[hop_edge], len(rings), L

def second_pairs(net2, dist):
    prs = set(); outl = []
    for s in range(net2.n):
        for b in range(net2.n):
            for T in itertools.product(range(-3, 4), repeat=3):
                v = net2.B[b] + np.array(T) @ net2.A - net2.B[s]
                if abs(np.linalg.norm(v) - dist) < 1e-6:
                    key = (s, b, T); rev = (b, s, tuple(-t for t in T))
                    if key in prs or rev in prs: continue
                    prs.add(key); outl.append((s, b, np.array(T) @ net2.A, v))
    return outl

def zone_least_gap(Mf, G, lo):
    K = GRID @ G; g = np.array([np.diff(lev(Mf, k)[lo:lo + 2])[0] for k in K]); best = float(g.min())
    for i in np.argsort(g)[:6]:
        x, f = nm(lambda k: float(np.diff(lev(Mf, k)[lo:lo + 2])[0]), K[i]); best = min(best, float(f))
    return best

nets = build_nets()
log("nets built")

# ================================================================== simple cubic and diamond
def cubic_or_diamond(name, bits, kstart, idx, v, dist2, searched):
    r = {}
    net2, offs, sign, nk, L = lay_sign(nets[name], bits); n = net2.n
    M = Hops(n, net2.hS, net2.hB, sign, net2.hT)
    k0 = np.array(kstart, float)
    if searched:
        f = lambda k: float(np.ptp(lev(M, k)[idx])); k0, fv = nm(f, k0, scale=0.01)
    mt = Meeting(M, k0, idx, v)
    r["J0"] = dict(spheres=n, contacts=len(net2.edges), ring_length=L, kinds_of_ring=nk, k0=[float(x) for x in k0], distance_from_the_named_place=float(np.linalg.norm(k0 - np.array(kstart))),
                   levels_at_k0=[float(x) for x in mt.wall], meeting_level=mt.level, spread_of_the_meeting_levels=mt.spread,
                   clifford_miss=mt.clifford, X_eigenvalues=[float(x) for x in mt.xe], rest_rate_space=mt.dR, level_space=mt.dS, overlap_of_the_two_spaces=mt.cross)
    log(name, "J0", {k: r["J0"][k] for k in ("k0", "meeting_level", "spread_of_the_meeting_levels", "clifford_miss", "rest_rate_space", "level_space")}, "X", np.round(mt.xe, 9))
    # families
    lv = [level_on(n, s) for s in range(n)]
    ct = [join(n, s, b, np.array(T) @ net2.A) for (s, b, T) in net2.edges]
    sp = second_pairs(net2, dist2); sn = [join(n, s, b, Tv) for (s, b, Tv, vv) in sp]
    fams = {"levels": lv, "contacts": ct, "second neighbours": sn, "levels and contacts": lv + ct, "levels, contacts and second neighbours": lv + ct + sn}
    r["families"] = {}; bases = {}; bestc = {}
    for nm_, Vs in fams.items():
        d, basis, best = mt.family(Vs); r["families"][nm_] = d; bases[nm_] = basis; bestc[nm_] = best
        log(name, "family", nm_, d)
    colour = np.array([(-1.0) ** int(round(net2.B[s].sum())) for s in range(n)]) if name == "simple cubic" else np.array([(-1.0) ** (s % 2) for s in range(n)])
    # check the colouring: every contact joins unlike colours
    assert all(colour[s] != colour[b] for (s, b, T) in net2.edges)
    D = combo(lv, colour); r["two_colour_level"] = mt.parts(D)
    W = mt.act(D); r["two_colour_level"]["square_minus_unit"] = float(fro(W @ W - np.eye(mt.n)))
    log(name, "two-colour level", r["two_colour_level"])
    return r, net2, M, mt, fams, bases, bestc, D, colour, sign

# ---- simple cubic
rc, net2c, Mc, mtc, famc, basc, bestc_c, Dc, colc, signc = cubic_or_diamond("simple cubic", (1, 1, 1), [np.pi / 2] * 3, list(range(8)), 2.0, np.sqrt(2.0), False)
# J1: the eight patterns of level
pats = {}
for p in itertools.product((0, 1), repeat=3):
    sg = np.array([(-1.0) ** int(round(np.dot(p, net2c.B[s]))) for s in range(8)])
    pats["".join(map(str, p))] = mtc.parts(combo([level_on(8, s) for s in range(8)], sg))
j1full = {}
for m in (0.3, 1e-3):
    worst = 0.0
    for _ in range(50):
        k = RNG.random(3) @ net2c.G
        e0 = np.sort(np.abs(lev(Mc, k))); e1 = np.sort(np.abs(np.linalg.eigvalsh(Mc(k) + m * Dc(k))))
        worst = max(worst, float(np.abs(e1 - np.sqrt(e0 ** 2 + m * m)).max()))
    j1full[str(m)] = worst
rc["J1"] = dict(patterns=pats, full_matrix_worst_miss=j1full)
log("sc J1", {k: (round(v["rest"], 12), round(v["level"], 12), round(v["remainder"], 12)) for k, v in pats.items()}, j1full)
rc["J2"], cb2 = copies(mtc, basc["levels and contacts"])
rc["J3"], cb3 = copies(mtc, basc["levels, contacts and second neighbours"])
rc["J3_second_neighbours_alone"], _ = copies(mtc, basc["second neighbours"]) if basc["second neighbours"] else (dict(clean=0), None)
log("sc J2", rc["J2"]); log("sc J3", rc["J3"])
# R1: least gap over the zone with the two-colour level at 0.05; J8 for it
Mfull = lambda k: Mc(k) + 0.05 * Dc(k)
rc["R1_least_gap_over_the_zone_two_colour_level_0.05"] = zone_least_gap(Mfull, net2c.G, 3)
def j8(M, mt, V, lo, label):
    p = mt.parts(V); s = 1e-3 / p["rates"][0]; Vs = V.scaled(s); rates = [x * s for x in p["rates"]]
    w = np.linalg.eigvalsh(M(mt.k0) + Vs(mt.k0)); sel = np.sort(w[np.argsort(np.abs(w - mt.level))[:mt.n]] - mt.level)
    want = np.sort(np.concatenate([[x, -x] for x in rates] * (mt.n // (2 * len(rates)))))
    d = dict(link=label, rates_read_from_the_meeting=rates, miss_at_the_meeting_over_the_rate=float(np.abs(sel - want).max() / 1e-3), away=[])
    q = 1e-3 / mt.v
    for nvec in (np.array([1.0, 0, 0]), np.array([0, 1.0, 1.0]) / np.sqrt(2), np.array([1.0, 2.0, -2.0]) / 3):
        k = mt.k0 + q * nvec; w = np.linalg.eigvalsh(M(k) + Vs(k)); sel = np.sort(w[np.argsort(np.abs(w - mt.level))[:mt.n]] - mt.level)
        want = np.sort(np.concatenate([[np.sqrt(1e-6 + x * x), -np.sqrt(1e-6 + x * x)] for x in rates] * (mt.n // (2 * len(rates)))))
        d["away"].append(float((np.abs(sel - want) / np.abs(want)).max()))
    d["holds"] = bool(d["miss_at_the_meeting_over_the_rate"] < 0.02 and max(d["away"]) < 0.02)
    return d
rc["J8"] = j8(Mc, mtc, Dc, 3, "the level alternating between the two colours"); log("sc J8", rc["J8"])
# X1 (added after the lines were worked; a description, not a test): which plain patterns of contact are clean links on simple cubic.
# A contact's hop is made stronger or weaker: the change is the hop's own sign times a pattern (-1)^(p.r) over the contacts along one axis.
x1 = {}; esign = np.zeros(len(net2c.edges))
for h_, (s_, b_) in enumerate(zip(net2c.hS, net2c.hB)):
    T_ = None
for s_ in range(net2c.n):
    for jn, (b_, T_, v_) in enumerate(net2c.nb[s_]):
        key = (s_, b_, T_); e_ = net2c.eidx[key] if key in net2c.eidx else net2c.eidx[(b_, s_, tuple(-t for t in T_))]
        esign[e_] = signc[sum(len(net2c.nb[q_]) for q_ in range(s_)) + jn]
Wl = [mtc.act(Dc)]; names = ["the level alternating between the two colours"]
for ax in range(3):
    for pvec in itertools.product((0, 1), repeat=3):
        cs = []
        for e_, (s_, b_, T_) in enumerate(net2c.edges):
            v = net2c.B[b_] + np.array(T_) @ net2c.A - net2c.B[s_]; a_ = int(np.argmax(np.abs(v)))
            lo = net2c.B[s_] if v[a_] > 0 else net2c.B[b_] + np.array(T_) @ net2c.A
            cs.append(esign[e_] * (-1.0) ** int(round(np.dot(pvec, lo))) if a_ == ax else 0.0)
        V = combo(famc["contacts"], cs); p_ = mtc.parts(V)
        x1["contacts along axis %d, pattern %s" % (ax, "".join(map(str, pvec)))] = dict(action=p_["action"], rest=p_["rest"], level=p_["level"], remainder=p_["remainder"])
        if p_["rest"] > 1e-6 and p_["level"] < 1e-9 and p_["remainder"] < 1e-9: Wl.append(mtc.act(V)); names.append("contacts along axis %d, pattern %s" % (ax, "".join(map(str, pvec))))
x1["clean among them"] = names
x1["largest anticommutator among the clean patterns, over the product of their norms"] = float(max(fro(Wl[i] @ Wl[j] + Wl[j] @ Wl[i]) / (fro(Wl[i]) * fro(Wl[j])) for i in range(len(Wl)) for j in range(i + 1, len(Wl))))
cb = np.array([mtc.coef(w_) / fro(mtc.coef(w_)) for w_ in Wl]).T
cl_ = np.array([mtc.coef(b_) for b_ in basc["levels and contacts"]]).T
x1["largest part of a clean link outside the span of these patterns"] = float(fro(cl_ - cb @ np.linalg.lstsq(cb, cl_, rcond=None)[0]))
rc["X1_added_after"] = x1; log("sc X1", {k: ((round(v["rest"], 6), round(v["level"], 6), round(v["remainder"], 6)) if isinstance(v, dict) else v) for k, v in x1.items()})
res["simple cubic"] = rc

# ---- diamond
a_d = 4 / s3
rd, net2d, Md, mtd, famd, basd, bestc_d, Dd, cold, signd = cubic_or_diamond("diamond", (1, 1, 1, 1), [np.pi / (2 * a_d)] * 3, list(range(8)), 2 / s3, np.sqrt(8.0 / 3.0), True)
rd["J4a_two_colour_action"] = rd["two_colour_level"]["action"]
def clean_report(mt, Vs, best):
    if best is None: return dict(found=False)
    V = combo(Vs, best); p = mt.parts(V)
    return dict(found=bool(p["rest"] > 1e-3 * p["size"] and p["level"] < 1e-9 * p["size"] and p["remainder"] < 1e-9 * p["size"]),
                rest_over_size=p["rest"] / p["size"], level_over_size=p["level"] / p["size"], remainder_over_size=p["remainder"] / p["size"], rates_over_size=[x / p["size"] for x in p["rates"]])
rd["J4b"] = {k: clean_report(mtd, famd[k], bestc_d[k]) for k in famd}
rd["J4c_without_second_neighbours"], _ = copies(mtd, basd["levels and contacts"]) if basd["levels and contacts"] else (dict(clean=0), None)
rd["J4c_with_second_neighbours"], cbd = copies(mtd, basd["levels, contacts and second neighbours"]) if basd["levels, contacts and second neighbours"] else (dict(clean=0), None)
log("diamond J4a", rd["J4a_two_colour_action"]); log("diamond J4b", rd["J4b"]); log("diamond J4c", rd["J4c_without_second_neighbours"], rd["J4c_with_second_neighbours"])
for k in ("levels and contacts", "levels, contacts and second neighbours"):
    if rd["J4b"][k]["found"]:
        V = combo(famd[k], bestc_d[k]); rd["J8"] = j8(Md, mtd, V, 3, "the clean mixture of largest action among " + k); log("diamond J8", rd["J8"])
        p = mtd.parts(V); Vs = V.scaled(0.05 / p["rates"][0])
        rd["R1_least_gap_over_the_zone_clean_link_larger_rate_0.05"] = dict(family=k, rates=[x * 0.05 / p["rates"][0] for x in p["rates"]],
                                                                         least_gap=zone_least_gap(lambda kk: Md(kk) + Vs(kk), net2d.G, 3))
        log("diamond R1 gap", rd["R1_least_gap_over_the_zone_clean_link_larger_rate_0.05"]); break
# the same clean-link report for simple cubic families (reported)
rc["clean_links"] = {k: clean_report(mtc, famc[k], bestc_c[k]) for k in famc}
# X2 (added after the lines were worked; a description, not a test): which patterns of level are the clean links on diamond
x2 = {}; offs_d = list(itertools.product((0, 1), repeat=3)); nd0 = 2
for pvec in itertools.product((0, 1), repeat=3):
    for sub in (1, -1):
        sg = np.array([(-1.0) ** int(np.dot(pvec, offs_d[i // nd0])) * (1.0 if i % nd0 == 0 else sub) for i in range(16)])
        p_ = mtd.parts(combo(famd["levels"], sg))
        x2["cells %s, the two colours %s" % ("".join(map(str, pvec)), "alike" if sub == 1 else "opposite")] = dict(action=p_["action"], rest=p_["rest"], level=p_["level"], remainder=p_["remainder"])
rd["X2_added_after"] = x2; log("diamond X2", {k: (round(v["rest"], 6), round(v["level"], 6), round(v["remainder"], 6)) for k, v in x2.items()})
res["diamond"] = rd

# ================================================================== our net with its net of cells
rp = {}
net = nets["srs pair"]; n = 8
assert net.coord() == [3] * 8
M0 = Hops(8, net.hS, net.hB, np.ones(len(net.hS)), net.hV)                         # position gauge
SW = np.array([4, 5, 6, 7, 0, 1, 2, 3]); PS = np.eye(8)[SW]
def theta(V): return Hops(V.n, SW[V.rows], SW[V.cols], np.conj(V.amps), -V.disp)      # exchange the nets through the point between them, run time backwards
def even(V): return combo([V, theta(V)], [0.5, 0.5])
def uneven(V): return combo([V, theta(V)], [0.5, -0.5])
kt = RNG.random(3) * 2
rp["plain_hop_is_even_handed_miss"] = float(fro(M0(kt) - theta(M0)(kt)))
rp["theta_matches_the_matrix_form_miss"] = float(fro(theta(M0)(kt) - PS @ np.conj(M0(kt)) @ PS))
Ppt = (np.pi / A_CUBE) * np.array([1.0, 1.0, 1.0])
mtp = Meeting(M0, Ppt, [4, 5, 6, 7], np.sqrt(2.0 / 3.0)); mtm = Meeting(M0, -Ppt, [4, 5, 6, 7], np.sqrt(2.0 / 3.0))
PA = np.diag([1.0] * 4 + [0.0] * 4)
rp["J0"] = dict(levels_at_P=[float(x) for x in mtp.wall], upper_four_miss_from_root3=float(np.abs(mtp.wall[4:] - s3).max()), clifford_miss=mtp.clifford,
                X_eigenvalues=[float(x) for x in mtp.xe], rest_rate_space=mtp.dR, level_space=mtp.dS,
                X_on_our_net=float(np.trace(mtp.X @ mtp.P.conj().T @ PA @ mtp.P).real / 2), share_of_each_X_space_on_our_net="see X_on_our_net: +1 or -1 means our net holds that hand wholly")
log("pair J0", rp["J0"])
def inter(dist):
    o = []
    for s in range(4):
        for b in range(4, 8):
            for T in itertools.product(range(-3, 4), repeat=3):
                v = net.B[b] + np.array(T) @ net.A - net.B[s]
                if abs(np.linalg.norm(v) - dist) < 1e-4: o.append((s, b, v))
    return o
near = inter(np.sqrt(6.0) / 2); far = inter(1.5811388300841898)
rp["joins"] = dict(nearest=len(near), nearest_join_like_kinds_only=bool(all(b == s + 4 for s, b, v in near)), second=len(far), second_join_unlike_kinds_only=bool(all(b != s + 4 for s, b, v in far)))
rp["joins"]["note"] = "the test note counted 24 joins of the second separation; the count here is of every join at 1.5811 d in one cell, and the lines are worked on all of them"
log("pair joins", rp["joins"]); assert len(near) == 8
NF = len(far)
lvp = [level_on(8, s) for s in range(8)]; ctp = [join(8, s, b, net.B[b] + np.array(T) @ net.A - net.B[s]) for (s, b, T) in net.edges]
nr = [join(8, s, b, v) for s, b, v in near]; ni = [join(8, s, b, v, 1j) for s, b, v in near]; fr_ = [join(8, s, b, v) for s, b, v in far]
assert len(ctp) == 12
rp["families"] = {}
for nm_, Vs in (("levels", lvp), ("contacts", ctp), ("nearest joins, real", nr), ("nearest joins, real and with a phase", nr + ni), ("second joins", fr_),
                ("all together", lvp + ctp + nr + ni + fr_)):
    d, basis, best = mtp.family(Vs); rp["families"][nm_] = d; log("pair family", nm_, d)
def draw_report(V):
    """the larger of the rest-rate part and the part along X, over the link's size. The size is the link's strength (the root of the summed squares
    of its hops and levels). The measure first coded, the norm of the link's matrix at P, is kept in SIZE_AT_P: it is nought for the 48 equal joins,
    whose matrix vanishes at P, so it cannot be used for that link. The choice of measure was made after that was seen."""
    p = mtp.parts(V); SIZE_AT_P.append(max(p["rest"], p["alongX"]) / p["size"]); ABSOLUTE.append(max(p["rest"], p["alongX"]))
    return max(p["rest"], p["alongX"]) / V.strength(), p
SIZE_AT_P = []; ABSOLUTE = []
j5 = {}
w = [draw_report(combo(nr, RNG.normal(size=8)))[0] for _ in range(40)]; j5["a_nearest_real"] = float(max(w))
w = [draw_report(combo(nr + ni, RNG.normal(size=16)))[0] for _ in range(40)]; j5["b_nearest_with_phases"] = float(max(w))
Vone = combo(fr_, np.ones(NF)); j5["c_second_one_strength"] = float(draw_report(Vone)[0]); j5["c_second_one_strength_by_the_measure_first_coded"] = float(SIZE_AT_P[-1])
j5["c_second_one_strength_norm_of_its_matrix_at_P"] = float(fro(Vone(Ppt))); j5["c_second_one_strength_its_strength"] = Vone.strength()
j5["c_second_one_strength_rest_rate_part_and_part_along_X_absolute"] = float(ABSOLUTE[-1]); j5["c_second_one_strength_is_even_handed_miss"] = float(fro(Vone(kt) - theta(Vone)(kt)))
w = [draw_report(even(combo(fr_, RNG.normal(size=NF))))[0] for _ in range(40)]; j5["c_second_random_made_even"] = float(max(w))
w = [draw_report(even(combo(lvp + ctp, RNG.normal(size=20))))[0] for _ in range(40)]; j5["d_levels_and_contacts_made_even"] = float(max(w))
# how much of a random draw's action survives being made even (so that the test is not empty)
j5["action_over_size_of_the_draws_made_even"] = dict(
    nearest=float(np.mean([mtp.parts(combo(nr + ni, RNG.normal(size=16)))["action"] / mtp.parts(combo(nr + ni, RNG.normal(size=16)))["size"] for _ in range(10)])),
    second=float(np.mean([(lambda p: p["action"] / p["size"])(mtp.parts(even(combo(fr_, RNG.normal(size=NF))))) for _ in range(10)])),
    levels_and_contacts=float(np.mean([(lambda p: p["action"] / p["size"])(mtp.parts(even(combo(lvp + ctp, RNG.normal(size=20))))) for _ in range(10)])))
j5["nearest_joins_are_even_handed_whatever_the_phase_miss"] = float(max(fro(V(kt) - theta(V)(kt)) for V in nr + ni))
j5["holds"] = bool(max(j5[k] for k in ("a_nearest_real", "b_nearest_with_phases", "c_second_one_strength", "c_second_random_made_even", "d_levels_and_contacts_made_even")) < 1e-10)
j5["largest_over_all_draws_by_the_measure_first_coded_leaving_out_the_equal_joins"] = float(max(x for i, x in enumerate(SIZE_AT_P) if i != 80))
j5["number_of_links_worked"] = len(SIZE_AT_P)
rp["J5"] = j5; log("pair J5", j5)
# J6
j6 = dict(draws=[]); mx = 0.0; worst = 0.0; eqP = 0.0
for _ in range(40):
    V = combo(fr_, RNG.normal(size=NF)); V = V.scaled(1.0 / fro(V(Ppt)))
    W = mtp.act(V); cm = mtp.PiR @ mtp.coef(W); Wu = mtp.act(uneven(V)); cu = mtp.PiR @ mtp.coef(Wu)
    m = mtp.rates(mtp.mat(cm))[0]; mx = max(mx, m); worst = max(worst, float(fro(cm - cu)))
    mm = mtm.parts(V)["rates"][0]; eqP = max(eqP, abs(m - mm)); j6["draws"].append([m, mm])
j6.update(largest_rest_rate_over_40_draws_of_unit_size=float(mx), worst_miss_between_the_draw_and_its_uneven_part=worst, largest_difference_of_rest_rate_between_P_and_minus_P=float(eqP),
          holds=bool(mx > 1e-3 and worst < 1e-10), fails=bool(mx < 1e-8))
d6, basis6, best6 = mtp.family(fr_); j6["clean_links_among_the_second_joins"] = d6["clean"]
if best6 is not None:
    Vc = combo(fr_, best6); pc = mtp.parts(Vc)
    j6["clean_link"] = dict(rest_over_size=pc["rest"] / pc["size"], level_over_size=pc["level"] / pc["size"], remainder_over_size=pc["remainder"] / pc["size"],
                            rate_over_size=pc["rates"][0] / pc["size"], even_part_action=float(fro(mtp.act(even(Vc)))), uneven_share_of_the_link=float(fro(uneven(Vc)(Ppt)) / fro(Vc(Ppt))),
                            found=bool(pc["rest"] > 1e-3 * pc["size"] and pc["level"] < 1e-9 * pc["size"] and pc["remainder"] < 1e-9 * pc["size"]),
                            strengths=[float(x) for x in best6 / np.abs(best6).max()])
else: Vc = None
rp["J6"] = j6; log("pair J6", {k: v for k, v in j6.items() if k != "draws"})
# J7
def ball_least_gap(Mf, cen, rad, lo, starts=30):
    def f(k):
        r = np.linalg.norm(k - cen); pen = 0.0 if r <= rad else 10.0 * (r - rad)
        return float(np.diff(np.linalg.eigvalsh(Mf(k))[lo:lo + 2])[0]) + pen
    best = (f(cen), cen)
    for i in range(starts):
        u = RNG.normal(size=3); u *= rad * RNG.random() ** (1 / 3) / np.linalg.norm(u)
        x, fv = nm(f, cen + u, scale=0.03, maxfev=1500)
        if fv < best[0]: best = (float(fv), x)
    return best[0], float(np.linalg.norm(best[1] - cen))
j7 = {}
Vn = combo(nr, 0.05 * np.ones(8)); Mf = lambda k: M0(k) + Vn(k)
wP = np.linalg.eigvalsh(Mf(Ppt))
j7["a_levels_at_P"] = [float(x) for x in wP[4:]]; j7["a_parting_of_the_four"] = float(wP[7] - wP[4]); j7["a_action_parts"] = mtp.parts(Vn)
g, dist = ball_least_gap(Mf, Ppt, 0.5, 5); j7["b_least_gap_of_the_middle_two"] = g; j7["b_where_from_P"] = dist; j7["b_holds"] = bool(g < 1e-8)
log("pair J7 a,b", j7["a_levels_at_P"], j7["a_parting_of_the_four"], g, dist)
cl = []
for i in range(10):
    V = combo([combo(nr + ni, RNG.normal(size=16)), even(combo(fr_, RNG.normal(size=NF))), even(combo(lvp + ctp, RNG.normal(size=20)))], [1.0, 1.0, 1.0])
    V = V.scaled(0.05 / np.abs(mtp.act(V)).max()); Mfi = lambda k, V=V: M0(k) + V(k)
    g, dist = ball_least_gap(Mfi, Ppt, 0.5, 5); wi = np.linalg.eigvalsh(Mfi(Ppt))
    cl.append(dict(least_gap=g, where_from_P=dist, parting_of_the_four_at_P=float(wi[7] - wi[4]), even_handed_miss=float(fro(V(kt) - theta(V)(kt))))); log("pair J7c", i, cl[-1])
j7["c"] = cl; j7["c_holds"] = bool(max(x["least_gap"] for x in cl) < 1e-8)
if Vc is not None and j6["clean_link"]["found"]:
    Vs = Vc.scaled(0.05 / mtp.parts(Vc)["rates"][0]); Mfd = lambda k: M0(k) + Vs(k)
    g, dist = ball_least_gap(Mfd, Ppt, 0.5, 5); wi = np.linalg.eigvalsh(Mfd(Ppt))
    j7["d"] = dict(least_gap=g, where_from_P=dist, levels_at_P=[float(x) for x in wi[4:]], holds=bool(abs(g - 0.10) < 0.002), size_of_the_link=float(fro(Vs(Ppt))))
    log("pair J7d", j7["d"])
    rp["J8"] = j8(M0, mtp, Vc, 5, "the clean uneven mixture of second joins"); log("pair J8", rp["J8"])
    rp["R1_least_gap_over_the_zone_clean_uneven_link_0.05"] = zone_least_gap(Mfd, net.G, 5)
    # where the two middle levels still meet (added after the lines were worked: a description of the reported figure)
    Kg = GRID @ net.G; gg = np.array([np.diff(lev(Mfd, k_))[5] for k_ in Kg]); wh = []
    for i_ in np.argsort(gg)[:12]:
        x_, f_ = nm(lambda k_: float(np.diff(lev(Mfd, k_))[5]), Kg[i_])
        if f_ < 1e-8: wh.append([float(v_) for v_ in np.round(((x_ @ np.linalg.inv(net.G)) % 1.0), 4)] + [float(v_) for v_ in np.round(lev(Mfd, x_)[4:], 6)])
    rp["R1_where_the_middle_levels_still_meet_fractions_of_the_reciprocal_vectors_then_upper_four_levels"] = wh
    Hpt = (2 * np.pi / A_CUBE) * np.array([1.0, 0.0, 0.0])
    rp["R1_levels_at_H_plain"] = [float(v_) for v_ in lev(M0, Hpt)]; rp["R1_levels_at_H_with_the_clean_uneven_link"] = [float(v_) for v_ in lev(Mfd, Hpt)]
    rp["R1_H_in_fractions"] = [float(v_) for v_ in np.round((Hpt @ np.linalg.inv(net.G)) % 1.0, 4)]
    log("pair R1 where", wh[:6], rp["R1_levels_at_H_plain"], rp["R1_levels_at_H_with_the_clean_uneven_link"], rp["R1_H_in_fractions"])
    rp["R1_overlap_with_the_clean_uneven_link_0.05"] = None
rp["J7"] = j7
# R1: is the level at P the top of a filled sea when the nets are joined
def overlap(Mf, G, nu):
    K = GRID @ G; W = np.array([lev(Mf, k) for k in K])
    top = max(-nm(lambda k: -lev(Mf, k)[nu - 1], K[i])[1] for i in np.argsort(-W[:, nu - 1])[:6])
    bot = min(nm(lambda k: lev(Mf, k)[nu], K[i])[1] for i in np.argsort(W[:, nu])[:6])
    return float(top - bot)
ov = {}
for sgn in (1.0, -1.0):
    for st in (0.0, 0.25, 0.5, 1.0):
        Vn2 = combo(nr, sgn * st * np.ones(8)); ov[f"{sgn * st:+.2f}"] = overlap(lambda k: M0(k) + Vn2(k), net.G, 6)
rp["R1_overlap_of_filled_over_empty_at_filling_6_with_nearest_joins"] = ov; log("pair R1 overlap", ov)
if Vc is not None and j6["clean_link"]["found"]:
    rp["R1_overlap_with_the_clean_uneven_link_0.05"] = overlap(Mfd, net.G, 6)
res["our two nets"] = rp

# ================================================================== J9: ladders
j9 = {}
def ladder(Lh, C):
    """nodes 1..N with shunt capacitors C[n-1]; inductors Lh[n] between node n and n+1 (n = 0..N), ends grounded"""
    N = len(C); K = np.zeros((N, N))
    for i in range(N):
        K[i, i] = 1 / Lh[i] + 1 / Lh[i + 1]
        if i + 1 < N: K[i, i + 1] = K[i + 1, i] = -1 / Lh[i + 1]
    return geigh(K, np.diag(C), eigvals_only=True)
N = 200; dl = 0.05
w2 = ladder(np.exp(dl * (np.arange(N + 1) + 0.5)), np.exp(-dl * np.arange(1, N + 1)))
want = np.sort(4 * np.sin(np.arange(1, N + 1) * np.pi / 402) ** 2 + 4 * np.sinh(dl / 4) ** 2)
j9["a_worst_miss"] = float(np.abs(np.sort(w2) - want).max()); j9["a_lowest_squared_frequency"] = float(w2.min()); j9["a_cut_off"] = float(2 * np.sinh(dl / 4))
j9["a_impedance_ratio_end_to_end"] = float(np.exp(dl * N))
w0 = ladder(np.ones(N + 1), np.ones(N)); j9["b_lowest"] = float(w0.min()); j9["b_want"] = float(4 * np.sin(np.pi / 402) ** 2); j9["b_miss"] = abs(j9["b_lowest"] - j9["b_want"])
def step(N):
    h = N // 2
    C = np.where(np.arange(1, N + 1) <= h, 1.0, 0.5); Lh = np.where(np.arange(N + 1) < h, 1.0, 2.0)
    return float(ladder(Lh, C).min())
s200, s400 = step(200), step(400); j9["c_lowest_200"] = s200; j9["c_lowest_400"] = s400; j9["c_ratio"] = s200 / s400
Nr = 400; eta = 0.01; K = 2 * np.eye(Nr) - np.roll(np.eye(Nr), 1, 0) - np.roll(np.eye(Nr), -1, 0)
C = np.where(np.arange(Nr) % 2 == 0, 1 + eta, 1 - eta); w2 = np.sort(geigh(K, np.diag(C), eigvals_only=True))
th = 2 * np.pi * np.arange(200) / 200; rt = np.sqrt(1 - (1 - eta ** 2) * np.sin(th / 2) ** 2)
want = np.sort(np.concatenate([(2 + 2 * rt) / (1 - eta ** 2), (2 - 2 * rt) / (1 - eta ** 2)]))
j9["d_worst_miss"] = float(np.abs(w2 - want).max()); lo = w2[w2 < 2.0].max(); hi = w2[w2 > 2.0].min()
j9["d_band_edges_found"] = [float(lo), float(hi)]; j9["d_band_edges_wanted"] = [2 / (1 + eta), 2 / (1 - eta)]
j9["holds"] = bool(j9["a_worst_miss"] < 1e-9 and j9["b_miss"] < 1e-9 and 3.5 < j9["c_ratio"] < 4.5 and j9["d_worst_miss"] < 1e-9)
res["J9"] = j9; log("J9", j9)

# ================================================================== J10: walls and the angle of the strike
j10 = {}
yh = np.array([0.0, 1.0, 0.0])
def triad(kh): return np.cross(yh, kh), yh
def hel(kh, sgn): e1, e2 = triad(kh); return (e1 + sgn * 1j * e2) / np.sqrt(2)
ANG = [0.0, 30.0, 60.0, 85.0, 89.9]
a_ = {}
for ang in ANG:
    t = np.radians(ang); ki = np.array([np.sin(t), 0, np.cos(t)]); kr = np.array([np.sin(t), 0, -np.cos(t)])
    Ei = hel(ki, +1); e1, e2 = triad(kr)
    A = np.array([[e1[0], e2[0]], [e1[1], e2[1]]], complex); ab = np.linalg.solve(A, -Ei[:2]); Er = ab[0] * e1 + ab[1] * e2
    a_[str(ang)] = float(abs(np.vdot(hel(kr, +1), Er)) ** 2 / np.vdot(Er, Er).real)
j10["a_share_of_the_arriving_hand"] = a_
def glass(ang, n2=1.5):
    t = np.radians(ang); st = np.sin(t) / n2; ct = np.sqrt(1 - st * st)
    ki = np.array([np.sin(t), 0, np.cos(t)]); kr = np.array([np.sin(t), 0, -np.cos(t)]); ktv = np.array([st, 0, ct])
    Ei = hel(ki, +1); Hi = np.cross(ki, Ei)
    r1, r2 = triad(kr); t1, t2 = triad(ktv)
    cols = [(r1, np.cross(kr, r1)), (r2, np.cross(kr, r2)), (-t1, -n2 * np.cross(ktv, t1)), (-t2, -n2 * np.cross(ktv, t2))]
    A = np.array([[c[0][0] for c in cols], [c[0][1] for c in cols], [c[1][0] for c in cols], [c[1][1] for c in cols]], complex)
    x = np.linalg.solve(A, -np.array([Ei[0], Ei[1], Hi[0], Hi[1]])); Er = x[0] * r1 + x[1] * r2
    Rr = np.vdot(Er, Er).real; Tt = n2 * ct / np.cos(t) * (abs(x[2]) ** 2 + abs(x[3]) ** 2) if np.cos(t) > 0 else 0.0
    return float(abs(np.vdot(hel(kr, +1), Er)) ** 2 / Rr), float(Rr), float(Rr + Tt)
b_ = {}
for ang in (0.0, 30.0, 50.0, float(np.degrees(np.arctan(1.5))), 60.0, 85.0, 89.9):
    sh, Rr, tot = glass(ang); b_[f"{ang:.4f}"] = dict(share_of_the_arriving_hand=sh, share_turned_back=Rr, energy_check=tot)
j10["b"] = b_
def weyl_step(ang, U0, E=1.0):
    t = np.radians(ang); qx = E * np.sin(t); qz = E * np.cos(t)
    def spinor(q, eps):
        Hm = q[0] * SX + q[1] * SY + q[2] * SZ - eps * I2; u, s, vh = np.linalg.svd(Hm); return vh[-1].conj(), float(s[-1])
    ci, _ = spinor(np.array([qx, 0, qz], complex), E); cr, _ = spinor(np.array([qx, 0, -qz], complex), E)
    eps = E - U0; kz2 = eps * eps - qx * qx
    if kz2 > 1e-14:
        qt = np.sqrt(kz2); qtz = qt if eps > 0 else -qt                 # the far wave must carry flow away from the step
    else: qtz = 1j * np.sqrt(max(-kz2, 0.0))
    ctv, resid = spinor(np.array([qx, 0, qtz], complex), eps)
    x = np.linalg.solve(np.array([cr, -ctv]).T, -ci); r = x[0]; tt = x[1]
    flow = lambda c: float(np.vdot(c, SZ @ c).real)
    Rb = abs(r) ** 2 * abs(flow(cr)) / abs(flow(ci)); Tf = abs(tt) ** 2 * flow(ctv) / abs(flow(ci)) if kz2 > 1e-14 else 0.0
    return float(Rb), float(Tf), resid
c_ = {}
for ang in ANG:
    Rb, Tf, rs = weyl_step(ang, 2.0); c_[str(ang)] = dict(turned_back=Rb, sine_squared=float(np.sin(np.radians(ang)) ** 2), passed=Tf, miss=abs(Rb - np.sin(np.radians(ang)) ** 2))
j10["c_step_of_height_2E"] = c_
c2 = {}
for ang in (30.0, 60.0, 85.0):
    Rb, Tf, rs = weyl_step(ang, 1.0); c2[str(ang)] = dict(turned_back=Rb, miss_from_one=abs(Rb - 1))
j10["c_step_of_height_E"] = c2
bk = list(b_.keys())
j10["a_holds"] = bool(max(a_.values()) < 1e-12)
j10["b_holds"] = bool(all(b_[k]["share_of_the_arriving_hand"] < 0.5 for k in bk[:3]) and abs(b_[bk[3]]["share_of_the_arriving_hand"] - 0.5) < 1e-9
                      and all(b_[k]["share_of_the_arriving_hand"] > 0.5 for k in bk[4:]) and b_[bk[6]]["share_of_the_arriving_hand"] > 0.99)
j10["c_holds"] = bool(max(v["miss"] for v in c_.values()) < 1e-12 and max(v["miss_from_one"] for v in c2.values()) < 1e-12)
res["J10"] = j10; log("J10", j10)

# ================================================================== J11: a one-handed wave circling a steady flux
j11 = {}
NC = 400; low = np.diag(np.sqrt(np.arange(1, NC)), 1)                          # lowers the circling number
def landau(p, hand, flux):
    A = low if flux > 0 else low.T
    H = hand * np.block([[p * np.eye(NC), np.sqrt(2) * A], [np.sqrt(2) * A.T, -p * np.eye(NC)]])
    return np.linalg.eigh(H)
worst = 0.0; lone = {}
for p in (0.0, 0.5, 2.0):
    for hand in (1, -1):
        for flux in (1, -1):
            w, U = landau(p, hand, flux)
            for nn in range(1, 21):
                for sg in (1, -1):
                    worst = max(worst, float(np.abs(w - sg * np.sqrt(p * p + 2 * nn)).min()))
            # levels without a partner: those lying wholly in one circling state of one part
            wt0 = np.abs(U[NC + 0, :]) ** 2 if flux > 0 else np.abs(U[0, :]) ** 2                 # lowest circling state, the part that the lowering kills
            wtN = np.abs(U[NC - 1, :]) ** 2 if flux > 0 else np.abs(U[2 * NC - 1, :]) ** 2        # highest circling state: made by the cut-off
            if p != 0.0:
                i0 = int(np.argmax(wt0)); iN = int(np.argmax(wtN))
                lone[f"p={p} hand={hand:+d} flux={flux:+d}"] = dict(true_level=float(w[i0]), weight_in_the_lowest_circling_state=float(wt0[i0]),
                                                                  false_level=float(w[iN]), weight_in_the_highest_circling_state=float(wtN[iN]))
            else:
                z = np.abs(w) < 1e-9
                lone[f"p={p} hand={hand:+d} flux={flux:+d}"] = dict(levels_at_zero=int(z.sum()), weight_of_them_in_the_lowest_and_highest_states=float(wt0[z].sum() + wtN[z].sum()))
j11["worst_miss_of_the_paired_levels"] = worst; j11["levels_without_a_partner"] = lone
ok = True
for p in (0.5, 2.0):
    for hand in (1, -1):
        for flux in (1, -1):
            d = lone[f"p={p} hand={hand:+d} flux={flux:+d}"]
            ok &= abs(d["true_level"] - (-hand * flux * p)) < 1e-9 and d["weight_in_the_lowest_circling_state"] > 1 - 1e-9 and d["weight_in_the_highest_circling_state"] > 1 - 1e-9
for hand in (1, -1):
    for flux in (1, -1):
        d = lone[f"p=0.0 hand={hand:+d} flux={flux:+d}"]; ok &= d["levels_at_zero"] == 2 and abs(d["weight_of_them_in_the_lowest_and_highest_states"] - 2) < 1e-9
j11["sign_rule"] = "the level without a partner is minus (hand) times (sense of the flux) times p in this script's convention"
j11["holds"] = bool(worst < 1e-9 and ok)
res["J11"] = j11; log("J11", dict(worst=worst, holds=j11["holds"]), {k: v for k, v in list(lone.items())[4:8]})

# ================================================================== R1 arithmetic
h = 6.62607015e-34; hb = h / (2 * np.pi); e = 1.602176634e-19; c = 299792458.0; me = 9.1093837015e-31; alpha = 7.2973525693e-3; mu0 = 4 * np.pi * alpha * hb / (e * e * c)
lam = hb / (me * c); Bf = me ** 2 * c ** 2 / (2 * e * hb); area = h / (e * Bf); U = Bf ** 2 / (2 * mu0) * area * lam
res["R1_arithmetic"] = dict(lambda_bar=lam, rise_of_impedance_for_each_grain_at_the_grain_bound=2 * 5e-28 / lam, flux_density_tesla=Bf, area_of_one_unit_over_lambda_bar_squared=area / lam ** 2,
                            field_energy_for_each_lambda_bar_over_electron=U / (me * c * c), one_over_8_alpha=1 / (8 * alpha),
                            constants="h, e, c exact by definition; electron mass and alpha from memory (2018 adjustment), not retrieved today")
log("R1 arithmetic", res["R1_arithmetic"])
res["seconds"] = time.time() - T0
json.dump(res, open(OUT, "w"), indent=1)
log("written", OUT)
