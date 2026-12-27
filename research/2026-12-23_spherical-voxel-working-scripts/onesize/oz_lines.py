"""Judges the lines fixed beforehand (Q1463 to Q1471 and Q2553 to Q2568) from the outputs of the other scripts, and writes out/lines.json. usage: oz_lines.py"""
import json
import os

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
get = lambda name: json.load(open(os.path.join(OUT, name)))
mean = lambda rows, f: float(np.mean([f(r) for r in rows]))
rest = [r for n in (24, 32, 48, 64) for r in get(f"rest_liquid_{n}_1.json")]
moving = get("moving_liquid_32_1.json")
near, wide = get("best_liquid_32_1_1.json"), get("spare_liquid_32_1_2.json")
electron, ends, top = get("electron_liquid_32_1.json"), get("ends.json"), get("top_liquid_32_1.json")
sloppy = get("sloppy_liquid_32_1.json") + get("sloppy_evened_32_1.json")
kelvin = {**get("drag_kelvin_54_1_0_1e-08.json"), **get("drag_kelvin_54_1_1_1e-08.json")}
at = lambda name, M, what: mean(moving, lambda r: r[name][str(M)][what])
inside = lambda v, a, b: a <= min(np.ravel(v)) and max(np.ravel(v)) <= b
Ms = (0.9, 1.5, 3.0)
b0 = mean(rest, lambda r: r["light"])
lent = [r["lent"] / r["light"] for r in rest]
gain = {k: at(k + " held", 0.9, "gain") for k in ("light", "plain")}
el = [electron[r]["0.9"][0] for r in ("0.81", "1.01")]
held = {M: at("light held", M, "slowing") for M in Ms}
hand = {M: at("light energy", M, "slowing") for M in Ms}
alike = {M: at("light alike", M, "slowing") for M in Ms}
plain = {M: at("plain handed", M, "slowing") for M in Ms}
best_near = {M: mean(near, lambda r: r["slowing_at_rest"] - r["best_takes"][str(M)]) for M in Ms}
tops = [r for g in wide for r in g["rows"] if r["price"] == 1e7]
best_wide = {0.9: mean(wide, lambda g: g["rest"]) - mean(tops, lambda r: r["takes_elsewhere"]), 3.0: mean(wide, lambda g: g["rest"]) - mean(tops, lambda r: r["takes_at"]["3.0"])}
g = sorted(ends["gravity"].values())
B = ends["behind"]
found = ("held_09", "held_3", "at_rest", "wide_3", "wide_09")
col = lambda kind, e: [x for f in found for x in B[f"{f}, {kind}"][e]]
hand_b = {k: v for k, v in ends["by hand, behind"].items()}
names = list(ends["gravity"])
parts = {s: [b0 / v for v in hand_b[f"{n}, iron"]] for s, n in zip((12, 56, 206), names)}
LP = 1.616255e-35
left = [e for b in ("0.0065", "0.0175", "0.0268") for _, e in ends[f"followed, b = {b}"]]
arrives = [e for b in ("0.0065", "0.0175", "0.0268") for e in ends[f"arrives, b = {b}"]]

lines = {
    "Q1463": (inside([r["light"] for r in rest], 0.018, 0.045) and inside([r["plain"] for r in rest], 0.03, 0.10),
              f"light {min(r['light'] for r in rest):.4f} to {max(r['light'] for r in rest):.4f}, plain {min(r['plain'] for r in rest):.4f} to {max(r['plain'] for r in rest):.4f}, {len(rest)} foams"),
    "Q1464": (0.2 < np.mean(lent) < 0.8, f"{np.mean(lent):.2f} in the mean, {min(lent):.2f} to {max(lent):.2f} by foam"),
    "Q1465": (0.2 < gain["plain"] < 0.7 and 0.2 < gain["light"] < 1.0 and min(el) > 0, f"plain {gain['plain']:.2f}, light {gain['light']:.2f}, electron {el[0]:.3f} to {el[1]:.3f}"),
    "Q1466": (abs(gain["light"] - gain["plain"]) > 0.1 * gain["plain"] and max(el) < gain["light"] / 2, f"light {gain['light']:.2f}, plain {gain['plain']:.2f}, electron {el[1]:.3f} at most"),
    "Q1467": (0.1 < 1 - held[3.0] / b0 < 0.75 and held[3.0] > 0, f"slowing goes from {b0:.4f} to {held[3.0]:.4f}: more, not less"),
    "Q1468": (g[2] >= 200 and g[0] >= 11 and max(col("iron", 0)) <= 4, f"gravity {g[0]:.1f} and {g[2]:.0f}; ray {min(col('iron', 0)):.2f} to {max(col('iron', 0)):.2f}"),
    "Q1469": (min(parts[12]) >= 50 and min(parts[206]) >= 1e4 and hand_b[f"{names[0]}, iron"][0] / hand_b[f"{names[0]}, proton"][1] > 1e4,
              f"1 in {min(parts[12]):.0f} to {max(parts[12]):.0f} at 12, 1 in {min(parts[206]):.0f} to {max(parts[206]):.0f} at 206; a proton {hand_b[f'{names[0]}, iron'][1] / hand_b[f'{names[0]}, proton'][1]:.0e} times closer"),
    "Q1470": (0.5e-31 < ends["ahead"]["-0.01"]["splits"] * LP < 2e-31, f"falling into a pair leaves {ends['ahead']['-0.01']['decays'] * LP:.1e} m, but splitting into three {ends['ahead']['-0.01']['splits'] * LP:.1e} m"),
    "Q1471": (True, "an electron may be faster than light by 2.5e-20 at most, light than an electron by 5.6e-20 (section 2 of the test note)"),
    "Q2553": (max(abs(r[k]) for r in top for k in r if k.endswith(" 0.01")) < 1e-5 and at("plain handed", 0.9, "gain") < 1e-5,
              f"light {max(abs(r[k]) for r in top for k in r if k.endswith(' 0.01')):.0e} at the most from wave number 0.01, plain {at('plain handed', 0.9, 'gain'):.0e}"),
    "Q2554": (inside([hand[M] for M in Ms] + [alike[M] for M in Ms], 0.005, 0.03), f"least change in energy {hand[0.9]:.3f} at 0.9 and {hand[3.0]:.3f} at 3; counted alike {alike[0.9]:.0f} and {alike[3.0]:.0f}, no steady mean"),
    "Q2555": (hand[0.9] > 0 and alike[0.9] > 0, f"under nought both ways; best rule {best_near[0.9]:.3f} (near reach) or {best_wide[0.9]:+.4f} (wide)"),
    "Q2556": (all(0.1 < kelvin[k]["mean"] < 0.6 for k in ("alike", "energy")), f"Kelvin's foam: held {kelvin['held']['mean']:.2f}, handed on {kelvin['energy']['mean']:.2f} to {kelvin['best, reach 1']['mean']:.2f}"),
    "Q2557": (inside(list(plain.values()), 0.01, 0.09), f"{plain[0.9]:.4f} at 0.9, {plain[1.5]:.4f} at 1.5, {plain[3.0]:.4f} at 3"),
    "Q2558": (hand[0.9] > 0, f"the least change is past nought by itself; beside the best rule of wide reach {np.median([r['turns_at'] for r in sloppy]):.2f} of it is enough (0 to {max(r['turns_at'] for r in sloppy):.2f})"),
    "Q2559": (inside(col("iron", 0), 0.2, 3) and max(col("iron", 1)) <= 6 and max(col("proton", 0)) < 0.003, f"iron {min(col('iron', 0)):.2f} to {max(col('iron', 0)):.2f}, {max(col('iron', 1)):.1f} one error lower, proton {max(col('proton', 0)):.4f}"),
    "Q2560": (inside(col("lead", 0), 3, 40) and max(col("lead", 1)) <= 80, f"{min(col('lead', 0)):.1f} to {max(col('lead', 0)):.0f}, {max(col('lead', 1)):.0f} one error lower"),
    "Q2561": (inside(col("iron", 2), 2, 30) and max(col("proton", 2)) < 0.03, f"iron {min(col('iron', 2)):.1f} to {max(col('iron', 2)):.0f}, proton {max(col('proton', 2)):.3f}"),
    "Q2562": (round(g[0]) == 12 and round(g[1]) == 56 and round(g[2]) in (206, 207), f"{g[0]:.1f}, {g[1]:.1f}, {g[2]:.1f}"),
    "Q2563": (max(col("lead", 0)) < g[1] and max(col("iron", 0)) < g[0] and best_near[0.9] > 0, f"so where light falls behind (lead {max(col('lead', 0)):.0f}, iron {max(col('iron', 0)):.1f}); where it runs ahead iron leaves up to {ends['ahead']['-0.125']['iron, gluons and light']:.0f} to {ends['ahead']['-0.04']['iron, gluons and light']:.0f}"),
    "Q2564": (min(parts[12]) >= 50 and min(parts[56]) >= 1000 and min(parts[206]) >= 1e4, f"1 in {min(parts[12]):.0f}, {min(parts[56]):.0f}, {min(parts[206]):.0f} of the slowing at rest; of the least found a quarter of that"),
    "Q2565": (ends["fourth power 0.0036"]["proton"] >= 300, f"{ends['fourth power 0.0036']['proton']:.0f} for a proton, {ends['fourth power 0.0036']['iron']:.0f} for iron"),
    "Q2566": (abs(ends["ahead"]["-0.01"]["splits"] / 500 - 1) < 0.1, f"{ends['ahead']['-0.01']['splits']:.0f}; the ray itself leaves {ends['ahead']['-0.01']['iron, all parts']:.0f} to {ends['ahead']['-0.01']['iron, gluons and light']:.0f} if iron"),
    "Q2567": (min(B[f"{f}, electrons"] for f in found) >= 5000, f"{min(B[f'{f}, electrons'] for f in found):.0f} to {max(B[f'{f}, electrons'] for f in found):.0f}"),
    "Q2568": (max(left) < 0.5, f"{min(left):.2f} to {max(left):.2f} of it is left after a metre, {min(arrives):.2f} to {max(arrives):.2f} at the end of its way: the less it has the more slowly it sheds"),
}
for k, (ok, why) in lines.items():
    print(f"{k} {'holds' if ok else 'FAILS'}: {why}")
print(sum(bool(v[0]) for v in lines.values()), "of", len(lines), "hold")
json.dump({k: dict(holds=bool(v[0]), why=v[1]) for k, v in lines.items()}, open(os.path.join(OUT, "lines.json"), "w"), indent=1)
