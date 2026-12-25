"""Which pushes fade and which grow from the grain out to the electron: arithmetic on published strengths, with one-loop steps.
Line Q543. Energies in GeV. Writes push.json in the current folder."""
import json, math

HC = 1.973269804e-16                                        # Planck's constant over 2 pi times light's speed, in GeV m
SPACING = 5e-28                                             # m, the spacing used through this lane
grain, electron, z = HC / SPACING, 0.51099895e-3, 91.1876
top, bottom, charm = 172.8, 4.18, 1.27
ALPHA = 137.035999

# Buttazzo and others, arXiv:1307.3536: strengths at the Planck energy, and the one-loop numbers of the known vacuum
planck = 1.220890e19
g1, g2, g3 = 0.6154, 0.5055, 0.4873
STEP = {"one": -41 / 10, "weak": 19 / 6, "color": 7.}       # positive where the push grows on the way out


def walk(inverse, step, start, end):
    """One over the strength at a lower energy; a push with a positive step grows on the way out."""
    return inverse - step / (2 * math.pi) * math.log(start / end)


one, weak, color = (walk(4 * math.pi / g ** 2, STEP[k], planck, grain) for g, k in ((g1, "one"), (g2, "weak"), (g3, "color")))
charge = weak + 5 / 3 * one
out = {"energy of the grain": grain, "one over the strength at the grain": {"charge": charge, "weak": weak, "color": color}}
out["charge fades by, per cent"] = 100 * (1 - charge / ALPHA)
at_z = {k: walk(v, STEP[k], grain, z) for k, v in (("one", one), ("weak", weak), ("color", color))}
out["check: one over the strength at the Z's energy, charge, weak, color; published about 127.9, 29.6, 8.5"] = [
    at_z["weak"] + 5 / 3 * at_z["one"], at_z["weak"], at_z["color"]]

rows, v, start = [], color, grain
for end, step in ((top, 7.), (bottom, 23 / 3), (charm, 25 / 3), (0, 9.)):
    hold = start * math.exp(-2 * math.pi * v / step)        # where one over the strength would reach nought with this step
    if hold > end:
        out["color takes hold at, GeV and m"] = [hold, HC / hold]
        break
    v = walk(v, step, start, end)
    rows.append({"energy": end, "strength": 1 / v})
    start = end
out["color on the way"] = rows
out["color grows by, up to the point where its strength is one"] = color
hold = grain * math.exp(-2 * math.pi * weak / STEP["weak"])
out["the weak push would take hold at, GeV and m"] = [hold, HC / hold]

# what a push that grows would need, to take hold at the electron's own rate
far = math.log(grain / electron)
out["powers of e from the grain to the electron"] = far
out["strength at the grain that takes hold at the electron, by its step"] = {str(b): 2 * math.pi / (b * far) for b in (19 / 6, 7, 9, 11)}
out["how much the electron's rate moves for one per cent in that strength, per cent"] = 100 * (math.exp(far * .01) - 1)
out["the same for one per cent in the spacing, per cent"] = 1.

# for the picture: strength against distance. Charge between the Z and the electron as a straight line in one over its strength;
# the weak push only out to where its carriers' own weight stops it, 80.4 GeV
def curve(start, end, value, points=25):
    return [[HC / e, 1 / value(e)] for e in (start * (end / start) ** (i / (points - 1)) for i in range(points))]


at_charge = at_z["weak"] + 5 / 3 * at_z["one"]
colors = [(grain, color)] + [(r["energy"], 1 / r["strength"]) for r in rows]
out["curves, distance in m and strength"] = {
    "charge": curve(grain, z, lambda e: walk(weak, STEP["weak"], grain, e) + 5 / 3 * walk(one, STEP["one"], grain, e))
    + curve(z, electron, lambda e: at_charge + (ALPHA - at_charge) * math.log(z / e) / math.log(z / electron)),
    "weak": curve(grain, 80.4, lambda e: walk(weak, STEP["weak"], grain, e)),
    "color": [p for (a, v), b, step in zip(colors, (top, bottom, charm, None), (7., 23 / 3, 25 / 3, 9.))
              for p in curve(a, b or a * math.exp(-2 * math.pi * (v - 1) / step), lambda e: walk(v, step, a, e))]}
json.dump(out, open("push.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if not k.startswith("curves")}, indent=1))
