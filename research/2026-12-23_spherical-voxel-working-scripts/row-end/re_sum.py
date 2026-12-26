"""Reads the numbers in the output folder and says which of the lines Q2079 to Q2097 hold."""
import json

import numpy as np

import re_common as re


def load(name):
    return json.loads((re.OUT / name).read_text())


def half(kind, which, path):
    """yes: half a unit at an end. stands: the units stand still or are of two minds, which is no half unit. none: film run backward twice says +1."""
    names = ["half_%s_%s_%d_48.json" % (kind, which, path), "half_%s_%s_%d.json" % (kind, which, path)]
    d = load(next(n for n in names if (re.OUT / n).exists()))
    if d["standing_unit"] > .1 or d["memory_after_one_repeat"] > .95:
        return "stands"
    return "yes" if d["backward_twice"] < -.99 else "none"


def say(line, holds, text):
    print("%s %-10s %s" % (line, {True: "holds", False: "FAILS"}.get(holds, holds), text))


even = [half("even", str(i), i) for i in range(10)]
say("Q2079", even.count("yes") >= 8, "even contacts: %d of 10 rows have half a unit at an end" % even.count("yes"))
kelvin, loose = [half("flat", "kelvin", i) for i in range(10)], [half("flat", str(i), i) for i in range(10)]
say("Q2080", max(kelvin.count("yes"), loose.count("yes")) <= 3, "flat walls: Kelvin's foam %s, foams without order %s" % (
    {k: kelvin.count(k) for k in ("yes", "stands", "none")}, {k: loose.count(k) for k in ("yes", "stands", "none")}))
short = [(w, i, list(load("short_flat_%s_%d.json" % (w, i))["levels"].values())[-1]) for w, i in [("kelvin", i) for i in range(10)] + [(str(i), i) for i in range(10)]]
print("      exact rows of 13 voxels: second level at most %.3f; third level from %.3f to %.3f" % (max(e[1] for _, _, e in short), min(e[2] for _, _, e in short), max(e[2] for _, _, e in short)))

seam = [r for p in sorted(re.OUT.glob("seam_*.json")) for r in json.loads(p.read_text())]
seam = list({r["row"]: r for r in seam}.values())
plain = np.array([r["rolling"]["kept"]["from the walls"] for r in seam])
turned = max(v for r in seam for kind, ways in (("rolling", ("handed on, v", "handed on, w", "handed on, sum", "handed on, difference")), ("grown together", ("from the walls", "along v to w"))) for v in [r[kind]["kept"][w] for w in ways])
plane = max(v for r in seam if "rolling, in the plane" in r for kind, ways in (("rolling, in the plane", ("handed on, v", "handed on, w")), ("grown together, in the plane", ("from the walls",))) for v in [r[kind]["kept"][w] for w in ways])
say("Q2081", bool(plain.min() >= .2 and turned <= .05 and plane < 1e-20), "%d rows: step plain keeps %.3f to %.3f, %d under 0.2; half-turned at most %.1e, in the plane %.1e" % (len(seam), plain.min(), plain.max(), (plain < .2).sum(), turned, plane))

foams = ["kelvin"] + list(range(10))
light = {w: load("light_%s.json" % w) for w in foams}
main = "step plain, pair half-turned"
rows = [(w, k, light[w]["%s, pairs 1" % k]) for w in foams for k in ("alike", "by area")]
say("Q2082", all(r[main]["fourth"] < .05 and r[main]["next"] - r[main]["fourth"] >= 1 for _, _, r in rows), "fourth level at most %.4f, next at least %.2f; prices %.2f to %.2f" % (
    max(r[main]["fourth"] for _, _, r in rows), min(r[main]["next"] for _, _, r in rows), min(r[main]["price"] for _, _, r in rows), max(r[main]["price"] for _, _, r in rows)))
other = [(r[c]["lowest"], r[c]["in_step"], c, w, k) for w, k, r in rows for c in r if isinstance(r[c], dict) and c != main]
say("Q2083", min(o[0] for o in other) >= .5, "lowest level in the other three cases %.3f (%s, foam %s, %s), of which %.4f is the wave at rest" % (min(other)[0], min(other)[2], min(other)[3], min(other)[4], min(other)[1]))
print("      the largest share at rest among the ones under 0.5: %.4f" % max(o[1] for o in other if o[0] < .5))
key = "without exclusion the vacuum holds from"
over = [r[key] - r[main]["price"] for _, _, r in rows]
say("Q2084", min(over) >= 1.5, "without exclusion the vacuum holds only from %.2f to %.2f steps above the light price" % (min(over), max(over)))

s = load("swap.json")
a = [s["units put together to %d, %s" % (u, t)] for u in (2, 0) for t in ("voxel knows its total only", "voxel keeps its two units apart")]
say("Q2085", all(abs(x[k] - 1) < 1e-12 for x in a[:2] for k in x) and all(x["alike"] < 0 < x["opposite"] for x in a[2:]), "adding: %s; cancelling: %s" % ({k: round(v, 3) for k, v in a[0].items()}, {k: round(v, 3) for k, v in a[2].items()}))
magnet, store = [load("cross_magnet_%d.json" % n) for n in (1, 2)], [load("cross_store_%d.json" % n) for n in (1, 2)]
pays = max(m["two_units_beat_one_from"] for m in magnet) < magnet[0]["a_row_pays_for_itself_from"]
lowest = [int(np.argmin(v)) for m in store for k, v in m.items() if isinstance(v, list)]
say("Q2086", bool(pays and set(lowest) == {0}), "magnet kind: two units from J = %.3f, one from %.3f, a row pays from %.3f; storing kind: units in the middle %s at %d strengths" % (
    max(m["two_units_beat_one_from"] for m in magnet), max(m["one_unit_beats_none_from"] for m in magnet), magnet[0]["a_row_pays_for_itself_from"], sorted(set(lowest)), len(lowest)))

ring = [r for r in load("match_ring.json") if max(r["angle_at_v"], r["angle_at_w"]) < 80]
say("Q2087", all(r["alike"]["same_arrow"] < 0 < r["alike"]["turned_round"] for r in ring), "opposite signs with the same arrow at %d of %d seams" % (sum(r["alike"]["same_arrow"] < 0 for r in ring), len(ring)))
c = [r["same for both"] for r in load("match_count.json") if r["foam"] != "kelvin"]
say("Q2088", all(r["under_0p05"] == 2 and r["at_rest"][2] - r["at_rest"][1] >= 20 for r in c), "two levels under 0.05 steps on %d of %d, the positron from %.1f to %.1f steps up" % (sum(r["under_0p05"] == 2 for r in c), len(c), min(r["at_rest"][2] for r in c), max(r["at_rest"][2] for r in c)))
o = [r["without"] * r["with_third"] for r in load("match_over.json")]
say("Q2089", max(o) < 0, "product of the two signs %.6f to %.6f in %d cases" % (min(o), max(o), len(o)))

six = load("both_six.json")
say("Q2090", max(r["plain"] for r in six) < 1e-9 and min(r["port"] for r in six) > 1 - 1e-9, "plain rule leaves up to %.4f of the sizes; port rule %.6f at least" % (max(r["plain"] for r in six), min(r["port"] for r in six)))
three = load("both_three.json")
with_units, without = [r for r in three if r["units"] and r["J"] > .7], [r for r in three if not r["units"]]
lower = sum(r["port_minus_plain"] < 0 for r in with_units)
say("Q2091", lower == len(with_units) and all(r["port_minus_plain"] > 0 for r in without), "with units the port rule is lower in %d of %d cases, without them higher in %d of %d" % (lower, len(with_units), sum(r["port_minus_plain"] > 0 for r in without), len(without)))
corners = [load("both_corner_%d.json" % i) for i in range(4)]
best = [min(c["units"]["lowest_found"][0], c["units"]["from_port"]) for c in corners]
say("Q2092", all(abs(b - c["units"]["port"]) < 1e-6 and c["units"]["port"] < c["units"]["plain"] for b, c in zip(best, corners)), "port %s, plain %s, lowest found %s" % tuple(
    np.round(x, 3).tolist() for x in ([c["units"]["port"] for c in corners], [c["units"]["plain"] for c in corners], best)))
five = [load("both_five_%d.json" % i)["units"] for i in (1, 2, 3)]
say("Q2093", all(r["port"] < r["plain"] for r in five), "port less plain %s" % [round(r["port"] - r["plain"], 3) for r in five])
pairs = load("rule_pairs.json")["foams"]
by_area = [r for r in pairs if r["by_area"] and r["J"] == 0]
say("Q2094", all(r["port_minus_plain_per_voxel"] < 0 for r in pairs) and all(r["voxels_for_exclusion"] == r["voxels"] for r in by_area), "port less plain from %.4f to %.4f a voxel; for exclusion %d of %d voxels by area and without contacts, %d of %d over all" % (
    min(r["port_minus_plain_per_voxel"] for r in pairs), max(r["port_minus_plain_per_voxel"] for r in pairs), sum(r["voxels_for_exclusion"] for r in by_area), sum(r["voxels"] for r in by_area), sum(r["voxels_for_exclusion"] for r in pairs), sum(r["voxels"] for r in pairs)))
free = [load("rule_free_%s_%s.json" % (w, k)) for w in foams for k in ("alike", "area")]
gain = [r["exclusion_minus_none"] for r in free]
say("Q2095", max(gain) <= -.03, "exclusion lower by %.3f to %.3f steps a voxel, on a finer mesh %.3f to %.3f; without it the vacuum breaks up %.2f to %.2f steps under the light price" % (
    -max(gain), -min(gain), -max(r["on_a_finer_mesh"] for r in free), -min(r["on_a_finer_mesh"] for r in free),
    min(r["price"] - max(r["breaks_up_at_most"], r["breaks_up_at_lowest"]) for r in free), max(r["price"] - max(r["breaks_up_at_most"], r["breaks_up_at_lowest"]) for r in free)))
say("Q2096", all(r["exclusion_other_signs"][0] > r["exclusion_all_plus"] - 1e-9 for r in free), "none lower than all plus; %d of %d searches end on it, the others at least %.3f steps a voxel higher" % (
    sum(x < r["exclusion_all_plus"] + 1e-6 for r in free for x in r["exclusion_other_signs"]), sum(len(r["exclusion_other_signs"]) for r in free), min(x - r["exclusion_all_plus"] for r in free for x in r["exclusion_other_signs"] if x > r["exclusion_all_plus"] + 1e-6)))
say("Q2097", min(r["best_over_port"] for r in pairs) >= 3, "a sign for every two walls gains %.2f to %.2f times as much" % (min(r["best_over_port"] for r in pairs), max(r["best_over_port"] for r in pairs)))
brink = [load("brink_%s_%s.json" % (w, k)) for w in foams for k in ("alike", "area")]
second = {o: [x for r in brink if (r["foam"] == "kelvin") == o for x in r["second_state_at"]] for o in (True, False)}
print("added after: without exclusion the vacuum breaks up at the latest %.2f to %.2f steps under the light price; an electron's second state there: foams without order at least %.2f steps above nought (%d patterns), Kelvin's foam %d of %d patterns with both under 0.2" % (
    min(r["under_the_light_price"] for r in brink), max(r["under_the_light_price"] for r in brink), min(second[False]), len(second[False]), sum(x < .2 for x in second[True]), len(second[True])))
