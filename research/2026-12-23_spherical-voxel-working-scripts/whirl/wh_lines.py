"""The fifteen fixed lines against the figures in out/*.json: each clause by itself. Writes out/lines.json."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
L, F, V, B, Z = load("light"), load("flow"), load("level"), load("floor"), load("freeze")
big, one = L["432 bubbles"], Z["250 bubbles"]
S = "3.5e-29 m"
a, r = F["steps and spin"], F["reach"]
rows = [w for w in Z["all known kinds"]["rows"] if w["tie"] == 1.0]
own = F["own momentum"]
tests = {
    "Q1732": {"one step is the whole whirl at 43 eV": 42.5 < a["least_weight_eV"] < 43.5, "spin held over 1e39 of the Earth's": a["held against the Earth's spin at " + S] > 1e39,
              "3e-16 to 5e-16 m": 3e-16 < a["farthest_apart_needed"] < 5e-16},
    "Q1733": {"30 to 300 kg/m3": 30 < r["most_density"] < 300, "1e-71 to 1e-70 of the noise": 1e-71 < r["share of light's noise at " + S] < 1e-70},
    "Q1734": {"nought to 1e-12": all(v["own_momentum_over_its_parts"] < 1e-12 for v in own["in_numbers"].values()),
              "nought by letters": all(set(v["own_momentum"]) == {"0"} for v in own["by_letters"].values()),
              "shells to 1e-10": all(max(v["shells_miss_the_bodys_own"]) < 1e-10 for v in own["in_numbers"].values())},
    "Q1735": {"drift, turning, swelling under 1e-8": max(big[k] for k in ("drift", "turning", "swelling")) < 1e-8, "slant 0.04 to 0.16": 0.04 < big["slant"] < 0.16,
              "along the cube 0.04 to 0.16": 0.04 < big["along the cube"] < 0.16},
    "Q1736": {"slant 1.4 to 2.9 Planck lengths": 1.4 < L["as large as gravity's own at, Planck lengths"]["slant"] < 2.9,
              "along the cube 1.4 to 2.9": 1.4 < L["as large as gravity's own at, Planck lengths"]["along the cube"] < 2.9,
              "1e-13 to 1e-11 of gravity's": all(1e-13 < v < 1e-11 for v in L["share of gravity's own at 3.5e-29 m"].values()), "swelling nought": big["swelling"] < 1e-8},
    "Q1737": {"under 1e-47 eV": r["most weight of a voxel in eV at " + S] < 1e-47, "a direction is needed": r["one whole step against the whirl then, " + S] > 1},
    "Q1738": {"1e-33 to 1e-31 s": 1e-33 < V["level"][S]["doubling_s"] < 1e-31},
    "Q1739": {"5e-6 to 2e-5": 5e-6 < V["changes"]["difference_platinum_titanium"] < 2e-5, "3e-10 to 2e-9": 3e-10 < V["changes"]["sea_weighs_alike_to"] < 2e-9,
              "1e-9 to 3e-9": 1e-9 < V["changes"]["two_of_them_over_the_whole"] < 3e-9, "1e-5 or better": V["changes"]["lights_noise_weighs_alike_to"] < 1e-5},
    "Q1740": {"even pace nought to 1e-10": big["pace"] < 1e-10, "over (ks)^2 no more than 0.001 anywhere": L["uneven pace"]["most, over (ks)^2"] < 1e-3,
              "under 1e-60 of what is allowed": all(v < 1e-60 for k, v in L["uneven pace"].items() if k.startswith("of what"))},
    "Q1741": {"1e98 to 1e99 times": 1e98 < V["level"][S]["over_the_measured"] < 1e99},
    "Q1742": {"load on the net": all(w["sag_misses"] < 1e-15 * max(w["level"], 10) for w in B["net"]["rows"]), "star at rest": all(w["misses"] < 1e-7 + 1e-14 * w["level"] for w in B["star"]["rows"]),
              "light's bending": all(w["bending_misses"] < 1e-7 + 1e-14 * w["level"] for w in B["star"]["rows"]), "growth": all(w["misses"] < 1e-11 + 1e-14 * w["level"] for w in B["growth"])},
    "Q1743": {"53 to 56 digits": 53 < V["level"]["digits it asks for"] < 56},
    "Q1744": {"3 to 8 Planck lengths": 3 < V["strewn ticks"]["spacing_that_gives_the_measured_level_in_planck_lengths"] < 8,
              "1e11 to 1e12 too small": 1e11 < V["strewn ticks"]["measured level over the leftover at " + S] < 1e12},
    "Q1745": {"halves 0.05 to 0.5": all(0.05 < one["halves, tie 1.0"][k] < 0.5 for k in ("drag_handed_on", "drag_not_handed_on")),
              "plain 0.02 to 0.4": all(0.02 < one["plain"][k] < 0.4 for k in ("drag_handed_on", "drag_not_handed_on")),
              "none under nought": all(v[k] >= 0 for v in one.values() for k in ("drag_handed_on", "drag_not_handed_on"))},
    "Q1746": {"strays 0.12 to 0.22": all(0.12 < w["strays"] < 0.22 for w in rows), "under 0.26": all(w["strays"] < 0.26 for w in rows),
              "springs to 3 in 100": 0.025 < Z["all known kinds"]["melts_at"]["0.3"]["springs_must_cancel_to"] < 0.035, "light alone over 0.30": Z["all known kinds"]["light_alone"] > 0.30},
}
for q, t in tests.items():
    print(q, "HOLDS" if all(t.values()) else "FAILS IN A PART" if any(t.values()) else "FAILS", {k: bool(v) for k, v in t.items()})
json.dump({q: {k: bool(v) for k, v in t.items()} for q, t in tests.items()}, open(os.path.join(HERE, "out", "lines.json"), "w"), indent=1)
