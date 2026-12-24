"""An opening near its limit: the seven lines Y1 to Y7 of the test note, and the read-outs it asks for.
Usage: openings_tests.py <out json>
Integrals, linear solves, least values of fixed functions and eigenvalues of fixed matrices. Nothing is stepped in time.
The flows through the openings live on the links of the net of cells, which on all three nets is a net of the same kind as the
net of spheres. Units: the opening's small-signal stiffness at rest is 1; flows in radians."""
import sys, json, itertools, time
import numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
T0 = time.time(); out = {}; TP = 2 * np.pi
def log(*a): print("[%6.1fs]" % (time.time() - T0), *a, flush=True)

# ---- Y1 the three laws
xs = np.linspace(0.02, 0.98, 25)
ea = max(abs(np.sin(quad(lambda v: 1 / np.sqrt(1 - v * v), 0, v, epsabs=1e-13)[0]) - v) for v in xs)
qa = [quad(lambda v: 1 / np.sqrt(1 - v * v), 0, v, epsabs=1e-13)[0] for v in xs]
es = max(abs(np.cos(q) - np.sqrt(1 - v * v)) for q, v in zip(qa, xs))
lim = quad(lambda t: 1.0, 0, np.pi / 2)[0]; near = quad(lambda v: 1 / np.sqrt((1 - v) * (1 + v)), 0, 1)[0]
qb = [quad(lambda v: (1 - v * v) ** -1.5, 0, v, epsabs=1e-13, epsrel=1e-13)[0] for v in xs]
eb = max(abs(q / np.sqrt(1 + q * q) - v) for q, v in zip(qb, xs))
g = np.linspace(0, 1, 2000001); qc = g * np.sqrt(1 - g * g); k = int(np.argmax(qc))
qct = [quad(lambda v: np.sqrt(1 - v * v) - v * v / np.sqrt(1 - v * v), 0, v, epsabs=1e-13)[0] for v in xs]
ec = max(abs(q - v * np.sqrt(1 - v * v)) for q, v in zip(qct, xs))
out["Y1"] = dict(sine=ea, S_is_cosine=es, flow_at_level_over_half_pi=near / (np.pi / 2), levels_off=eb, capped_law=ec, cap=float(qc[k]), cap_at_A=float(g[k]))
out["Y1"]["holds"] = bool(max(ea, es, eb, ec, abs(near / (np.pi / 2) - 1), abs(qc[k] - .5)) < 1e-9 and abs(g[k] - 1 / np.sqrt(2)) < 1e-6)
log("Y1", out["Y1"])

# ---- Y2 one opening and a linear rest: energy beta*(1-cos x) + (x - e)^2/2
def held(beta, e, law="sine", span=8 * np.pi, n=40001):
    x = np.linspace(-span, span, n)
    f = (beta * np.sin(x) if law == "sine" else beta * x / np.sqrt(1 + x * x)) + x - e
    c = np.where((f[:-1] < 0) & (f[1:] >= 0))[0]
    return len(c)                                     # upward crossings are held states
th0 = brentq(lambda x: np.tan(x) - x, np.pi + 1e-6, 1.5 * np.pi - 1e-9); b0 = np.sqrt(1 + th0 ** 2)
res = []
for b in (0.5, 0.9, 0.99, 1.01, 1.1, 1.5, 2.0, 3.0, 4.5, 4.6, 4.61, 5.0, 8.0):
    m = max(held(b, e) for e in np.linspace(0, TP, 181))
    res.append((b, held(b, 0.0), m))
Bs = [(b, max(held(b, e, "off") for e in np.linspace(0, 20, 81))) for b in (0.5, 2, 5, 50)]
rng = {}
for b in (1.0001, 2.0): 
    x1 = np.arccos(-1 / b); hi = x1 + b * np.sin(x1); rng[str(b)] = [float(360 - np.degrees(hi)), float(np.degrees(hi))]
out["Y2"] = dict(first_root=th0, threshold_no_push=float(b0), beta_states_nopush_most=res, levelling_law=Bs, push_range_degrees=rng)
out["Y2"]["holds"] = bool(all((m >= 2) == (b > 1) for b, _, m in res) and all((z >= 2) == (b > b0) for b, z, _ in res) and all(m == 1 for _, m in Bs) and abs(b0 - 4.6033) < 5e-5)
log("Y2", out["Y2"])

# ---- the nets of cells
def net(name, L):
    if name == "sc": A = np.eye(3); B = np.zeros((1, 3)); nn = 1.0
    if name == "diamond": A = np.array([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]]); B = np.array([[0, 0, 0], [.25, .25, .25]]); nn = np.sqrt(3) / 4
    if name == "srs":
        A = .5 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]); u = 1 / 8
        B = np.array([[u, u, u], [.5 - u + 0, -u + 0, .5 + u], [-u, .5 + u, .5 - u], [.5 + u, .5 - u, -u]]); nn = np.sqrt(2) / 4
    n = len(B); cells = list(itertools.product(range(L), repeat=3)); idx = {c: i for i, c in enumerate(cells)}
    links = []
    for s in range(n):
        for b in range(n):
            for T in itertools.product(range(-3, 4), repeat=3):
                v = B[b] + np.array(T) @ A - B[s]
                if abs(np.linalg.norm(v) - nn) < 1e-6 and ((s < b) or (s == b and T > tuple(-t for t in T))): links.append((s, b, T, v))
    I, J, vec = [], [], []
    for c in cells:
        for (s, b, T, v) in links:
            I.append(idx[c] * n + s); J.append(idx[tuple((c[i] + T[i]) % L for i in range(3))] * n + b); vec.append(v)
    N = n * L ** 3; E = len(I)
    D = sp.csr_matrix((np.r_[np.ones(E), -np.ones(E)], (np.r_[I, J], np.r_[np.arange(E), np.arange(E)])), shape=(N, E))
    deg = np.bincount(np.r_[I, J], minlength=N)
    return dict(name=name, N=N, E=E, D=D, I=np.array(I), J=np.array(J), z=int(deg[0]), alike=bool((deg == deg[0]).all()), vec=np.array(vec))
BLOCKS = dict(srs=(5, 8), diamond=(6, 10), sc=(8, 12)); NETS = {}
for nm, Ls in BLOCKS.items():
    for L in Ls: NETS[nm, L] = net(nm, L)
    log(nm, [(NETS[nm, L]["N"], NETS[nm, L]["E"], NETS[nm, L]["z"], NETS[nm, L]["alike"]) for L in Ls])
def lap(nt, w=None):
    D = nt["D"]; W = sp.identity(nt["E"]) if w is None else sp.diags(w); return (D @ W @ D.T).tocsc()
def solver(nt):                                        # one cell's potential held at nought
    K = lap(nt)[1:, 1:].tocsc(); lu = spl.splu(K)
    def f(r): x = np.zeros(nt["N"]); x[1:] = lu.solve(r[1:]); return x
    return f

# ---- Y3
Y3 = {}
for key, nt in NETS.items():
    sv = solver(nt); nt["sv"] = sv; worst = 0
    for e in range(0, nt["E"], max(1, nt["E"] // 40)):
        r = np.zeros(nt["N"]); r[nt["I"][e]] = 1; r[nt["J"][e]] = -1; x = sv(r); R = x[nt["I"][e]] - x[nt["J"][e]]
        worst = max(worst, abs(R - 2 / nt["z"] * (1 - 1 / nt["N"])))
    Y3["%s %d" % key] = dict(cells=nt["N"], openings_per_cell=nt["z"], worst_difference=worst, beta_open_net=(nt["z"] - 2) / 2)
out["Y3"] = dict(blocks=Y3, holds=bool(all(v["worst_difference"] < 1e-9 for v in Y3.values()) and all((v["openings_per_cell"] - 2) / 2 < b0 for v in Y3.values())))
log("Y3", out["Y3"])

# ---- laws and the least-energy state with counts kept
def U(f): return 1 - np.cos(f)
def newton(nt, q, f0, steps=60, tol=1e-12):
    """state at which the push is a difference of potentials: solve sin f = D^T p, D f = q (saddle Newton with damping)"""
    D = nt["D"]; E, N = nt["E"], nt["N"]; f = f0.copy(); p = nt["sv"](D @ np.sin(f))
    for it in range(steps):
        r1 = np.sin(f) - D.T @ p; r2 = D @ f - q; nr = np.sqrt(r1 @ r1 + r2 @ r2)
        if nr < tol: break
        K = sp.bmat([[sp.diags(np.cos(f)), -D.T[:, 1:]], [D[1:, :], None]]).tocsc()
        dx = spl.splu(K).solve(-np.r_[r1, r2[1:]]); a = 1.0
        while a > 1e-4:
            fn = f + a * dx[:E]; pn = p.copy(); pn[1:] += a * dx[E:]; s1 = np.sin(fn) - D.T @ pn; s2 = D @ fn - q
            if np.sqrt(s1 @ s1 + s2 @ s2) < nr: break
            a /= 2
        f, p = fn, pn
    return f, p, nr, it
def least_curvature(nt, f):
    """least of x.diag(cos f).x over x.x with D x = 0, by inverse iteration round a shift below it, checked by inertia"""
    D = nt["D"]; E = nt["E"]; c = np.cos(f)
    def neg(s):                                        # number of curvatures below s: inertia by the reduced matrix
        w = 1 / (c - s); M = (D[1:, :] @ sp.diags(w) @ D[1:, :].T).toarray(); ev = np.linalg.eigvalsh(M)
        return int((c - s < 0).sum() + 0) - int((ev < 0).sum())
    return neg
def projector_least(nt, f, k=1):
    D = nt["D"]; E = nt["E"]; sv = nt["sv"]; c = np.cos(f)
    P = lambda x: x - D.T @ sv(D @ x)
    A = spl.LinearOperator((E, E), matvec=lambda x: 3 * P(x) - P(c * P(x)), dtype=float)   # largest of 3P - PcP
    w = spl.eigsh(A, k=k, which="LA", tol=1e-9, return_eigenvectors=False, v0=np.random.default_rng(1).normal(size=E))
    return float(3 - w.max())

# ---- Y4 Y5 one whole turn in one cell
Y5 = {}
for key, nt in NETS.items():
    nm, L = key; N, z = nt["N"], nt["z"]; s = TP / (1 - 1 / N); q = np.full(N, -s / N); q[0] += s
    f = nt["D"].T @ nt["sv"](q); own = np.where((nt["I"] == 0) | (nt["J"] == 0))[0]
    lin_own = np.degrees(np.abs(f[own])); Elin = float((f @ f) / 2)
    f, p, nr, it = newton(nt, q, f); a = np.degrees(np.abs(f)); others = np.delete(a, own)
    neg = least_curvature(nt, f); lc = projector_least(nt, f)
    Y5["%s %d" % key] = dict(cells=N, openings=nt["E"], own_degrees_straight_law=[float(lin_own.min()), float(lin_own.max())], own_degrees=[float(a[own].min()), float(a[own].max())],
        own_stiffness=[float(np.cos(f[own]).min()), float(np.cos(f[own]).max())], largest_other_degrees=float(others.max()), left_over=float(nr), steps=it,
        least_curvature=lc, curvatures_below_0=neg(1e-9), curvatures_below_0p02=neg(0.02), energy=float(U(f).sum()), energy_straight_law=Elin)
    log(key, Y5["%s %d" % key])
out["Y4"] = dict(own=[(k, v["own_degrees"], v["own_degrees_straight_law"]) for k, v in Y5.items()])
want = dict(srs=120, diamond=90, sc=60)
out["Y4"]["holds"] = bool(all(max(abs(np.array(v["own_degrees"] + v["own_degrees_straight_law"]) - want[k.split()[0]])) < 1e-6 for k, v in Y5.items()))
out["Y5"] = dict(blocks=Y5, holds=bool(all(v["left_over"] < 1e-9 and v["least_curvature"] > 0.02 and v["curvatures_below_0p02"] == 0 for v in Y5.values())))
log("Y4", out["Y4"]["holds"], "Y5", out["Y5"]["holds"])

# ---- Y6 one opening taken over while everything else follows, then pairs of opposite whole turns
def follow(nt, e0, psi, f):
    """least energy with no counts and the flow through opening e0 held at psi: Newton on the saddle equations"""
    D, E, N = nt["D"], nt["E"], nt["N"]; ex = sp.csr_matrix(([1.0], ([0], [e0])), shape=(1, E)); C = sp.vstack([D[1:, :], ex]).tocsr()
    q = np.zeros(N); q[-1] = psi; f = f.copy(); lam = np.zeros(N)
    for it in range(40):
        r = np.r_[np.sin(f) - C.T @ lam, C @ f - q]
        if np.abs(r).max() < 1e-11: break
        dx = spl.splu(sp.bmat([[sp.diags(np.cos(f)), -C.T], [C, None]]).tocsc()).solve(-r); f = f + dx[:E]; lam = lam + dx[E:]
    return f, float(lam[-1]), float(np.abs(r).max())
def fall(nt, f0, seed=3):
    """nearest state of least energy among flows with the same counts: L-BFGS on flows that add to nothing at every cell"""
    D, E, sv = nt["D"], nt["E"], nt["sv"]; P = lambda x: x - D.T @ sv(D @ x)
    rg = np.random.default_rng(seed); y0 = 1e-3 * P(rg.normal(size=E))
    fun = lambda y: (lambda f: (float(U(f).sum()), P(np.sin(f))))(f0 + P(y))
    r = minimize(fun, y0, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxfun=6000, ftol=1e-15, gtol=1e-9, maxcor=20))
    return f0 + P(r.x), float(np.abs(r.jac).max())
Y6 = {}
for nm, L in (("srs", 5), ("diamond", 6), ("sc", 8)):
    nt = NETS[nm, L]; N, E = nt["N"], nt["E"]; adj = [[] for _ in range(N)]
    for e in range(E): adj[nt["I"][e]].append((nt["J"][e], e)); adj[nt["J"][e]].append((nt["I"][e], e))
    e0 = adj[0][0][1]; f = np.zeros(E); prof = []
    for deg in range(0, 181, 5):
        f, push, left = follow(nt, e0, np.radians(deg), f); prof.append((deg, float(U(f).sum()), push, left))
    dist = {0: 0}; order = [0]; pos = {0: np.zeros(3)}
    for u in order:
        for v, e in adj[u]:
            if v not in dist: dist[v] = dist[u] + 1; pos[v] = pos[u] + (nt["vec"][e] if nt["I"][e] == u else -nt["vec"][e]); order.append(v)
    unit = np.linalg.norm(nt["vec"][0]); seen = set(); pairs = []
    for v in order[1:]:
        r = round(float(np.linalg.norm(pos[v]) / unit), 4)
        if dist[v] > 5 or r > 3.3 or (dist[v], r) in seen: continue
        seen.add((dist[v], r)); q = np.zeros(N); q[0] = TP; q[v] = -TP; f0 = nt["D"].T @ nt["sv"](q)
        ff, gr = fall(nt, f0); en = float(U(ff).sum()); d = dict(steps=dist[v], separation=r, energy_from=float(U(f0).sum()), energy_at_rest=en, gradient=gr, held=bool(en > 1e-6))
        if en > 1e-6:
            a = np.degrees(np.abs(ff)); d.update(largest_flow_degrees=float(a.max()), openings_past_the_level=int((a > 90 + 1e-6).sum()), least_curvature=projector_least(nt, ff))
        pairs.append(d)
    pairs.sort(key=lambda d: d["separation"])
    near = [d for d in pairs if d["steps"] == 1]
    Y6[nm] = dict(cells=N, one_opening=dict(top_degrees=max(prof, key=lambda t: t[1])[0], energy_at_half_turn=prof[-1][1], largest_push=max(p[2] for p in prof), at_degrees=max(prof, key=lambda t: t[2])[0], push_at_half_turn=prof[-1][2], left_over=max(p[3] for p in prof), rises_all_the_way=bool(all(b[1] > a[1] for a, b in zip(prof, prof[1:])))), pairs=pairs, nearest_held=[d["held"] for d in near])
    log(nm, json.dumps(Y6[nm]["one_opening"])); [log("   ", d) for d in pairs]
out["Y6"] = dict(nets=Y6, holds=bool(not any(any(v["nearest_held"]) for v in Y6.values())))

# ---- Y7 one element of stiffness S on a line of cells
def refl(w, S):
    k = 2 * np.arcsin(w / 2); z = np.exp(1j * k)      # u_n = z^n + r z^-n for n <= 0, t z^n for n >= 1
    M = np.array([[-w * w + 1 + S - z, -S * z], [-S, (-w * w + 1 + S) * z - z * z]]); rhs = -np.array([-w * w + 1 + S - 1 / z, -S])
    r, t = np.linalg.solve(M, rhs); return abs(r), abs(t)
Ss = np.logspace(-3, 0, 31); w = 1e-3; dif = []; bal = []
for S in Ss:
    r, t = refl(w, S); X = w / 2 * (1 / S - 1); dif.append(abs(r - X / np.sqrt(1 + X * X))); bal.append(abs(r * r + t * t - 1))
lam = 1.054571817e-34 / 9.1093837139e-31 / 2.99792458e8; we = 5e-28 / lam; Sh = 1 / (1 + 2 / we)
pw = {str(S): (we / 2 * (1 / S - 1)) ** 2 for S in (0.5, -0.5)}
out["Y7"] = dict(worst=max(dif), power_balance=max(bal), wd_over_v_at_the_electrons_rate=we, S_for_half=Sh, distance_from_level=Sh ** 2 / 2, power_turned_back=pw,
                 holds=bool(max(dif) < 1e-5 and abs(Sh - 6.5e-16) < 0.05e-16 and max(pw.values()) < 1e-29))
log("Y7", out["Y7"])

# ---- read-outs: energy without end, weight, how far a turn goes on a wide surface
RO = {}
for nm, Ls in BLOCKS.items():
    a, b = (Y5["%s %d" % (nm, L)] for L in Ls); fa = 1 / Ls[0]; fb = 1 / Ls[1]
    ext = lambda x, y: y + (y - x) * fb / (fa - fb)
    RO[nm] = dict(straight=ext(a["energy_straight_law"], b["energy_straight_law"]), law_a=ext(a["energy"], b["energy"]), saving=[a["energy_straight_law"] - a["energy"], b["energy_straight_law"] - b["energy"]])
Eours = 15.43997 - RO["srs"]["saving"][1]; ah = 1.602176634e-19 * 1e6 * 1e-15 * 1.43996448                       # alpha hbar c in J m
weight = Eours / (4 * np.sqrt(2) * np.pi) * ah / 5e-28 / (9.1093837139e-31 * 2.99792458e8 ** 2)
RO["ours_law_a_from_the_exact_straight_value"] = Eours; RO["ours_weight_in_electrons_at_5e-28_m"] = weight; RO["grain_that_would_make_it_one_electron_m"] = weight * 5e-28
RO["openings_on_a_sphere_of_the_electrons_length_at_one_per_d2"] = 4 * np.pi * (lam / 5e-28) ** 2; RO["share_of_the_level_per_opening_there"] = 4 / RO["openings_on_a_sphere_of_the_electrons_length_at_one_per_d2"]
out["readouts"] = RO; log(RO)
print({k: out[k]["holds"] for k in out if k.startswith("Y")})
json.dump(out, open(sys.argv[1], "w"), indent=1, default=float)
