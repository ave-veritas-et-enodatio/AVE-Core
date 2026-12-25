"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: ap_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name)))


def values(root):
    s, n, m, l, p, c, a = (load(k + ".json") for k in ("sum", "nets", "measured", "list", "price", "check", "after"))
    near = lambda x, y, d=1e-9: abs(x - y) < d
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    ten = lambda x, d=1: "$%.*f\\times10^{%d}$" % (d, x / 10 ** math.floor(math.log10(x)), math.floor(math.log10(x)))
    # Q754
    assert s["largest difference, whole fractions"] < 1e-12 and s["from and to, GeV/c"] == [1e-6, 1e4] and near(s["reach of the cloud, m"] / 2.46e-18, 1, .005) and s["on the point and in all"] == {"neutrino": ["-1/2", "1/2", "0"], "electron": ["-1/2", "-1/2", "-1"], "up quark": ["1/6", "1/2", "2/3"], "down quark": ["1/6", "-1/2", "-1/3"]} and max(c["Q754"].values()) < 1e-9
    # Q755
    u = n["uneven nets, 15 voxels a side"]; big = c["Q755, uneven nets, 41 voxels a side: volts of a half into each net over those of a whole into the first; all round, least, most"]
    assert all(n["%d contacts" % k]["largest miss from the law, units of what was fed in"] < .01 for k in (20, 30)) and all(abs(x["all of the cloud less one"]) < 1e-12 and x["sources in place of the second net's feed, largest difference in volts"] < 1e-12 for x in u.values()) and near(big["15 to 16 contacts"][0], 1, 1e-4)
    # Q756
    q = m["Q756"]; assert q["asymmetries"] == 14 and .36 <= q["by the count, least and most"][0] and q["by the count, least and most"][1] <= .40 and abs(q["measured less count, in errors"]) < 2 and c["Q756"]["in the ratio"] < 1e-9
    r = q["unlike over like, from the measured mean and one error each way"]
    # Q757
    h = m["Q757"]; assert 6.5 <= h["by the count, least and most"][0] and h["by the count, least and most"][1] <= 7.1 and abs(h["measured over count"][0] - 1) < .03 and round(h["whole thirds on points"][0], 1) == 3.8 and c["Q757"]["largest difference from the standard theory's own rates"] < .01
    # Q758
    v = m["Q758"]["all experiments"]; got, err = v["on the neutrino's point, units: from the weights"]; ways = [v[k][0] for k in ("on the neutrino's point, units: from the weights", "from the muon's life, light's strength far out", "and light's strength up close")]
    assert round(got, 2) == .52 and err <= .03 and all(abs(w - .5) < 2 * err for w in ways) and near(c["Q758"]["on the point, units"], ways[1], 1e-6)
    # Q759
    assert l["Q759 holds"] and l["in the list and not known"] == [] and l["states without a twist"] == c["Q759"]["states without a twist"] == 10 and c["Q759"]["two alike"] == {"at rest": 0, "once round": 3} and c["Q759"]["an end and a hole"] == {"at rest": 1, "once round": 3}
    # Q760
    z = p["Q760"]; dens = z["electrons per fm^3 and per m^3 where their last level reaches a pion's weight"]; assert p["Q760 holds"] and near(c["Q760"]["density where pions come in, per fm^3"] / dens[0], 1, 1e-3)
    # Q761
    t = p["Q761"]; assert p["Q761 holds"] and near(c["Q761"]["along, share"], t["coat's share of the W's, by the count"], 1e-9)
    # Q762
    w = p["Q762"]; second = c["Q762"]; assert p["Q762 holds"] and round(w["sum"]) == 112 and 4e13 < second["scale, GeV"] < 6e13
    # added after
    one = a["the right half of one finds on the left half of another, or the other way round"]; found, off = one["measured, of a unit"]; assert abs(found - one["by the count"]) < off and one["a whole unit is out by, errors"] > 50
    tie = a["what really runs over the ties near the end, units: by formula, and on nets"]; assert all(near(x, y, 1e-3) for x, y in tie.values()) and near(tie["right half"][0] - tie["left half of an electron"][0], .5)
    push = a["push of each half on itself at 5e-28 m, over a unit's with light's strength there"]
    return {"REACH": ten(s["reach of the cloud, m"], 2), "HALF IN": ten(s["half of the cloud within, in reaches and m"][1]), "NINE TENTHS": ten(s["nine tenths within, m"]), "VOXELS": ten(s["voxels across one reach at 5e-28 m"]), "FASTER": "{:,.0f}".format(round(s["how much faster the cloud is"], -3)), "TRIED": str(s["momenta tried"]),
            "MISS 20": f(100 * n["20 contacts"]["largest miss from the law, units of what was fed in"], 1), "MISS 30": f(100 * n["30 contacts"]["largest miss from the law, units of what was fed in"], 1), "NEAR": f(big["0 to 0.5 contacts"][0]), "OUT": f(big["15 to 16 contacts"][0], 5),
            "R": f(r[0], 3), "R ERR": f((r[2] - r[1]) / 2, 3), "R COUNT": f(q["by the count at the mean lean"], 3), "LEAN": f(q["mean lean, measured"][0], 3), "LEAN ERR": f(q["mean lean, measured"][1], 3), "LEAN COUNT": f(q["by the count, same weights"], 3), "R LOW": f(q["by the count, least and most"][0]), "R HIGH": f(q["by the count, least and most"][1]),
            "HAD": f(h["mean, measured"][0]), "HAD ERR": f(h["mean, measured"][1]), "HAD COUNT": f(h["by the count, same weights"]), "HAD LOW": f(h["by the count, least and most"][0], 1), "HAD HIGH": f(h["by the count, least and most"][1], 1), "HAD BARE": f(h["whole thirds on points"][0]), "HAD SCATTER": f(h["scatter, for 6 to spare"], 1),
            "NU": f(got, 3), "NU ERR": f(err, 3), "NU LOW": f(min(ways)), "NU HIGH": f(max(ways)), "FOUND": f(found), "OFF": f(off), "FOUND COUNT": f(one["by the count"]), "SIGMAS": f(one["a whole unit is out by, errors"], 0),
            "PION": f(z["a pion over an electron"], 0), "W": "{:,.0f}".format(round(z["a W over an electron"], -3)), "DENSITY": ten(dens[1]), "NUCLEUS": f(100 * z["over the density of nucleons in a nucleus, 0.16 per fm^3"], 0), "PEV": f(z["energy of an antineutrino that lifts the twist off an electron at rest and leaves a W, PeV"], 1),
            "TOP": f(t["coat's share of the W's, by the count"], 3), "LABEL": f(w["each hand's label"], 1), "STRANDS": f(w["the strands, two thirds of their own"], 1), "SUM": f(w["sum"], 1), "SCALE": ten(w["scale, GeV"]), "NARROW": ten(w["reach of the right half's cloud, m"]), "TIMES": ten(w["left half's over right half's"]),
            "SUM 2": f(second["sum"], 1), "SCALE 2": ten(second["scale, GeV"]), "TIE LEFT": f(tie["left half of an electron"][0]), "TIE RIGHT": "+" + f(tie["right half"][0]), "PUSH": f(push["left over right"], 1), "MELT": ten(a["the coat melts at, kelvin"]), "POINT": f(s["reach of the cloud, m"] / 2.8e-19, 0)}


def more_sources(note):
    return [(note("2026-12-25_line-ends-without-a-twist*_result.md"), "For that while it is a twisted thing with two ends on the neutral and no label."),
            (note("2026-12-25_three-strands-on-every-contact*_result.md"), "The other 93 has to come from something that is stiff to all three strands together"),
            (note("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"), "Do the electron's two halves sit on the two sides of the boundary?")]


if __name__ == "__main__":
    print(json.dumps(values(sys.argv[1]), indent=1, ensure_ascii=False))
