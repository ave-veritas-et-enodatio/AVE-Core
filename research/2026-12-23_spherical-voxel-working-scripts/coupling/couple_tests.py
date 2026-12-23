"""Light across a step in the two constants, on the srs contact pattern. Tests Q1 to Q5 of the test note.
Usage: couple_tests.py <folder holding cp_bloch.py> <out json>
Static linear algebra and roots of fixed functions only. Units: d = 1, rho1 = kappa1 = 1."""
import sys, json, time
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, sys.argv[1])
from cp_bloch import Cell
C = Cell(); assert len(C.edges) == 6 and len(C.rings) == 6
LAYER = np.sqrt(2.0)                       # thickness of a layer, units of d
mR = lambda R: -R[0] + R[1] + R[2]         # layers moved by the translation R
EX = C.emid[:, 0]
RX = np.array([np.mean([EX[e] + mR(R) * LAYER for (e, s, R) in ring]) for ring in C.rings])
OFF = 0.01                                 # the block edge is put just off any midpoint

def row(M, rho2, kap2):
    """squared frequencies of the closed row of M layers; block 1 = M/4 layers with (1,1)"""
    P = M * LAYER; P1 = (M // 4) * LAYER
    inb1 = lambda x: ((x - OFF) % P) < P1
    D = np.zeros((6 * M, 6 * M)); rho = np.ones(6 * M); kap = np.ones(6 * M)
    for m in range(M):
        for e in range(6):
            if not inb1(EX[e] + m * LAYER): rho[6 * m + e] = rho2
        for f, ring in enumerate(C.rings):
            if not inb1(RX[f] + m * LAYER): kap[6 * m + f] = kap2
            for (e, s, R) in ring:
                D[6 * m + f, 6 * ((m + mR(R)) % M) + e] += s
    A = (D * np.sqrt(kap)[:, None]) / np.sqrt(rho)[None, :]
    w2 = np.linalg.eigvalsh(A.T @ A)
    return w2, int(np.sum(rho == 1.0)), int(np.sum(kap == 1.0))

def formula(M, rho2, kap2, n=4, r_override=None):
    """lowest n levels of the two-line formula (K3), a double root counted twice"""
    N1 = M // 4; N2 = M - N1
    t1 = 0.25; t2 = 0.25 * np.sqrt(rho2 / kap2)
    r0 = np.sqrt(kap2 * rho2) if r_override is None else r_override      # Z1/Z2
    T = N1 * t1 + N2 * t2
    roots = []
    for r in (r0, 1.0 / r0):
        g = lambda w: np.sin(w * N1 * t1 / 2) * np.cos(w * N2 * t2 / 2) + r * np.cos(w * N1 * t1 / 2) * np.sin(w * N2 * t2 / 2)
        ws = np.linspace(1e-9, 2 * np.pi * (n + 2) / T, 40001); gv = g(ws)
        for i in np.nonzero(gv[:-1] * gv[1:] < 0)[0]:
            roots.append(brentq(g, ws[i], ws[i + 1], xtol=1e-15, rtol=1e-14))
    return np.sort(roots)[:n], T

def levels(w2):
    nz = np.sqrt(w2[w2 > 1e-8 * w2.max()]); low = nz[:8]
    return low.reshape(4, 2).mean(axis=1), float(np.max(np.abs(low.reshape(4, 2)[:, 0] - low.reshape(4, 2)[:, 1]) / low.reshape(4, 2).mean(axis=1))), int(np.sum(w2 <= 1e-8 * w2.max())), low

res = {}; t0 = time.time()
# ---- Q1 control
M = 400; w2, _, _ = row(M, 1.0, 1.0)
nz = np.sort(w2[w2 > 1e-8 * w2.max()])
X = 2 * np.pi * np.arange(1, M) / M
want = np.sort(np.repeat(26 - 24 * np.cos(X) - 2 * np.cos(2 * X), 2))
ok_count = len(nz) == len(want)
worst = float(np.max(np.abs(nz - want) / want)) if ok_count else None
res["Q1"] = {"M": M, "nonzero": int(len(nz)), "expected": int(len(want)), "worst_relative": worst, "zero_patterns": int(len(w2) - len(nz)),
             "holds": bool(ok_count and worst < 1e-8)}
print("Q1", res["Q1"], flush=True)
# ---- Q2, Q3, Q4
cases = {"matched (2 rho, kappa/2)": (2.0, 0.5), "rho x4": (4.0, 1.0), "kappa x4": (1.0, 4.0), "both x2": (2.0, 2.0)}
out = {}
for name, (r2, k2) in cases.items():
    o = {"rho2": r2, "kappa2": k2, "Z1_over_Z2": float(np.sqrt(r2 * k2)), "delay2_over_delay1": float(np.sqrt(r2 / k2))}
    for M in (400, 800):
        w2, n1c, n1r = row(M, r2, k2); lv, pol, nzero, low = levels(w2)
        fo, T = formula(M, r2, k2); f1, _ = formula(M, r2, k2, r_override=1.0)
        o[str(M)] = {"lattice_levels": lv.tolist(), "formula_levels": fo.tolist(), "formula_levels_impedance_ratio_1": f1.tolist(),
                     "misfit": float(np.max(np.abs(lv - fo) / fo)), "misfit_ratio_1": float(np.max(np.abs(lv - f1) / f1)),
                     "polarisation_split": pol, "zero_patterns": nzero, "contacts_block1": n1c, "rings_block1": n1r,
                     "spread_lowest_four": float((low[:4].max() - low[:4].min()) / low[:4].mean()), "total_delay": float(T)}
        print(name, M, {k: v for k, v in o[str(M)].items() if k in ("misfit", "misfit_ratio_1", "polarisation_split", "spread_lowest_four", "zero_patterns")}, f"{time.time() - t0:.0f}s", flush=True)
    out[name] = o
res["cases"] = out
conv = lambda o: (o["400"]["misfit"] < 0.02) and (o["800"]["misfit"] < 0.6 * o["400"]["misfit"] or o["800"]["misfit"] < 1e-4)
m = out["matched (2 rho, kappa/2)"]
res["Q2"] = {"misfit_400": m["400"]["misfit"], "misfit_800": m["800"]["misfit"], "spread_400": m["400"]["spread_lowest_four"], "spread_800": m["800"]["spread_lowest_four"],
             "holds": bool(conv(m) and m["400"]["spread_lowest_four"] < 0.01 and (m["800"]["spread_lowest_four"] < m["400"]["spread_lowest_four"] or m["800"]["spread_lowest_four"] < 1e-6))}
un = ["rho x4", "kappa x4", "both x2"]
res["Q3"] = {"misfit_400": [out[k]["400"]["misfit"] for k in un], "misfit_800": [out[k]["800"]["misfit"] for k in un], "holds": bool(all(conv(out[k]) for k in un))}
res["Q4"] = {"misfit_ratio_1_at_800": [out[k]["800"]["misfit_ratio_1"] for k in un], "holds": bool(all(out[k]["800"]["misfit_ratio_1"] > 0.02 for k in un))}
if not res["Q1"]["holds"]: v = "NOT CONCLUDED, THE ROW WAS BUILT WRONGLY"
elif not res["Q4"]["holds"]: v = "NOT CONCLUDED, THE TEST CANNOT TELL IMPEDANCES APART"
elif not (res["Q2"]["holds"] and res["Q3"]["holds"]): v = "THE DELAY AND THE IMPEDANCE DO NOT FIX LIGHT ACROSS A STEP ON OUR NET"
else: v = "ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE; THE SPACING ALONE GIVES EQUAL CHANGE AND HALF THE SLOWING; THE OTHER HALF NEEDS A LAW THE BRANCH DOES NOT HAVE"
res["verdict"] = v; res["seconds"] = time.time() - t0
json.dump(res, open(sys.argv[2], "w"), indent=1)
print("Q2", res["Q2"]); print("Q3", res["Q3"]); print("Q4", res["Q4"]); print("VERDICT", v)
