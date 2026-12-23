"""What holds a wide pattern open: the seven fixed lines W1 to W7 and the reported items R1.
Static only: quadrature, least values and roots of fixed functions, arithmetic, and the singular
values of fixed six-by-six matrices at fixed wave vectors. Nothing is stepped in time.
Usage: wide_tests.py <path to the contact-pattern script folder> <published figures json> <out json>"""
import json, sys
from math import pi, sqrt, log
import numpy as np
from scipy import integrate, optimize, special

cp_dir, pub_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
pub = json.load(open(pub_path))
out = {"published": pub}

# constants (CODATA 2018 values, typed in)
hbar, c, me, alpha, G = 1.054571817e-34, 299792458.0, 9.1093837015e-31, 7.2973525693e-3, 6.67430e-11
MU = 206.7682830
lam = hbar / (me * c); mc2 = me * c * c; lP = sqrt(hbar * G / c**3)
out["constants"] = dict(hbar=hbar, c=c, m_e=me, alpha=alpha, G=G, muon_ratio=MU, lambda_bar_m=lam, mc2_J=mc2, planck_length_m=lP)

# ---------------- W1: the ledger of scaling ----------------
def terms(R):
    f = lambda r: np.exp(-r * r / (2 * R * R))
    fp = lambda r: -(r / R**2) * f(r)
    lap = lambda r: f(r) * (r * r / R**4 - 3 / R**2)
    q = lambda fn: integrate.quad(fn, 0, 40 * R, epsabs=0, epsrel=1e-13, limit=400)[0]
    I1 = 4 * pi * q(lambda r: fp(r)**2 * r * r)
    I0 = 4 * pi * q(lambda r: f(r)**2 * r * r)
    I4 = 4 * pi * q(lambda r: fp(r)**4 * r * r)
    IL = 4 * pi * q(lambda r: lap(r)**2 * r * r)
    tot = 4 * pi * q(lambda r: f(r) * r * r)
    encl = lambda r: 4 * pi * integrate.quad(lambda s: f(s) * s * s, 0, r, epsabs=0, epsrel=1e-13)[0] / tot
    UQ = integrate.quad(lambda r: encl(r)**2 / (r * r), 1e-9 * R, 40 * R, epsabs=0, epsrel=1e-11, limit=400)[0] + 1.0 / (40 * R)
    return {"slope energy": I1, "energy per volume": I0, "fourth-power slope term": I4, "second-slope term": IL,
            "field of a kept charge": UQ, "kept action": sqrt(I1 / I0), "kept count turning in phase": 1.0 / I0}
t1, t2 = terms(1.0), terms(2.0)
want = {"slope energy": 1, "energy per volume": 3, "fourth-power slope term": -1, "second-slope term": -1,
        "field of a kept charge": -1, "kept action": -1, "kept count turning in phase": -3}
w1 = {}
for k in want:
    n = log(t2[k] / t1[k]) / log(2.0)
    w1[k] = {"exponent": n, "expected": want[k], "error": abs(n - want[k])}
out["W1"] = {"rows": w1, "worst_error": max(v["error"] for v in w1.values()), "holds": max(v["error"] for v in w1.values()) < 1e-6}

# ---------------- W2: how small a signal ----------------
def amp(d):
    u_w = 3 * mc2 / (4 * pi * lam**3)
    n_r = 6 / (8 * sqrt(2) * d**3)
    kappa = hbar * c / (16 * sqrt(2) * pi * alpha * d)
    u_fs = n_r * kappa * pi**2 / 2
    return sqrt(u_w / u_fs), u_w, u_fs
d0 = 5e-28
A0, u_w, u_fs0 = amp(d0)
closed = (8 / pi) * sqrt(alpha) * (d0 / lam)**2
out["W2"] = {"d_m": d0, "u_w_J_per_m3": u_w, "u_fs_J_per_m3": u_fs0, "A": A0, "closed_form": closed,
             "relative_difference": abs(A0 - closed) / closed, "holds": bool(A0 < 1e-20 and abs(A0 - closed) / closed < 1e-12)}

# ---------------- W3: the lattice's own correction ----------------
sys.path.insert(0, cp_dir)
from cp_bloch import Cell   # noqa: E402
C = Cell()
dirs = {"cube axis [100]": [1, 0, 0], "face diagonal [110]": [1, 1, 0], "body diagonal [111]": [1, 1, 1], "(2,1,0)": [2, 1, 0], "(3,2,1)": [3, 2, 1]}
rng = np.random.default_rng(11)
for i in range(16):
    dirs["drawn %d" % (i + 1)] = list(rng.normal(size=3))
def beta(n, kd):
    s = np.sort(np.linalg.svd(C.d1(kd * n), compute_uv=False))
    w2 = s[-2:] ** 2                       # the two moving waves; kappa = rho = d = 1
    return [float((1 - x / (32 * kd * kd)) / (kd * kd)) for x in w2], float(s[-3]), [float(x / (kd * kd)) for x in w2]
rows = {}; allb = []; worst_agree = 0.0; worst_still = 0.0; split = 0.0; c2 = []
for name, v in dirs.items():
    n = np.array(v, float); n /= np.linalg.norm(n)
    b2, st2, c2a = beta(n, 0.02); b1, st1, c2b = beta(n, 0.01)
    agree = max(abs(x - y) / max(abs(y), 1e-300) for x, y in zip(b2, b1))
    rows[name] = {"direction": [float(x) for x in n], "beta_at_kd_0.02": b2, "beta_at_kd_0.01": b1, "relative_change_between_the_two": agree}
    allb += b1 + b2; worst_agree = max(worst_agree, agree); worst_still = max(worst_still, st1, st2)
    split = max(split, abs(b1[0] - b1[1])); c2 += c2b
out["W3"] = {"rows": rows, "least_beta": min(allb), "greatest_beta": max(allb), "worst_relative_change_between_k": worst_agree,
             "largest_still_frequency": worst_still, "greatest_difference_of_beta_between_the_two_waves_at_kd_0.01": split,
             "omega2_over_k2_at_kd_0.01_min_max": [min(c2), max(c2)],
             "all_above_zero": bool(min(allb) > 0), "agree_within_5_per_cent": bool(worst_agree < 0.05), "below_100": bool(max(abs(x) for x in allb) < 100)}
out["W3"]["holds"] = bool(out["W3"]["all_above_zero"] and out["W3"]["agree_within_5_per_cent"] and out["W3"]["below_100"])

# ---------------- W4: the balance ----------------
w4 = {}
for q in (1, 2, 3):
    r = optimize.minimize_scalar(lambda R: 1 / R + R**q, bounds=(1e-3, 1e3), method="bounded", options={"xatol": 1e-13})
    Rs = r.x; Es = 1 / Rs + Rs**q
    Rs = optimize.brentq(lambda R: -1 / R**2 + q * R**(q - 1), 1e-3, 1e3, xtol=1e-15); Es2 = 1 / Rs + Rs**q
    second = 2 / Rs**3 + q * (q - 1) * Rs**(q - 2)
    w4[str(q)] = {"R_star": Rs, "E_star": Es2, "least_value_by_search": Es, "R_star_times_E_star": Rs * Es2, "expected": 1 + 1 / q,
                  "error": abs(Rs * Es2 - (1 + 1 / q)), "search_agrees": abs(Es - Es2), "second_slope": second}
grid = np.logspace(-2, 6, 4001); Eroot = np.sqrt(1 / grid**2 + 1)
falls = bool(np.all(np.diff(Eroot) < 0))
T = me**2 * c**3 / (4 * hbar); b_area = 4 * me**3 * c**4 / (27 * hbar**2); B = 81 * me**4 * c**5 / (1024 * pi * hbar**3)
# cross-check the three closed forms against the stationary condition with a = hbar c, E* = m c^2, xi = 1
chk = []
for q, lev, coef in ((1, T, 1.0), (2, b_area, 1.0), (3, B, 4 * pi / 3)):
    Rs = (1 + 1 / q) * lam; a = hbar * c
    bq = a / (q * Rs**(q + 1)) / coef
    chk.append(abs(bq - lev) / lev)
out["W4"] = {"powers": w4, "root_form_falls_everywhere": falls, "T_N_at_xi_1": T, "b_J_per_m2_at_xi_1": b_area, "B_Pa_at_xi_1": B,
             "closed_forms_worst_relative_error": max(chk),
             "holds": bool(max(v["error"] for v in w4.values()) < 1e-8 and falls and all(v["second_slope"] > 0 for v in w4.values()) and max(chk) < 1e-12)}

# ---------------- W5: a kept charge as the brace ----------------
Rpub = pub["electron_size_upper_limit_m"]
w5 = {}
for q, want_fm in ((1, 2.818), (2, 2.113), (3, 1.879)):
    Rq = (1 + 1 / q) * alpha * lam / 2
    w5[str(q)] = {"width_fm": Rq * 1e15, "frozen_fm": want_fm, "difference_fm": abs(Rq * 1e15 - want_fm), "times_the_published_limit": Rq / Rpub}
out["W5"] = {"rows": w5, "published_limit_m": Rpub,
             "holds": bool(all(v["difference_fm"] < 0.001 and v["times_the_published_limit"] > 1000 for v in w5.values()))}

# ---------------- W6: a ladder of kept action ----------------
w6 = {}
for name, p in (("q = 1", 2.0), ("q = 2", 1.5), ("q = 3", 4.0 / 3.0), ("wall at a fixed place", 1.0)):
    n = MU ** p
    between = int(np.ceil(n) - 1) - 1          # whole numbers strictly between 1 and n
    w6[name] = {"n_needed": n, "whole_numbers_between_1_and_n": between, "distance_to_nearest_whole_number": abs(n - round(n))}
out["W6"] = {"rows": w6, "holds": bool(all(v["whole_numbers_between_1_and_n"] > 200 for v in w6.values()))}

# ---------------- W7: no drop by light ----------------
Delta = (MU - 1) * mc2
rate_nat = alpha * Delta / hbar
rate_lim = pub["mu_to_e_gamma_share_upper_limit"] / pub["muon_lifetime_s"]
out["W7"] = {"Delta_J": Delta, "Delta_MeV": Delta / 1.602176634e-13, "natural_rate_per_s": rate_nat, "muon_decay_rate_per_s": 1 / pub["muon_lifetime_s"],
             "limit_on_the_rate_per_s": rate_lim, "ratio": rate_lim / rate_nat, "holds": bool(rate_lim / rate_nat < 1e-20)}

# ---------------- R1: reported ----------------
A_P = amp(lP)[0]
d_one = lam * (pi**2 / (64 * alpha)) ** 0.25
E_g = 1.602176634e-19 / (4 * pi * 8.8541878128e-12 * d0**2); E_w = sqrt(2 * mc2 / (8.8541878128e-12 * lam**3))
F0 = c**4 / (4 * pi * G)
j1 = lambda x: special.spherical_jn(1, x); dj1 = lambda x: special.spherical_jn(1, x, derivative=True)
root_a = optimize.brentq(lambda x: j1(x) + x * dj1(x), 2.0, 3.5, xtol=1e-14)
root_b = optimize.brentq(j1, 4.0, 5.0, xtol=1e-14)
out["R1"] = {
 "a_amplitude_at_the_planck_length": A_P, "a_grain_at_which_the_amplitude_is_one_m": d_one, "a_that_grain_over_lambda_bar": d_one / lam,
 "a_added_field_of_the_pattern_V_per_m": E_w, "a_added_field_of_one_charge_at_one_grain_V_per_m": E_g, "a_added_ratio_of_the_two": E_w / E_g,
 "b_share_outside_own_length": alpha / 2, "b_weight_of_the_field_in_to_one_grain_in_electrons": (alpha / 2) * lam / d0,
 "c_T_N": T, "c_T_over_gravitys_level": T / F0, "c_T_over_mc2_per_lambda_bar": T / (mc2 / lam), "c_b_J_per_m2": b_area, "c_B_Pa": B,
 "c_gravitys_level_N": F0, "c_corpus_yield_density_J_per_m3": mc2 / (8 * pi * lam**3), "c_xi_at_which_B_equals_it": (B / (mc2 / (8 * pi * lam**3))) ** (1 / 3),
 "d_first_root_of_d_dx_x_j1": root_a, "d_first_root_of_j1": root_b,
 "e_rest_rate_per_s": mc2 / hbar, "e_grain_rate_per_s": c / d0, "e_share": d0 / lam,
 "f_voxel_width_at_xi_1_m": sqrt(4 * pi) * lP, "f_in_planck_lengths": sqrt(4 * pi),
}
out["all_hold"] = bool(all(out[k]["holds"] for k in ("W1", "W2", "W3", "W4", "W5", "W6", "W7")))
json.dump(out, open(out_path, "w"), indent=1)
for k in ("W1", "W2", "W3", "W4", "W5", "W6", "W7"):
    print(k, "HOLDS" if out[k]["holds"] else "FAILS")
print("W3 least and greatest beta", out["W3"]["least_beta"], out["W3"]["greatest_beta"], "worst change between k", out["W3"]["worst_relative_change_between_k"])
