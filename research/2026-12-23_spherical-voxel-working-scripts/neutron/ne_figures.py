"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: ne_figures.py <repository root>"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def values(root):
    s, c = load("sums"), load("check")
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    # Q792
    spin = s["spin"]
    assert spin["2"] == ["0", "1"] and spin["4"] == ["0", "1", "2"] and s["a half is possible"] == list(range(1, 22, 2)) and "1/2" in spin["3"]
    n = s["nuclei"]
    assert n["deuteron"]["halves with electrons inside"] == 3 and n["nitrogen-14"]["halves with electrons inside"] == 21 and s["threading changes odd or even"] == 0
    assert all(v["allowed"] == (v["neutrons"] % 2 == 0) and v["allowed so"] for v in n.values())
    # Q793
    box, three = s["box"], s["with an antineutrino"]
    assert 1.5 < box["moment in nuclear units"] < 1.7 and 900 < s["free electron in nuclear units"] / 1.913 < 1100
    assert round(three["least"], 1) == -2.2 and round(three["most"], 1) == 3.0 and three["least"] < -1.913 < three["most"]
    # Q794
    w = s["weight"]
    assert round(box["energy"]) == 480 and round(w["loop"]) == 235 and max(s["pull"].values()) < 4 and round(w["neutron over proton and electron"], 3) == .782
    assert round(w["loop: one part in"], -1) == 300 and round(w["wave: one part in"], -1) == 610
    # Q795
    h = s["hydrogen"]
    assert round(h["inside 2S"] * 1e16) == 7 and all(70 < h[k] < 120 for k in ("2S MHz, time times depth", "2S MHz, matched")) and h["off by, 0.833 against 0.8409 MHz"] < .01 and h["share that could hide"] < 1e-3
    # Q796
    l = s["layout"]
    assert round(l["electron in the very middle"], 2) == .71 and round(l["spread needed"], 2) == .91
    # Q797
    q = s["squares"]
    assert q["thirds"] == "1/3" and q["proton with an electron"] == "-1" and q["whole loops"]["(1, 1, -1) to (1, 0, -1)"] == "1" and q["trading"] == "1/3"
    # Q798
    good = [x for x in s["swaps"] if x["neutron"]]
    assert len(good) == 4 and all(x["lepton charge"] == "0" and x["charge kept"] and x["ends kept"] for x in good) and s["label and strand give the same"]
    assert not any(x["neutron"] for x in s["swaps"] if x["end"] == 3) and [1, 0, -1] in s["three loops with charge 0"] and s["three charged loops with charge 0"] == 0
    m = s["magnets"]
    assert abs(m["loops +,+,- to +,0,-"] + .6) < 1e-12 and round(m["measured"], 3) == -.685 and round(m["thirds"], 3) == -.667
    # Q799
    d = s["decay"]
    assert round(d["over"], 3) == .782 and round(d["recoil keV"], 2) == .75
    # second ways
    assert c["what one swap leads to"] == {"all": 3, "a neutron and a neutrino": 2} and c["label swap over strand swap, left halves"][0] < 1e-9
    deep = 480 * .01 / h["2S MHz, time times depth"] * 1e3
    return {
        "SPIN TWO": "0 or 1", "MU BOX": f(box["moment in nuclear units"]), "MU FREE": "{:,.0f}".format(s["free electron in nuclear units"]), "MU ONE": f(s["proton and electron only"]["1"]),
        "MU LEAST": f(three["least"]), "MU MOST": f(three["most"]), "MU PAIR": f(three["pair 1"]), "ENERGY": f(box["energy"], 0), "LOOP": f(w["loop"], 0), "TIMES": f(box["energy"] / .51099895, 0),
        "PULL FROM": f(min(s["pull"].values()), 1), "PULL TO": f(max(s["pull"].values()), 1), "PART LOOP": f(w["loop: one part in"], 0), "PART WAVE": f(w["wave: one part in"], 0),
        "HALF PROTON": f(box["energy"] / 938.272, 2), "HOLDS": f(h["just holds an electron at MeV"], 0),
        "IN 1S": "$5.3\\times10^{-15}$", "IN 2S": "$6.7\\times10^{-16}$", "SHIFT PLAIN": f(h["2S MHz, time times depth"], 0), "SHIFT DEEP": f(h["2S MHz, matched"], 0), "SHIFT SECOND": f(c["2S MHz, 480"], 0),
        "SIZE MHZ": f(h["proton's size MHz"], 3), "SIZE OFF": f(h["off by, 0.833 against 0.8409 MHz"], 4), "MOST KEV": f(deep, 0),
        "LAYOUT DOT": "+" + f(l["electron in the very middle"]), "LAYOUT BALL": "+" + f(l["electron spread in the ball"]), "SPREAD": f(l["spread needed"], 3), "SPREAD ENERGY": f(l["energy at that spread"], 0),
        "LOOPS MAGNET": f(m["loops +,+,- to +,0,-"]), "LOOPS OTHER": f(m["loops +,0,0 to +,0,-"], 1), "THIRDS MAGNET": f(m["thirds"], 3), "MEASURED MAGNET": f(m["measured"], 3),
        "ALONE": f(d["electron alone MeV"], 4), "RECOIL": f(d["recoil keV"]), "MEAN": f(d["shared: mean"]), "BELOW HALF": f(100 * d["shared: below half"], 0), "NEAR TOP": f(1e6 * d["shared: within 1 per cent of the top"], 0),
        "APART": f(s["squeezing electrons onto protons"]["electrons apart fm"], 0), "TONNES": f(s["squeezing electrons onto protons"]["grams per cm3"] / 1e6, 0),
    }


def more_sources(note):
    living = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
    return [
        ("manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/neutron-identification.md", "length premise is not established"),
        (note("2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"), "A pair with no net pole has no half unit"),
        (living, "*Light reads the part in step, the strong push the turning"),
    ]


if __name__ == "__main__":
    for k, v in values(sys.argv[1]).items():
        print("%-16s %s" % (k, v))
    print("every verdict on Q792 to Q799 holds")
