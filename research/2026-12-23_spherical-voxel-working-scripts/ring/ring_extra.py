"""Added after the nine lines were worked; not tests. Usage: ring_extra.py <ring_tests.json> <out json>"""
import sys, json, math
o = json.load(open(sys.argv[1]))
c = 299792458.0; me = 9.1093837015e-31; alpha = 7.2973525693e-3; e = 1.602176634e-19; eps0 = 8.8541878128e-12
h = 6.62607015e-34; hbar_exact = h / (2 * math.pi); hbar_typed = 1.054571817e-34; mu0 = 1 / (eps0 * c * c)
x = {}
x["hbar_typed_over_exact_minus_1"] = hbar_typed / hbar_exact - 1
def ratio(hb): return ((2 * math.pi * hb / e) ** 2 / mu0) / (e * e / eps0) * 4 * alpha**2 - 1
x["G3_ratio_minus_1_with_typed_hbar"] = ratio(hbar_typed); x["G3_ratio_minus_1_with_hbar_from_h"] = ratio(hbar_exact)
x["alpha_from_constants_minus_1_typed"] = e * e / (4 * math.pi * eps0 * hbar_typed * c) / alpha - 1
x["alpha_from_constants_minus_1_from_h"] = e * e / (4 * math.pi * eps0 * hbar_exact * c) / alpha - 1
lam = hbar_exact / (me * c); mc2 = me * c * c; keV = 1e3 * e; d = 5e-28; lP = 1.616255e-35
x["bohr_magneton_over_e_c_lambda_half_minus_1"] = (e * hbar_exact / (2 * me)) / (e * c * lam / 2) - 1
x["weisskopf_share_at_grain"] = 3 * alpha / (2 * math.pi) * math.log(lam / d); x["weisskopf_share_at_planck"] = 3 * alpha / (2 * math.pi) * math.log(lam / lP)
def kn(xx):
    L = math.log(1 + 2 * xx)
    return 0.75 * ((1 + xx) / xx**3 * (2 * xx * (1 + xx) / (1 + 2 * xx) - L) + L / (2 * xx) - (1 + 3 * xx) / (1 + 2 * xx) ** 2)
ray = lambda kl, R=1.0: (10 * math.pi / 3) * kl**4 * R**6 / ((8 * math.pi / 3) * alpha**2)
rows = []
for E in (10.0, 41.3, 60.0, 100.0):
    xx = E * keV / mc2; rows.append(dict(keV=E, k_lambda=xx, mirror_over_thomson=ray(xx), measured_law_over_thomson=kn(xx), mirror_over_measured_law=ray(xx) / kn(xx)))
x["mirror_ball_of_radius_lambda_bar"] = rows; x["kn_at_511_keV"] = kn(1.0); x["kn_small_x_check"] = kn(1e-3)
Re = o["G3"]["Rs_in_lambda_bar"]["electric"]
x["electric_ring_as_mirror_equal_keV"] = (0.8 * alpha**2) ** 0.25 / Re**1.5 * mc2 / keV
x["rest_rate_per_s"] = mc2 / hbar_exact; x["schwinger_exponent_at_corpus_yield_field"] = math.pi / math.sqrt(alpha)
x["suppression_at_corpus_yield_field"] = math.exp(-math.pi / math.sqrt(alpha))
g4 = o["G4"]
x["moment_ratio_to_measured"] = {k: g4[k]["least_moment"] / 1.00116 for k in ("h/e", "h/2e")}
json.dump(x, open(sys.argv[2], "w"), indent=1)
for k, v in x.items(): print(k, v)
