"""What sets the level: the tests of the test note, worked.

Usage: level_tests.py <folder holding cp_bloch.py> <out json>

Paper work only: least values of written functions, eigenvalues of fixed matrices,
and arithmetic on published figures. No stepping in time and no relaxation.
The published figures are entered in MEAS below with where each was read.
"""
import sys, json, math
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, sys.argv[1])
import cp_bloch as cb

out = {}
# ---------------------------------------------------------------- nets
C = cb.Cell()
SRS = dict(name="srs", z=3, c=2 * math.sqrt(2), npos=len(C.bpos),
           edges=[(a, b, np.array(T, float) @ cb.PRIM, C.bpos[b] + np.array(T, float) @ cb.PRIM - C.bpos[a]) for a, b, T in C.edges],
           prim=cb.PRIM)
s2 = 1 / math.sqrt(2)
FPR = s2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)          # fcc translations, nearest distance 1
fe = []
for v in [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]:
    n = s2 * np.array(v, float); fe.append((0, 0, n, n))               # six links, each counted once
FCC = dict(name="fcc", z=12, c=s2, npos=1, edges=fe, prim=FPR)
for net in (SRS, FCC):
    for a, b, R, ev in net["edges"]:
        assert abs(np.linalg.norm(ev) - 1) < 1e-12
    net["pinv"] = np.linalg.inv(net["prim"])

def kmat(net, kv, x):
    """Matrix of small motions, units F/d (d = 1). Each link: x n n^T + (1 - n n^T)."""
    n = net["npos"]; K = np.zeros((3 * n, 3 * n), complex)
    for a, b, R, ev in net["edges"]:
        P = x * np.outer(ev, ev) + (np.eye(3) - np.outer(ev, ev)); ph = np.exp(1j * kv @ R)
        K[3*a:3*a+3, 3*a:3*a+3] += P; K[3*b:3*b+3, 3*b:3*b+3] += P
        K[3*a:3*a+3, 3*b:3*b+3] -= P * ph; K[3*b:3*b+3, 3*a:3*a+3] -= P * np.conj(ph)
    return K

def long_wave(net, qhat, x, q):
    """rho v^2 of the three long waves along qhat, units F/d^2, with the share of each along qhat."""
    w, V = np.linalg.eigh(kmat(net, q * qhat, x)); n = net["npos"]; res = []
    for i in range(3):
        u = V[:, i].reshape(n, 3).sum(0); u = u / np.linalg.norm(u)
        res.append((w[i] / q**2 / net["c"], abs(u @ qhat) ** 2))        # mass per sphere 1; rho = 1/c
    return res

def moduli(net, x):
    def lim(qhat):
        a, b = long_wave(net, qhat, x, 2e-3), long_wave(net, qhat, x, 1e-3)
        ia = max(range(3), key=lambda i: a[i][1]); ib = max(range(3), key=lambda i: b[i][1])
        L = (4 * b[ib][0] - a[ia][0]) / 3
        Ta = sorted(a[i][0] for i in range(3) if i != ia); Tb = sorted(b[i][0] for i in range(3) if i != ib)
        T = [(4 * tb - ta) / 3 for ta, tb in zip(Ta, Tb)]
        return L, T, b[ib][1]
    L100, T100, p100 = lim(np.array([1.0, 0, 0])); L110, T110, p110 = lim(np.array([1.0, 1, 0]) / math.sqrt(2))
    B11 = L100; B44 = sum(T100) / 2; B12 = 2 * L110 - B11 - 2 * B44
    Kw = (B11 + 2 * B12) / 3; Ke = net["z"] / (18 * net["c"]) * (x - 2)
    return dict(x=x, B11=B11, B44=B44, B12=B12, T100=T100, T110=T110, L110=L110, share_L100=p100, share_L110=p110,
                K_waves=Kw, K_energy=Ke, diff=Kw - Ke)

# ---------------------------------------------------------------- A1
z, c = 3, 2 * math.sqrt(2)
laws = {"spring": (lambda d: 0.1 + (d - 1) ** 2 / 2, lambda d: d - 1, (1.0, 2.0)),
        "12-6": (lambda d: 1.4 + 4 * (d ** -12 - d ** -6), lambda d: 4 * (-12 * d ** -13 + 6 * d ** -7), (2 ** (1 / 6), (26 / 7) ** (1 / 6))),
        "cube": (lambda d: 1 / 12 + d ** 4 / 4, lambda d: d ** 3, (0.2, 5.0))}
A1 = {}
for nm, (w, F, (lo, hi)) in laws.items():
    rows = []
    for V in (1000.0, 2000.0, 10000.0):
        Nlo, Nhi = V / (c * hi ** 3), V / (c * lo ** 3)
        E = lambda N: N * (z / 2) * w((V / (c * N)) ** (1 / 3))
        r = minimize_scalar(E, bounds=(Nlo, Nhi), method="bounded", options=dict(xatol=1e-13 * Nhi))
        d = (V / (c * r.x)) ** (1 / 3)
        # polish the spacing on the stationarity condition w - d F/3 = 0 by bisection round the minimiser
        a, b = d * (1 - 1e-4), d * (1 + 1e-4); g = lambda t: w(t) - t * F(t) / 3
        assert g(a) * g(b) < 0, (nm, V, d, g(a), g(b))
        for _ in range(200):
            m = (a + b) / 2
            if g(a) * g(m) <= 0: b = m
            else: a = m
        dp = (a + b) / 2
        rows.append(dict(V=V, N=r.x, d_min=d, d=dp, pull_per_area=z * F(dp) / (6 * c * dp ** 2), energy_per_volume=z * w(dp) / (2 * c * dp ** 3),
                         slope_x=dp * (F(dp * (1 + 1e-6)) - F(dp * (1 - 1e-6))) / (2e-6 * dp) / F(dp)))
    ds = [r["d"] for r in rows]; dm = [r["d_min"] for r in rows]
    A1[nm] = dict(rows=rows, spread=max(ds) / min(ds) - 1, spread_minimiser=max(dm) / min(dm) - 1,
                  rel_gap=max(abs(r["pull_per_area"] / r["energy_per_volume"] - 1) for r in rows))
A1["holds"] = all(A1[k]["spread"] < 1e-8 and A1[k]["rel_gap"] < 1e-8 for k in laws)
out["A1"] = A1

# ---------------------------------------------------------------- A2
A2 = {net["name"]: [moduli(net, x) for x in (0.0, 1.0, 3.0, 6.0)] for net in (SRS, FCC)}
A2["max_abs_diff"] = max(abs(r["diff"]) for k in ("srs", "fcc") for r in A2[k])
A2["holds"] = A2["max_abs_diff"] < 1e-5
out["A2"] = A2

# ---------------------------------------------------------------- A3
def grid_count(net, x, n=12):
    fail = 0; low = 1e9; tot = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                kv = 2 * math.pi * (np.array([i, j, k], float) / n) @ net["pinv"].T
                w = np.linalg.eigvalsh(kmat(net, kv, x))
                if (i, j, k) == (0, 0, 0):
                    w = np.sort(w)[3:]                                   # leave out the three motions of the whole net
                    if len(w) == 0: continue
                tot += 1; low = min(low, w[0]); fail += int(w[0] < 1e-9)
    return dict(x=x, wave_vectors=tot, failing=fail, smallest=low)
A3 = {net["name"]: [grid_count(net, x) for x in (-0.05, 0.0, 0.05)] for net in (SRS, FCC)}
out["A3"] = A3

# ---------------------------------------------------------------- A4
CASS = (2.1e-5, 2.3e-5)                                                   # gamma - 1, one standard deviation
lo, hi = CASS[0] - 2 * CASS[1], CASS[0] + 2 * CASS[1]
xs = np.concatenate([np.linspace(2.0, 100, 200001)[1:], np.logspace(2, 12, 2001)])
g1 = 1 / (1 + xs) - 1
scan = {}
for w0 in (-0.5, 0.5):
    d = np.logspace(-2, 2, 400001); g = (z / 2) * (w0 + d) / (c * d ** 3); i = int(np.argmin(g))
    dg = np.diff(g); turn = [float(d[k + 1]) for k in range(len(dg) - 1) if dg[k] * dg[k + 1] < 0]
    kind = []
    for t in turn:
        k = int(np.searchsorted(d, t)); kind.append("greatest" if g[k] > g[k - 50] and g[k] > g[k + 50] else "least")
    scan[str(w0)] = dict(least_at=float(d[i]), least_inside=bool(0 < i < len(d) - 1), turning_points=turn, kinds=kind)
out["A4"] = dict(gamma_minus_1_window=[lo, hi], largest_gamma_for_x_above_2=float(1 / (1 + xs[0])), any_x_above_2_in_window=bool(np.any((g1 >= lo) & (g1 <= hi))),
                 slope_allowed=[1 / (1 + hi) - 1, 1 / (1 + lo) - 1], slope_central=1 / (1 + CASS[0]) - 1, fixed_pull_scan=scan)
out["A4"]["holds"] = out["A4"]["any_x_above_2_in_window"]

# ---------------------------------------------------------------- rates
G, cl, hbar = 6.67430e-11, 299792458.0, 1.054571817e-34
YR, MPC = 365.25 * 86400, 3.0856775814913673e22
MEAS = dict(H0_fit=(67.4, 0.5), Om=(0.315, 0.007), H0_ladder=(73.04, 1.04),
            Gdot=(-5.0e-15, 9.6e-15), adot=(1.8e-19, 2.5e-19),
            T_cmb=2.7255, tau_mu=2.197e-6, GM_E=3.986e14, R_E=6.371e6, v_E=29.78e3, z_dec=1090.0)
Om = MEAS["Om"][0]; OL = 1 - Om; Or = Om / 3401
R = {}
for tag in ("H0_fit", "H0_ladder"):
    H = MEAS[tag][0] * 1e3 / MPC; Hy = H * YR; q1 = 1 + Om / 2 - OL
    gb = abs(MEAS["Gdot"][0]) + 2 * MEAS["Gdot"][1]
    U = MEAS["GM_E"] / (MEAS["R_E"] * cl ** 2); need = U * MEAS["v_E"] / (2 * MEAS["R_E"])
    R[tag] = dict(H_per_s=H, H_per_yr=Hy, one_plus_q=q1,
                  B1=dict(rate=q1 * Hy, bound=gb, over=q1 * Hy / gb, passes=bool(q1 * Hy <= gb)),
                  B2=dict(rate=Hy, bound=gb, over=Hy / gb, passes=bool(Hy <= gb)),
                  B3=dict(U=U, needed=need, available=3 * H, over=need / (3 * H), passes=bool(need <= 3 * H)),
                  B4=dict(settle=1 / H, lifetime=MEAS["tau_mu"], over=1 / H / MEAS["tau_mu"], passes=bool(1 / H <= MEAS["tau_mu"])),
                  C1=dict(G_bound_over_H=gb / Hy, alpha_bound_over_H=(abs(MEAS["adot"][0]) + 2 * MEAS["adot"][1]) / Hy),
                  H_steady=MEAS[tag][0] * math.sqrt(OL), corpus_over_steady=69.32 / (MEAS[tag][0] * math.sqrt(OL)),
                  u_dark=3 * OL * H ** 2 * cl ** 2 / (8 * math.pi * G))
zd = MEAS["z_dec"]; ratio = math.sqrt(Om * (1 + zd) ** 3 + Or * (1 + zd) ** 4 + OL)
R["B5"] = dict(ratio=ratio, passes=bool(abs(ratio - 1) <= 0.1), Or=Or, OL=OL)
sig = 5.670374419e-8; u_cmb = 4 * sig * MEAS["T_cmb"] ** 4 / cl
lP = math.sqrt(hbar * G / cl ** 3); Fg = cl ** 4 / (4 * math.pi * G)
R["R1b"] = dict(pull_N=Fg, planck_length=lP, stress_at_largest_grain=Fg / (5e-28) ** 2, stress_at_planck=Fg / lP ** 2, u_cmb=u_cmb,
                grain_that_would_match_dark=math.sqrt(Fg / R["H0_fit"]["u_dark"]), horizon_c_over_H=cl / R["H0_fit"]["H_per_s"])
out["rates"] = R; out["MEAS"] = MEAS
json.dump(out, open(sys.argv[2], "w"), indent=1, default=float)

# ---------------------------------------------------------------- log
print("A1 holds:", A1["holds"])
for k in laws: print("  ", k, "d =", ["%.10f" % r["d"] for r in A1[k]["rows"]], "spread %.1e (minimiser %.1e) gap %.1e x = %.3f" % (A1[k]["spread"], A1[k]["spread_minimiser"], A1[k]["rel_gap"], A1[k]["rows"][0]["slope_x"]))
print("A2 holds:", A2["holds"], "max diff %.2e" % A2["max_abs_diff"])
for k in ("srs", "fcc"):
    for r in A2[k]: print("   %s x=%g B11 %.6f B44 %.6f B12 %.6f K_waves %.6f K_energy %.6f  T100 %s T110 %s L110 %.6f" % (k, r["x"], r["B11"], r["B44"], r["B12"], r["K_waves"], r["K_energy"], ["%.6f" % t for t in r["T100"]], ["%.6f" % t for t in r["T110"]], r["L110"]))
for k in ("srs", "fcc"):
    for r in A3[k]: print("A3 %s x=%+.2f failing %d of %d smallest %.3e" % (k, r["x"], r["failing"], r["wave_vectors"], r["smallest"]))
print("A4 holds:", out["A4"]["holds"], "largest gamma for x > 2: %.6f" % out["A4"]["largest_gamma_for_x_above_2"], "slope allowed", out["A4"]["slope_allowed"], "scan", scan)
for tag in ("H0_fit", "H0_ladder"):
    r = R[tag]; print(tag, "H %.4e /yr 1+q %.4f | B1 %.3e vs %.3e over %.0f | B2 over %.0f | B3 need %.3e avail %.3e over %.3e | B4 over %.3e | C1 %.2e %.2e | steady %.2f corpus/steady %.3f | u_dark %.3e" % (
        r["H_per_yr"], r["one_plus_q"], r["B1"]["rate"], r["B1"]["bound"], r["B1"]["over"], r["B2"]["over"], r["B3"]["needed"], r["B3"]["available"], r["B3"]["over"], r["B4"]["over"], r["C1"]["G_bound_over_H"], r["C1"]["alpha_bound_over_H"], r["H_steady"], r["corpus_over_steady"], r["u_dark"]))
print("B5 ratio %.1f passes %s" % (ratio, R["B5"]["passes"]))
print("R1b", {k: "%.3e" % v for k, v in R["R1b"].items()})
