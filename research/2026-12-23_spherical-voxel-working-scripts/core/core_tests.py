"""A voxel with a core: the tests of the test note, worked.

Usage: core_tests.py <path to the first derivation's d1.py> <out json>

Paper work only: arithmetic, one static response of a net by a sum over wave vectors,
and wave vectors and frequencies of fixed matrices. Nothing is stepped in time.
Units for the waves: d = 1, sphere mass 1, k_n = 1.
"""
import sys, json, importlib.util
import numpy as np
from math import sqrt, pi, exp
spec = importlib.util.spec_from_file_location("d1", sys.argv[1]); d1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d1)
OUT = sys.argv[2]; res = {}

# ------------------------------------------------------------------ A1
def light(n): return (1 + n) / (2 * n)
rows = [("pressure on a patch that scales with the sphere", 3), ("an energy per area of surface", 2),
        ("pressure on a patch of fixed size, or an energy per length", 1), ("a wave of kept action in a cavity", -1)]
a1 = [dict(reading=r, n=n, light=light(n), passes=bool(abs(light(n) - 1) < 1e-3)) for r, n in rows]
a1.append(dict(reading="a fixed energy", n=0, light=None, passes=False))
res["A1"] = dict(rows=a1, passing=[x["n"] for x in a1 if x["passes"]],
                 holds=bool([x["n"] for x in a1 if x["passes"]] == [1] and abs(light(3) - 0.6667) < 5e-5 and light(2) == 0.75 and light(-1) == 0))
print("A1 holds", res["A1"]["holds"], [(x["n"], x["light"]) for x in a1], flush=True)

# ------------------------------------------------------------------ A2
z, F = 3, 1.0
def d2(f, x, h=1e-4): return (f(x + h) - 2 * f(x) + f(x - h)) / h**2
def d1f(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2 * h)
Acav = 1.7; cav = lambda d: Acav / d; dc = sqrt(2 * Acav / (z * F))
p = 0.9; prs = lambda d: -p * pi * d**3 / 6; dp = sqrt(z * F / (pi * p))
E0 = 5.0; lin = lambda d: E0 - z * F * d / 2
a2 = dict(cavity=dict(rest=dc, slope_err=abs(d1f(cav, dc) + z * F / 2), stiff=dc**2 * d2(cav, dc), expect=z * F * dc),
          pressure=dict(rest=dp, slope_err=abs(d1f(prs, dp) + z * F / 2), stiff=dp**2 * d2(prs, dp), expect=-z * F * dp),
          linear=dict(slope_err=max(abs(d1f(lin, x) + z * F / 2) for x in (0.3, 1.0, 2.7)), stiff=max(abs(x**2 * d2(lin, x)) for x in (0.3, 1.0, 2.7))))
res["A2"] = dict(**a2, holds=bool(a2["cavity"]["slope_err"] < 1e-8 and abs(a2["cavity"]["stiff"] / a2["cavity"]["expect"] - 1) < 1e-5
                                   and a2["pressure"]["slope_err"] < 1e-8 and abs(a2["pressure"]["stiff"] / a2["pressure"]["expect"] - 1) < 1e-5
                                   and a2["linear"]["slope_err"] < 1e-8 and a2["linear"]["stiff"] < 1e-5))
print("A2 holds", res["A2"]["holds"], a2, flush=True)

# ------------------------------------------------------------------ A3
A, Bs = d1.net('srs'); A = np.array(A, float); Bs = np.array(Bs, float); bl = d1.bonds(A, Bs)
blen = np.array([np.linalg.norm(b) for s, s2, b in bl]); assert np.allclose(blen, blen[0]); sc = 1 / blen[0]
A = A * sc; Bs = Bs * sc; Ainv = np.linalg.inv(A)
edges = []
for s, s2, b in bl:
    T = (np.array(b) * sc - (Bs[s2] - Bs[s])) @ Ainv; Ti = np.round(T).astype(int); assert np.abs(T - Ti).max() < 1e-9
    edges.append((s, s2, Ti))
ns = len(Bs); assert ns == 4 and len(edges) == 12            # each contact listed twice
vol = abs(np.linalg.det(A)) / ns; assert abs(vol - 2 * sqrt(2)) < 1e-9
def response(N, k0):
    m = np.fft.fftfreq(N, 1.0 / N); M1, M2, M3 = np.meshgrid(m, m, m, indexing="ij")
    L = np.zeros((N, N, N, ns, ns), complex)
    for s, s2, Ti in edges:                                   # (B/2)(difference)^2 per contact, B = 1; listed twice, so weight 1/2
        ph = np.exp(2j * pi * (M1 * Ti[0] + M2 * Ti[1] + M3 * Ti[2]) / N)
        L[..., s, s] += 0.5; L[..., s2, s2] += 0.5; L[..., s, s2] -= 0.5 * ph; L[..., s2, s] -= 0.5 * np.conj(ph)
    L += k0 * np.eye(ns)
    rhs = np.zeros((N, N, N, ns, 1), complex); rhs[..., 0, 0] = 1.0
    G = np.linalg.solve(L, rhs)[..., 0]                       # response at site b of cell n to a unit source at site 0 of cell 0
    g = np.stack([np.fft.ifftn(G[..., b]).real for b in range(ns)], axis=-1)   # sum over k of exp(+i k.n) / N^3
    return g
def shell_means(g, N, radii, half=0.5):
    idx = np.fft.fftfreq(N, 1.0 / N).astype(int); I1, I2, I3 = np.meshgrid(idx, idx, idx, indexing="ij")
    cells = np.stack([I1, I2, I3], -1).reshape(-1, 3) @ A
    out = {}
    best = None
    for b in range(ns):
        pos = cells + (Bs[b] - Bs[0]); dmin = np.full(len(pos), np.inf)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in (-1, 0, 1):
                    dmin = np.minimum(dmin, np.linalg.norm(pos + N * (np.array([i, j, k]) @ A), axis=1))
        best = (dmin, g[..., b].reshape(-1)) if best is None else (np.concatenate([best[0], dmin]), np.concatenate([best[1], g[..., b].reshape(-1)]))
    dist, val = best
    for R in radii:
        sel = abs(dist - R) <= half; out[R] = dict(n=int(sel.sum()), mean=float(val[sel].mean()), mean_R=float(dist[sel].mean()))
    return out
# convention check: with this lattice sum the far response of the unscreened net is 1/(4 pi A R), A = B/(4 sqrt2 d)
Ac = 1 / (4 * sqrt(2)); N = 96; a3 = []
for k0 in (0.01, 0.001):
    Lr = sqrt(1 / (2 * k0)); g = response(N, k0); sm = shell_means(g, N, (2 * Lr, 3 * Lr))
    for R, v in sm.items():
        pred = exp(-R / Lr) / (4 * pi * Ac * R); a3.append(dict(k0=k0, L=Lr, R=R, n=v["n"], mean=v["mean"], pred=pred, ratio=v["mean"] / pred))
    print("A3 k0", k0, [(round(x["R"], 2), x["n"], round(x["ratio"], 4)) for x in a3 if x["k0"] == k0], flush=True)
res["A3"] = dict(N=N, rows=a3, worst=max(abs(x["ratio"] - 1) for x in a3), holds=bool(max(abs(x["ratio"] - 1) for x in a3) < 0.10))
print("A3 holds", res["A3"]["holds"], res["A3"]["worst"], flush=True)
k0c = 3 / (4 * sqrt(2)); Lc = sqrt(1 / (2 * k0c)); g = response(64, k0c); sm = shell_means(g, 64, (6.0, 12.0))
res["R1d"] = dict(k0=k0c, L=Lc, rows=[dict(R=R, n=v["n"], mean=v["mean"], unscreened=1 / (4 * pi * Ac * R), ratio=v["mean"] * 4 * pi * Ac * R, formula=exp(-R / Lc)) for R, v in sm.items()])
print("R1d", res["R1d"], flush=True)

# ------------------------------------------------------------------ A4
bound, H = 2.42e-14, 6.89e-11
res["A4"] = dict(p_matter=bound / (3 * H), p_radiation=bound / (4 * H), holds=bool(bound / (3 * H) < 1.2e-4 and bound / (3 * H) > 1.1e-4 and bound / (4 * H) < 8.8e-5 and bound / (4 * H) > 8.7e-5))
print("A4 holds", res["A4"]["holds"], res["A4"], flush=True)

# ------------------------------------------------------------------ the hand
def build(name):
    if name == 'srs_mirror':
        A_, B_ = d1.net('srs'); B_ = -B_
    else:
        A_, B_ = d1.net(name)
    Nn = len(B_); R = d1.rows(d1.bonds(A_, B_), Nn); return dict(name=name, N=Nn, R=R, nb=len(R))
NETS = {n: build(n) for n in ('fcc', 'bcc', 'sc', 'diamond', 'srs', 'srs_mirror')}
def Dk(net, k, par, Kc):
    kn, kt, kw, kr, beta = par; N_ = net['N']; nb = net['nb']
    C0, _, _ = d1.Cmats(net['R'], N_, k, np.zeros(3))
    Kb = np.diag([kn, kt, kt, kw, kr, kr]).astype(float); Kb[0, 3] = Kb[3, 0] = Kc; Kb *= 0.5       # each contact listed twice
    Kfull = np.kron(np.eye(nb), Kb); mi = d1.Minv_sqrt(N_, beta, d1.ALL(N_))
    D = C0.conj().T @ Kfull @ C0; D = (mi[:, None] * D) * mi[None, :]; return (D + D.conj().T) / 2
def parts(net, y, beta):
    N_ = net['N']; x = (d1.Minv_sqrt(N_, beta, d1.ALL(N_)) * y).reshape(N_, 6); return x[:, :3], x[:, 3:]
# H1
h1 = {}
for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
    net = NETS[name]; tot = np.zeros((net['N'], 3)); cnt = np.zeros(net['N'], int)
    for rs, r2, s, s2, b in net['R']:
        tot[s] += b / np.linalg.norm(b); cnt[s] += 1
    h1[name] = dict(contacts=int(cnt[0]), worst=float(np.abs(tot).max()))
res["H1"] = dict(nets=h1, holds=bool(max(v["worst"] for v in h1.values()) < 1e-12))
print("H1 holds", res["H1"]["holds"], h1, flush=True)
# H2, H3
rng = np.random.default_rng(1822); KV = rng.normal(size=(20, 3)); KV /= np.linalg.norm(KV, axis=1)[:, None]; KV *= rng.uniform(0.2, 2.0, size=20)[:, None]
par_free = (1.0, 0.0, 0.3, 0.0, 0.1); Kc = 0.2; roots = (5 - sqrt(35), 5 + sqrt(35))
h2 = {}; h3 = {}
for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
    net = NETS[name]; worst_res = 0.0; worst_root = 0.0; nmodes = 0; cnt = [0, 0]; worst_f = 0.0
    for k in KV:
        w, V = np.linalg.eigh(Dk(net, k, par_free, Kc)); wm = np.linalg.eigvalsh(Dk(net, k, par_free, -Kc))
        worst_f = max(worst_f, float(np.abs(w - wm).max()))
        for i in range(len(w)):
            if w[i] <= 1e-8: continue
            u, th = parts(net, V[:, i], 0.1); a = (th.conj() * 0 + th).reshape(-1) @ u.conj().reshape(-1) / (u.reshape(-1) @ u.conj().reshape(-1))
            r = np.linalg.norm(th - a * u) / np.linalg.norm(u); j = int(np.argmin([abs(a - x) for x in roots]))
            worst_res = max(worst_res, float(r)); worst_root = max(worst_root, float(abs(a - roots[j]))); cnt[j] += 1; nmodes += 1
    h2[name] = dict(modes=nmodes, low_root=cnt[0], high_root=cnt[1], worst_residual=worst_res, worst_root_error=worst_root)
    h3[name] = dict(worst_difference=worst_f)
res["H2"] = dict(nets=h2, roots=roots, holds=bool(max(v["worst_residual"] for v in h2.values()) < 1e-7 and max(v["worst_root_error"] for v in h2.values()) < 1e-6))
res["H3"] = dict(nets=h3, holds=bool(max(v["worst_difference"] for v in h3.values()) < 1e-9))
print("H2 holds", res["H2"]["holds"], h2, flush=True); print("H3 holds", res["H3"]["holds"], h3, flush=True)
# H4
D3 = {'100': np.array([1.0, 0, 0]), '110': np.array([1.0, 1, 0]) / sqrt(2), '111': np.array([1.0, 1, 1]) / sqrt(3)}
rg = np.random.default_rng(1607); RD = rg.normal(size=(20, 3)); RD /= np.linalg.norm(RD, axis=1)[:, None]
DIRS = list(D3.items()) + [(f"random {i + 1}", RD[i]) for i in range(20)]
par_grip = (1.0, 2 / 3, 0.3, 0.3, 0.1)
def pp_screw(net, kh, q, par, Kc):
    w, V = np.linalg.eigh(Dk(net, q * kh, par, Kc)); best = None
    for i in range(len(w)):
        if w[i] < 1e-12: continue
        u, th = parts(net, V[:, i], par[4]); U = u.mean(0); f = abs(U @ kh) ** 2
        if best is None or f > best[0]: best = (f, i)
    i = best[1]; u, th = parts(net, V[:, i], par[4]); U = u.mean(0); T = th.mean(0); a = U @ kh; zc = (T @ kh) * np.conj(a) / abs(a) ** 2
    return float(zc.real), float(zc.imag), float(w[i]), float(abs(a) ** 2 / (abs(U) ** 2).sum())
h4 = {}
for name in ('fcc', 'bcc', 'sc', 'diamond'):
    net = NETS[name]; rws = []
    for lab, kh in DIRS:
        s1, q1, w1, al1 = pp_screw(net, kh, 0.05, par_grip, Kc); s2, q2, w2, al2 = pp_screw(net, kh, 0.1, par_grip, Kc); sm, _, _, _ = pp_screw(net, kh, 0.1, par_grip, -Kc)
        rws.append(dict(dir=lab, s05=s1, s10=s2, ratio=(s2 / s1 if s1 != 0 else None), s10_minusK=sm, quarter10=q2, along=al2))
    ratios = [x["ratio"] for x in rws if x["ratio"] is not None]
    h4[name] = dict(rows=rws, ratio_min=min(ratios) if ratios else None, ratio_max=max(ratios) if ratios else None,
                    signs=sorted(set(int(np.sign(x["s10"])) for x in rws)), s10_min=min(x["s10"] for x in rws), s10_max=max(x["s10"] for x in rws),
                    reversal=max(abs(x["s10"] + x["s10_minusK"]) / max(abs(x["s10"]), 1e-300) for x in rws), smallest_size=min(abs(x["s10"]) for x in rws))
    print("H4", name, {k: v for k, v in h4[name].items() if k != "rows"}, flush=True)
allsigns = sorted(set(sg for v in h4.values() for sg in v["signs"]))
res["H4"] = dict(nets=h4, all_signs=allsigns,
                 holds=bool(all(v["ratio_min"] is not None and v["ratio_min"] > 3.8 and v["ratio_max"] < 4.2 and v["reversal"] < 1e-6 for v in h4.values()) and len(allsigns) == 1 and allsigns[0] != 0))
print("H4 holds", res["H4"]["holds"], allsigns, flush=True)
# H5
def split(net, kh, q, par, Kc):
    w = np.linalg.eigvalsh(Dk(net, q * kh, par, Kc)); w = np.sort(w[w > 1e-14]); f = np.sqrt(w[:3]); return float((f[1] - f[0]) / f[0]), [float(x) for x in f]
h5 = []
for lab in ('100', '111'):
    kh = D3[lab]; a, fa = split(NETS['fcc'], kh, 0.05, par_grip, Kc); b, fb = split(NETS['fcc'], kh, 0.1, par_grip, Kc); c0, _ = split(NETS['fcc'], kh, 0.1, par_grip, 0.0)
    h5.append(dict(dir=lab, D05=a, D10=b, ratio=(b / a if a > 0 else None), D10_K0=c0, f10=fb))
res["H5"] = dict(rows=h5, holds=bool(all(x["ratio"] is not None and 1.9 < x["ratio"] < 2.1 and x["D10_K0"] < 1e-9 for x in h5)))
print("H5 holds", res["H5"]["holds"], h5, flush=True)
# R1 (e)
r1e = []
for name in ('srs', 'srs_mirror'):
    for lab, kh in D3.items():
        r1e.append(dict(net=name, dir=lab, **{f"K{sg}": pp_screw(NETS[name], kh, 0.1, par_grip, sg * Kc)[0] for sg in (1, 0, -1)}))
res["R1e"] = r1e; print("R1e", r1e, flush=True)
# R1 (a)
hbar, G, c = 1.054571817e-34, 6.67430e-11, 299792458.0; lP = sqrt(hbar * G / c**3)
res["R1a"] = dict(planck_length=lP, a_over_sqrtN=sqrt(4 * pi) * lP, level=c**4 / (4 * pi * G))
print("R1a", res["R1a"], flush=True)
json.dump(res, open(OUT, "w"), indent=1)
