"""Static arithmetic for the ring step. Usage: ring_tests.py <out json>
Identities, arithmetic, roots of fixed functions, ranks of two small fixed matrices.
No time stepping, no relaxation. About a second."""
import sys, json, math
import numpy as np
from scipy.optimize import brentq
hbar = 1.054571817e-34; c = 299792458.0; me = 9.1093837015e-31; alpha = 7.2973525693e-3
e = 1.602176634e-19; eps0 = 8.8541878128e-12; mu0 = 1.0 / (eps0 * c * c); h = 2 * math.pi * hbar
lam = hbar / (me * c); mc2 = me * c * c; d = 5e-28; keV = 1e3 * e
out = {}
# G1
kappa = hbar * c / (16 * math.sqrt(2) * math.pi * alpha * d); rho = math.sqrt(2) * hbar * d / (math.pi * alpha * c)
act = math.sqrt(kappa * rho) / hbar; RK = h / e**2; Z = 4 * math.pi * alpha * hbar / e**2; PhiE = h / e
g1 = dict(sqrt_kappa_rho_over_hbar=act, one_over_4pi_alpha=1 / (4 * math.pi * alpha), h_over_e2=RK, Z=Z,
          Z_over_2alpha_RK_minus_1=Z / (2 * alpha * RK) - 1, h_over_e=PhiE, c2_check=32 * kappa * d * d / rho / c**2 - 1)
g1["hold"] = bool(abs(act - 10.905) < 1e-3 and abs(act * 4 * math.pi * alpha - 1) < 1e-12 and abs(RK - 25812.807) < 1e-3
                  and abs(g1["Z_over_2alpha_RK_minus_1"]) < 1e-12 and abs(Z - 376.730) < 1e-3 and abs(PhiE - 4.1357e-15) < 1e-19)
out["G1"] = g1
# G2  thin ring, units Phi^2/mu0 = 1
p, q = 2, 3
def Ethin(R, a): return p * p / (2 * R * (math.log(8 * R / a) - 2)) + q * q * R / (a * a)
expo = math.log(Ethin(2.0, 0.2) / Ethin(1.0, 0.1)) / math.log(2.0)
xs = np.exp(np.linspace(math.log(0.01), math.log(0.5), 50)); Es = [Ethin(1.0, x) for x in xs]
falls = bool(all(Es[i + 1] < Es[i] for i in range(len(Es) - 1)))
dE = lambda x: p * p / (2 * (math.log(8 / x) - 2) ** 2 * x) - 2 * q * q / x**3
xstat = brentq(dE, 0.5, 1.0)
xstat32 = brentq(lambda x: 9 / (2 * (math.log(8 / x) - 2) ** 2 * x) - 2 * 4 / x**3, 0.3, 1.0)
out["G2"] = dict(exponent=expo, falls_every_step=falls, stationary_a_over_R=xstat, stationary_for_3_2=xstat32,
                 E_at_0p01=Es[0], E_at_0p5=Es[-1], hold=bool(abs(expo + 1) < 1e-9 and falls and abs(xstat - 0.82) < 0.02))
# G3
j1root = brentq(lambda x: math.sin(x) / x**2 - math.cos(x) / x, 4.0, 5.0)
units = {"h/e": (h / e) ** 2 / mu0, "h/2e": (h / (2 * e)) ** 2 / mu0, "electric": e * e / eps0}
Rs = {k: j1root * p * q * v / mc2 / lam for k, v in units.items()}
frm = {"h/e": j1root * 6 * math.pi / alpha, "h/2e": j1root * 6 * math.pi / alpha / 4, "electric": j1root * 6 * 4 * math.pi * alpha}
lim = 2.8e-19
g3 = dict(j1_root=j1root, coefficient=j1root * 6, Rs_in_lambda_bar=Rs, by_formula=frm, Rs_metres={k: v * lam for k, v in Rs.items()},
          over_limit={k: v * lam / lim for k, v in Rs.items()}, ratio_first_to_third=Rs["h/e"] / Rs["electric"], one_over_4alpha2=1 / (4 * alpha**2))
g3["hold"] = bool(abs(Rs["h/e"] / 11607 - 1) < 5e-3 and abs(Rs["h/2e"] / 2902 - 1) < 5e-3 and abs(Rs["electric"] / 2.47 - 1) < 5e-3
                  and all(abs(Rs[k] / frm[k] - 1) < 1e-9 for k in Rs) and abs(g3["ratio_first_to_third"] * 4 * alpha**2 - 1) < 1e-9
                  and all(v > 1000 for v in g3["over_limit"].values()))
out["G3"] = g3
# G4
g4 = {}; ok4 = True
for name, f in (("h/e", 1.0), ("h/2e", 0.5)):
    K = math.pi / (2 * alpha) * f * f            # R Lambda in lambda-bar
    amax = K / (3 * (math.log(24) - 2)); amin = d / lam
    rows = []
    for a in np.exp(np.linspace(math.log(amin), math.log(amax), 21)):
        R = brentq(lambda R: R * (math.log(8 * R / a) - 2) - K, a * math.e**2 / 8 * (1 + 1e-12), 1e9)
        L = math.log(8 * R / a) - 2; m = math.pi / alpha * R * f / L
        rows.append(dict(a_lambda_bar=float(a), R_lambda_bar=R, Lambda=L, moment_bohr=m, a_over_R=float(a / R)))
    mn = min(r["moment_bohr"] for r in rows); ok4 = ok4 and mn > 5
    g4[name] = dict(K=K, least_moment=mn, greatest_moment=max(r["moment_bohr"] for r in rows), thinnest=rows[0], fattest=rows[-1], rows=rows)
g4["measured"] = 1.00116; g4["hold"] = bool(ok4); out["G4"] = g4
# G5
small = [(a, b) for a in (1, 2, 3) for b in (1, 2, 3) if a * b < 6]
laws = {"q=1": 0.5, "q=2": 2 / 3, "q=3": 0.75, "wall": 1.0}
light = {k: 6.0 ** (-v) for k, v in laws.items()}
big = max(a * b for a in range(1, 11) for b in range(1, 11)) / 6.0
target = 206.7682830
need = {k: 6 * target ** (1 / v) for k, v in laws.items()}
g5 = dict(smaller_product=small, count=len(small), lightest=light, largest_ratio_up_to_10=big, product_needed_for_muon=need)
g5["hold"] = bool(len(small) == 6 and abs(light["q=1"] - 0.408) < 1e-3 and abs(light["q=2"] - 0.303) < 1e-3 and abs(light["q=3"] - 0.261) < 1e-3
                  and abs(light["wall"] - 0.167) < 1e-3 and big < 17 and big < target)
out["G5"] = g5
# G6
xi = dict(Rs); spin = 0.5
g6 = dict(xi_flux=xi, xi_spin=spin, spin_over_flux={k: spin / v for k, v in xi.items()})
g6["hold"] = bool(spin / xi["h/e"] < 1e-3 and spin / xi["h/2e"] < 1e-3 and 0.1 < xi["electric"] / spin < 10)
out["G6"] = g6
# G7
def betti1(tris):
    V = sorted({v for t in tris for v in t}); vi = {v: i for i, v in enumerate(V)}
    E = sorted({tuple(sorted((t[i], t[j]))) for t in tris for i, j in ((0, 1), (0, 2), (1, 2))}); ei = {x: i for i, x in enumerate(E)}
    d1 = np.zeros((len(V), len(E))); d2 = np.zeros((len(E), len(tris)))
    for k, (a, b) in enumerate(E): d1[vi[a], k] = -1; d1[vi[b], k] = 1
    for k, t in enumerate(tris):
        t = tuple(sorted(t))
        d2[ei[(t[1], t[2])], k] += 1; d2[ei[(t[0], t[2])], k] -= 1; d2[ei[(t[0], t[1])], k] += 1
    r1 = int(np.linalg.matrix_rank(d1)); r2 = int(np.linalg.matrix_rank(d2))
    return dict(V=len(V), E=len(E), F=len(tris), rank_d1=r1, rank_d2=r2, loops=len(E) - r1 - r2, euler=len(V) - len(E) + len(tris),
                d1d2_zero=bool(np.abs(d1 @ d2).max() == 0))
octa = [(a, b, cc) for a in (0, 1) for b in (2, 3) for cc in (4, 5)]
tor = []
for i in range(3):
    for j in range(3):
        v = lambda a, b: 3 * (a % 3) + (b % 3)
        tor.append((v(i, j), v(i + 1, j), v(i + 1, j + 1))); tor.append((v(i, j), v(i + 1, j + 1), v(i, j + 1)))
sph = betti1(octa); trs = betti1(tor)
w = {k: v * lam / d for k, v in Rs.items()}
out["G7"] = dict(sphere=sph, torus=trs, pierced_voxel_weight_in_electrons=w,
                 hold=bool(sph["loops"] == 0 and trs["loops"] == 2 and sph["d1d2_zero"] and trs["d1d2_zero"] and all(v > 1e10 for v in w.values())))
# G8
ES = me**2 * c**3 / (e * hbar); uS = eps0 * ES**2 / 2; uS_id = mc2 / (8 * math.pi * alpha * lam**3)
n_r = 6 / (8 * math.sqrt(2) * d**3); ufs = n_r * kappa * math.pi**2 / 2
amp = math.sqrt(uS / ufs); ampf = math.sqrt(32 / (3 * math.pi**2)) * (d / lam) ** 2
grain1 = (3 * math.pi**2 / 32) ** 0.25
g8 = dict(E_S=ES, u_S=uS, identity_minus_1=uS / uS_id - 1, u_fs=ufs, amplitude=amp, amplitude_formula=ampf, grain_for_one_in_lambda_bar=grain1,
          corpus_yield_field=math.sqrt(alpha) * ES, corpus_yield_amplitude=math.sqrt(alpha) * amp, pair_over_grain_energy=2 * mc2 / (hbar * c / d),
          two_d_over_lambda=2 * d / lam, grain_energy_in_electrons=hbar * c / d / mc2)
g8["hold"] = bool(abs(g8["identity_minus_1"]) < 1e-8 and abs(uS / 7.75e24 - 1) < 5e-3 and abs(amp / ampf - 1) < 1e-9 and amp < 1e-29
                  and abs(grain1 - 0.98) < 0.01 and g8["corpus_yield_amplitude"] < amp and abs(g8["pair_over_grain_energy"] / g8["two_d_over_lambda"] - 1) < 1e-12
                  and g8["pair_over_grain_energy"] < 1e-14)
out["G8"] = g8
# G9
ratio = math.pi * lam**2 / ((8 * math.pi / 3) * (alpha * lam) ** 2); k1 = 0.8**0.25 * math.sqrt(alpha); k2 = 0.008**0.25 * math.sqrt(alpha)
ray = lambda kl: (10 * math.pi / 3) * kl**4 / ((8 * math.pi / 3) * alpha**2)
g9 = dict(short_wave_ratio=ratio, three_over_8alpha2=3 / (8 * alpha**2), k_lambda_equal=k1, energy_equal_keV=k1 * mc2 / keV, check_equal=ray(k1),
          k_lambda_hundredth=k2, energy_hundredth_keV=k2 * mc2 / keV, check_hundredth=ray(k2), thomson_m2=(8 * math.pi / 3) * (alpha * lam) ** 2,
          long_wave_ratio_at={str(E): ray(E * keV / mc2) for E in (2.5e-3, 10.0, 41.3, 60.0, 100.0)})
g9["hold"] = bool(abs(ratio / 7042 - 1) < 1e-3 and abs(ratio / g9["three_over_8alpha2"] - 1) < 1e-12 and abs(g9["energy_equal_keV"] - 41.3) < 0.5
                  and abs(g9["check_equal"] - 1) < 1e-12 and abs(g9["energy_hundredth_keV"] - 13.1) < 0.5 and abs(g9["check_hundredth"] - 0.01) < 1e-12)
out["G9"] = g9
# R1
r1 = {}
r1["a_mirror_over_thomson"] = {k: 3 / (8 * alpha**2) * v * v for k, v in Rs.items()}
T = lambda x: me**2 * c**3 / (4 * x * hbar); b = lambda x: 4 * me**3 * c**4 / (27 * x * x * hbar**2); B = lambda x: 81 * me**4 * c**5 / (1024 * math.pi * x**3 * hbar**3)
r1["b_pull_levels"] = {k: dict(T_newton=T(v), b_J_per_m2=b(v), B_pascal=B(v), widths_lambda_bar=[2 * v, 1.5 * v, 4 * v / 3]) for k, v in Rs.items()}
r1["c_wall_thickness_over_lambda_bar"] = (c / (mc2 / hbar)) / lam
r1["d_moment_of_one_charge_with_hbar_over_2"] = (e / (2 * me)) * (hbar / 2) / (e * hbar / (2 * me))
out["R1"] = r1
out["all_hold"] = bool(all(out[k]["hold"] for k in ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9")))
json.dump(out, open(sys.argv[1], "w"), indent=1)
for k in ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9"): print(k, "HOLD" if out[k]["hold"] else "FAIL")
print("all", out["all_hold"])
