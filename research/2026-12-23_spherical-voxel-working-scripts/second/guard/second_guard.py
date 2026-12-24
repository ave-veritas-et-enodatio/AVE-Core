"""Tests three fixed statements about charged-lepton mass ratios: (M7) how often two fixed
grammars of closed forms land near 206.7683, 210.61 and near decoy targets; (M15) whether an
exponent law with one base and whole numbers 0..12, fitted to the muon, can give the tau; and
(M16) Koide's form (the ratio Q, the muon and tau ratios at r = sqrt 2 and phase 2/9, the
phase sensitivity, the dressed links, and two algebraic identities). Deterministic (fixed
seed); needs numpy, mpmath, sympy. Run as  PYTHONPATH=/tmp/pylib python3 second_guard.py ;
results are written to second_guard.json beside the script."""

import json
import os
from fractions import Fraction
from itertools import combinations, permutations

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

INV_ALPHA = mp.mpf("137.035999177")
ALPHA = 1 / INV_ALPHA
ME = mp.mpf("0.51099895069")
MMU = mp.mpf("105.6583755")
MTAU = mp.mpf("1776.93")
R_MU = mp.mpf("206.7682830")
SIG_R_MU = mp.mpf("0.0000046")
R_TAU = mp.mpf("3477.37")

# ---------------------------------------------------------------- M7: grammars
a_val = float(ALPHA)
PHI = {"srs": np.pi * np.sqrt(2) / 24, "diamond": np.pi * np.sqrt(3) / 16, "sc": np.pi / 6,
       "bcc": np.pi * np.sqrt(3) / 8, "fcc": np.pi / (3 * np.sqrt(2))}
A_SET = [-2, -1, 0, 1, 2]
B_SET = [0, 0.5, 1, 1.5, 2]


def build_g1():
    cs = [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("1/2", .5), ("1/3", 1 / 3), ("1/4", .25),
          ("3/2", 1.5), ("2/3", 2 / 3), ("4/3", 4 / 3), ("3/4", .75), ("sqrt2", np.sqrt(2)),
          ("sqrt3", np.sqrt(3)), ("1/sqrt2", 1 / np.sqrt(2)), ("1/sqrt3", 1 / np.sqrt(3))]
    vals, forms = [], []
    # f = 0 first so that the form kept for a repeated value is the shortest one
    for f in [0, 1, -1]:
        for name, p in PHI.items():
            for cn, c in cs:
                for a in A_SET:
                    for b in B_SET:
                        vals.append(c * np.pi ** a * a_val ** (-b) * p ** f)
                        s = f"{cn} * pi^{a} * alpha^-{b}"
                        if f:
                            s += f" * phi_{name}^{f}"
                        forms.append(s)
    return np.array(vals), forms


def build_g2():
    vals, forms, seen = [], [], set()
    for q in range(1, 13):
        for p in range(1, 13):
            for n in [1, 2, 3, 5, 6, 7]:
                for a in A_SET:
                    for b in B_SET:
                        vals.append(p / q * np.sqrt(n) * np.pi ** a * a_val ** (-b))
                        forms.append(f"({p}/{q}) * sqrt{n} * pi^{a} * alpha^-{b}")
    return np.array(vals), forms


def dedupe(vals, forms):
    order = np.argsort(vals, kind="stable")
    keep_v, keep_i, gaps = [], [], []
    last = None
    for i in order:
        v = vals[i]
        if last is not None:
            rel = abs(v - last) / abs(last)
            if rel <= 1e-12:
                keep_i[-1] = min(keep_i[-1], i)
                last = v
                continue
            gaps.append(rel)
        keep_v.append(v)
        keep_i.append(i)
        last = v
    return np.array(keep_v), [forms[i] for i in keep_i], float(min(gaps))


def count(v, T, w):
    return int(np.sum(np.abs(v / T - 1.0) <= w))


grams = {}
m7 = {"percentile_rule": "numpy.percentile default (linear interpolation)"}
for name, builder in [("G1", build_g1), ("G2", build_g2)]:
    v, f = builder()
    dv, df, mingap = dedupe(v, f)
    grams[name] = (dv, df)
    m7[name + "_raw"] = len(v)
    m7[name + "_distinct"] = len(dv)
    m7[name + "_smallest_relative_gap_between_distinct"] = mingap

dec_lo = [100 * 4 ** ((j + 0.5) / 400) for j in range(400)]
dec_hi = [2000 * 3 ** ((j + 0.5) / 400) for j in range(400)]
m7["counts"] = []
for name in ["G1", "G2"]:
    v = grams[name][0]
    for w in [0.0023, 0.01]:
        d = np.array([count(v, T, w) for T in dec_lo])
        p5, p95 = np.percentile(d, 5), np.percentile(d, 95)
        for T in [206.7683, 210.61]:
            c = count(v, T, w)
            m7["counts"].append({"grammar": name, "window": w, "target": T, "count": c,
                                 "p5": float(p5), "p95": float(p95),
                                 "inside": bool(p5 <= c <= p95),
                                 "decoy_median": float(np.median(d)),
                                 "decoys_below": int(np.sum(d < c)),
                                 "decoys_above": int(np.sum(d > c))})
for name in ["G1", "G2"]:
    v = grams[name][0]
    hit = sum(count(v, T, 0.0003) >= 1 for T in dec_hi)
    m7[name + "_high_decoys_with_value_within_0.03pc"] = [hit, 400, hit / 400]
    hit = sum(count(v, T, 0.0023) >= 1 for T in dec_lo)
    m7[name + "_low_decoys_with_value_within_0.23pc"] = [hit, 400]

for name in ["G1", "G2"]:
    v, f = grams[name]
    for T in [206.7683, 210.61]:
        idx = np.argsort(np.abs(v - T))[:5]
        m7[f"{name}_nearest_{T}"] = [
            {"value": float(v[i]), "relative_miss_percent": float((v[i] / T - 1) * 100),
             "form": f[i]} for i in idx]
v, f = grams["G1"]
for T in [3477.37, 3576.2]:
    idx = np.where(np.abs(v / T - 1) <= 0.0003)[0]
    m7[f"G1_within_0.03pc_of_{T}"] = [
        {"value": float(v[i]), "relative_miss_percent": float((v[i] / T - 1) * 100),
         "form": f[i]} for i in idx]

x = mp.pi * mp.sqrt(2) / 24 / ALPHA ** 2
m7["packing_over_alpha2"] = {
    "value": mp.nstr(x, 12),
    "percent_from_3477.37": float((x / R_TAU - 1) * 100),
    "difference_over_0.18": float((x - R_TAU) / mp.mpf("0.18")),
    "unrounded_measured_ratio": mp.nstr(MTAU / ME, 10),
    "percent_from_unrounded": float((x / (MTAU / ME) - 1) * 100),
    "units_of_0.18_from_unrounded": float((x - MTAU / ME) / mp.mpf("0.18"))}
m7["a_holds"] = all(count(grams["G2"][0], T, 0.0023) >= 1 for T in [206.7683, 210.61])
m7["b_holds"] = all(r["inside"] for r in m7["counts"])
m7["c_holds"] = m7["G1_high_decoys_with_value_within_0.03pc"][2] > 0.03
OUT["M7"] = m7

# ---------------------------------------------------------------- M15
m15 = {}
pairs = {"measured": (R_MU, R_TAU), "dressed": (mp.mpf("210.61"), mp.mpf("3576.2"))}
for pname, (rm, rt) in pairs.items():
    k_need = mp.log(rt) / mp.log(rm)
    for power, fname in [(1, "plain"), (2, "squared")]:
        for label, triples in [
                ("increasing", list(combinations(range(13), 3))),
                ("any_order_extra", list(permutations(range(13), 3)))]:
            res = []
            for ne, nm, nt in triples:
                k = Fraction(nt ** power - ne ** power, nm ** power - ne ** power)
                pred = rm ** (mp.mpf(k.numerator) / k.denominator)
                res.append((abs(pred / rt - 1), (ne, nm, nt), str(k), pred))
            res.sort(key=lambda r: (r[0], r[1]))
            m15[f"{pname}_{fname}_{label}"] = {
                "triples": len(triples), "exponent_needed": mp.nstr(k_need, 8),
                "within_1pc": sum(r[0] <= 0.01 for r in res),
                "nearest": [{"n": r[1], "k": r[2], "tau_ratio": mp.nstr(r[3], 8),
                             "miss_percent": float((r[3] / rt - 1) * 100)}
                            for r in res[:4]]}
OUT["M15"] = m15

# ---------------------------------------------------------------- M16
m16 = {}


def Q_of(ms):
    return mp.fsum(ms) / mp.fsum(mp.sqrt(m) for m in ms) ** 2


third2 = mp.mpf(2) / 3
Q = Q_of([ME, MMU, MTAU])
dQ_dtau = mp.diff(lambda t: Q_of([ME, MMU, t]), MTAU)
m16["a"] = {"Q": mp.nstr(Q, 12), "Q_minus_2_3": mp.nstr(Q - third2, 6),
            "Q_error_from_tau_0.09MeV": mp.nstr(abs(dQ_dtau) * mp.mpf("0.09"), 4),
            "holds": bool(abs(Q - third2) <= mp.mpf("1e-5"))}


def roots(delta, r=mp.sqrt(2)):
    return [1 + r * mp.cos(delta + 2 * mp.pi * n / 3) for n in range(3)]


d0 = mp.mpf(2) / 9
v = roots(d0)
order = sorted(range(3), key=lambda n: v[n] ** 2)
ie, im, it = order
Rm = (v[im] / v[ie]) ** 2
Rt = (v[it] / v[ie]) ** 2
m16["b"] = {"roots_over_a_n012": [mp.nstr(x_, 12) for x_ in v],
            "electron_n": ie, "muon_n": im, "tau_n": it,
            "R_mu": mp.nstr(Rm, 12), "R_tau": mp.nstr(Rt, 12),
            "R_mu_minus_206.770": mp.nstr(Rm - mp.mpf("206.770"), 4),
            "R_tau_minus_3477.47": mp.nstr(Rt - mp.mpf("3477.47"), 4),
            "R_mu_percent_from_measured": float((Rm / R_MU - 1) * 100),
            "R_mu_standard_errors_from_measured": float((Rm - R_MU) / SIG_R_MU),
            "R_tau_minus_measured_over_0.18": float((Rt - R_TAU) / mp.mpf("0.18"))}


def lnR(delta):
    w = roots(delta)
    return 2 * mp.log(abs(w[im] / w[ie]))


slope = mp.diff(lnR, d0)
half = mp.mpf("0.0023") / abs(slope)
# exact edges of the window, from the form itself rather than the linear estimate
lo = mp.findroot(lambda d: mp.exp(lnR(d)) - R_MU * (1 - mp.mpf("0.0023")), d0)
hi = mp.findroot(lambda d: mp.exp(lnR(d)) - R_MU * (1 + mp.mpf("0.0023")), d0)
d_exact = mp.findroot(lambda d: mp.exp(lnR(d)) - R_MU, d0)
m16["c"] = {"dlnR_ddelta": mp.nstr(slope, 8),
            "half_width_linear_about_predicted_value": mp.nstr(half, 5),
            "delta_window_about_measured": [mp.nstr(min(lo, hi), 10), mp.nstr(max(lo, hi), 10)],
            "full_width": mp.nstr(abs(hi - lo), 5),
            "half_width": mp.nstr(abs(hi - lo) / 2, 5),
            "delta_that_gives_measured_R_mu": mp.nstr(d_exact, 12),
            "that_minus_2_9": mp.nstr(d_exact - d0, 4),
            "nearer_edge_from_2_9": mp.nstr(min(abs(lo - d0), abs(hi - d0)), 5),
            "farther_edge_from_2_9": mp.nstr(max(abs(lo - d0), abs(hi - d0)), 5)}

L = lambda R: 1 + 3 * ALPHA / (2 * mp.pi) * mp.log(R)
Qd = Q_of([ME, MMU * mp.mpf("1.0186"), MTAU * mp.mpf("1.0284")])
Qd2 = Q_of([ME, MMU * L(R_MU), MTAU * L(MTAU / ME)])
m16["d"] = {"Q_dressing_removed": mp.nstr(Qd, 10), "Q_minus_2_3": mp.nstr(Qd - third2, 6),
            "with_unrounded_factors": mp.nstr(Qd2 - third2, 6),
            "factors_unrounded": [mp.nstr(L(R_MU), 8), mp.nstr(L(MTAU / ME), 8)],
            "holds": bool(abs(Qd - third2) > mp.mpf("5e-4"))}

# (e) symbolic identity for three signed square roots, plus random a, r, delta
s = sp.symbols("v0 v1 v2", real=True)
mean = sum(s) / 3
common = 3 * mean ** 2
rot = sum((x_ - mean) ** 2 for x_ in s)
Qs = sum(x_ ** 2 for x_ in s) / sum(s) ** 2
res_e = sp.simplify(Qs - (common + rot) / (9 * mean ** 2))
res_e2 = sp.factor(sp.together((Qs - sp.Rational(2, 3)) - (rot - common) / (9 * mean ** 2)))
w_ = sp.exp(2 * sp.pi * sp.I / 3)
modes = [sum(s[n] * w_ ** (-k * n) for n in range(3)) / sp.sqrt(3) for k in range(3)]
pars = sp.simplify(sp.expand_complex(sum(m * sp.conjugate(m) for m in modes[1:])) - rot)
rng = np.random.default_rng(12345)
worst = 0.0
for _ in range(1000):
    a_, r_, dl = rng.uniform(.1, 5), rng.uniform(0, 3), rng.uniform(-4, 4)
    vv = a_ * (1 + r_ * np.cos(dl + 2 * np.pi * np.arange(3) / 3))
    q = np.sum(vv ** 2) / np.sum(vv) ** 2
    c_ = 3 * np.mean(vv) ** 2
    rr = np.sum((vv - np.mean(vv)) ** 2)
    worst = max(worst, abs(q - (c_ + rr) / (3 * c_)), abs(q - (1 + r_ ** 2 / 2) / 3))
m16["e"] = {"Q_minus_(common+rotating)/(3 common)": str(res_e),
            "Q_minus_2/3_minus_(rotating-common)/(3 common)": str(res_e2),
            "rotating_Fourier_sum_of_squares_minus_rot": str(pars),
            "random_worst_residual": worst}

a, b = sp.symbols("a b", real=True)
M = sp.Matrix([[a, b, b], [b, a, b], [b, b, a]])
# most general real symmetric matrix invariant under the cyclic permutation
g = sp.symbols("m0:6", real=True)
G = sp.Matrix([[g[0], g[1], g[2]], [g[1], g[3], g[4]], [g[2], g[4], g[5]]])
C = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
sol = sp.solve(list(C * G * C.T - G), g, dict=True)
m16["f"] = {"general_cyclic_symmetric": str(G.subs(sol[0])),
            "eigenvalues_with_multiplicity": {str(k): v_ for k, v_ in M.eigenvals().items()}}
OUT["M16"] = m16

with open(os.path.join(HERE, "second_guard.json"), "w") as fh:
    json.dump(OUT, fh, indent=1, default=str)
print(json.dumps(OUT, indent=1, default=str))
