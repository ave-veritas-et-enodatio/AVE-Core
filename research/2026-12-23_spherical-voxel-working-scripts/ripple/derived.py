"""Arithmetic on the saved outputs: the ripple's own waves at the electron's rest rate, their pull on the electron and its magnet, what stiffness would hide them, the electric push against its thresholds.
Usage: derived.py <folder with the saved outputs>"""
import json, sys, numpy as np
from scipy.integrate import quad
d = sys.argv[1]; J = lambda n: json.load(open(f"{d}/{n}.json")); W = {(r["m"], r["side"]): r for r in J("waves_read")}; f = J("size_fit"); rest = J("waves_rest"); ex = J("extra_18"); L = f["dial"]["coarsest grain 5e-28 m"]["log"]; me = 510.99895; r = dict(log_at_the_electron=L)
a, b = W[(0.025, 30)], W[(0.0125, 32)]; la, lb = np.log(1 / .025), np.log(1 / .0125)
def carry(ya, yb):                                                  # 1 - (rate over twice) squared = p / (log + s)
    ua, ub = 1 - ya ** 2, 1 - yb ** 2; s = (ub * lb - ua * la) / (ua - ub); p = ua * (la + s); return float(np.sqrt(1 - p / (L + s)))
r["strength_wave_over_twice"] = dict(own_pattern=carry(a["strength_one_pattern"], b["strength_one_pattern"]), all_contacts=carry(a["strength_all"], b["strength_all"])); chk = W[(0.05, 28)]
def carry_to(ya, yb, l): ua, ub = 1 - ya ** 2, 1 - yb ** 2; s = (ub * lb - ua * la) / (ua - ub); p = ua * (la + s); return float(np.sqrt(1 - p / (l + s)))
r["check_carried_back_to_0.05_and_0.1"] = [[carry_to(a[k], b[k], np.log(1 / m)), W[(m, s)][k]] for m, s in ((.05, 28), (.1, 22)) for k in ("strength_one_pattern", "strength_all")]
z0 = np.mean([a["Z_times_pi2_minus_log"], b["Z_times_pi2_minus_log"]]); Z = (L + z0) / np.pi ** 2; r["stiffness_per_label"] = float(Z); g1, g2 = np.sqrt(2 / Z), np.sqrt(1 / Z); r["pull"] = dict(one_label=float(g1), two_labels=float(g2))
S = lambda q: quad(lambda z: (1 - z) ** 2 * (1 + z) / ((1 - z) ** 2 + z * q * q), 0, 1)[0]; P = lambda q: -quad(lambda z: (1 - z) ** 3 / ((1 - z) ** 2 + z * q * q), 0, 1)[0]
r["direction_wave_over_rest_rate"] = {}
for nm, y in (("own_pattern", (a["direction_one"], b["direction_one"])), ("all_contacts", (np.mean(a["direction_all"]), np.mean(b["direction_all"])))):
    h = np.mean([y[0] ** 2 * a["Z"], y[1] ** 2 * b["Z"]]); q = float(np.sqrt(h / Z)); r["direction_wave_over_rest_rate"][nm] = [q, q * me]
rs = 2 * r["strength_wave_over_twice"]["all_contacts"]; rd = r["direction_wave_over_rest_rate"]["all_contacts"][0]; r["strength_wave_keV"] = [2 * me * v for v in r["strength_wave_over_twice"].values()]
r["magnet_shift"] = {k: dict(strength=float(g * g / 8 / np.pi ** 2 * S(rs)), three_directions=float(3 * g * g / 8 / np.pi ** 2 * P(rd))) for k, g in (("one_label", g1), ("two_labels", g2))}
gb = np.sqrt(4 * np.pi * 1.63e-34); r["stars_bound_on_pull"] = float(gb)
r["only_more_stiffness"] = dict(pull_for_a_part_in_1e12=float(np.sqrt(1e-12 * 8 * np.pi ** 2 / 1.5)), its_wave_then_eV=float(rs * me * 1e3 * np.sqrt(1e-12 * 8 * np.pi ** 2 / 1.5) / g2))
v = 246.22; mh = 125.2; gm = me * 1e-6 / v; r["mainstream"] = dict(pull=float(gm), strength_wave_over_rest_rate=mh / (me * 1e-6), stiffness_over_the_seas=float((g2 / gm) ** 2), magnet_shift=float(gm ** 2 / 8 / np.pi ** 2 * S(mh / (me * 1e-6))))
th = dict(levels=1 / ex["levels"]["even"][-1], clean_levels=1 / ex["levels"]["even"][1], own_flow=1 / ex["own_flow"]["even"][-1], charge_widens=1 / max(x[-1] for x in ex["charge_widens"].values()), charge_narrows=1 / max(x[0] for x in ex["charge_narrows"].values()), one_way_widens=1 / max(x[1] for x in ex["one_way"].values())); r["thresholds"] = th; u = rest["push"]; r["push_too_weak_by"] = dict(same_voxel=th["levels"] / u["same_voxel_in_hops"], next_voxel=th["own_flow"] / (u["next_voxel_in_hops"] / 2))
w = rest["law"]["contacts, all four ports alike"]; r["law_falls_by"] = {k: [w[x][k] / w[y][k] for x, y in (("0.1", "0.05"), ("0.05", "0.025"), ("0.025", "0.0125"))] for k in ("worst_up", "worst_down")}; r["law_at_the_electron"] = {k: w["0.0125"][k] / 0.0125 * f["dial"]["coarsest grain 5e-28 m"]["rest_rate_in_hops"] for k in ("worst_up", "worst_down")}
json.dump(r, open(f"{d}/derived.json", "w"), indent=1, default=float); print(json.dumps(r, indent=0, default=float))
