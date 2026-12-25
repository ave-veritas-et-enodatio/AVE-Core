"""The figures of the result note, read from the saved outputs. Every verdict in the note is asserted here."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: json.load(open(os.path.join(HERE, name)))


def power_of_ten(x, digits=1):
    e = math.floor(math.log10(abs(x))); m = round(x / 10 ** e, digits)
    if abs(m) >= 10: m, e = m / 10, e + 1
    return ("$%.*f\\times10^{%d}$" % (digits, m, e))


def values(root):
    v = {}; check = read("check.json"); pairs = read("pairs.json"); P = pairs["pairs"]; hand, tight = pairs["set by hand at 5e-28 m"], pairs["set by hand at 5.5e-31 m"]; push = pairs["the strong push"]; p = check["powers"]
    for where, s in (("outside", "O"), ("everywhere", "E")):
        for n in ("12", "24", "48"): v[s + n] = "%.4f" % p[where]["root mean square miss"][n]; v[s + "MAX" + n] = "%.3f" % p[where]["largest"][n]
        v[s + "POWER"] = "%.2f" % p[where]["power"]; v[s + "SPREAD"] = "%.2f" % p[where]["spread of the power"]; v[s + "PASSED"] = sum(x["draws passed over"] for n, d in ((12, 24), (24, 24), (48, 16)) for x in read("%s_%d_%d.json" % (where, n, d))["each"])
    o, e = p["outside"], p["everywhere"]
    assert -.7 <= o["power"] <= -.3 and o["root mean square miss"]["48"] < .02                    # Q712 holds
    assert -.2 <= e["power"] <= .2 and e["root mean square miss"]["48"] < .02                     # Q713: the power holds, the size does not
    flat, even, three, two = P["no bend"], P["rings that can have their ports up and down in turn, of 4, 8, 10 or 12"], P["a ring of 3 let in"], P["a ring of 2 let in, two voxels joined twice"]; one = "with one third and one third of the other sign and nothing else loose"
    assert flat[one] == even[one] == 0 and even["fewest of each where there are as many of one as of the other"][0] == 2 and three["the plainest of them"][0] == {"turns": [2, 1], "rings": [3]} and two[one] == 2    # Q714 holds
    v["FLAKES"] = even["flakes counted"]; v["FLAT"] = flat["flakes counted"]; v["WITH THREE"] = three[one]; v["COUNTED WITH THREE"] = three["flakes counted"]
    a, b, up, down = hand["in parts of the own scale"], hand["the edge in parts of the own scale"], hand["over an up quark"], hand["over a down quark"]; assert 1e-38 < a < 1e-35 and 1e-25 < b < 1e-23 and 1e11 < up < 1e12 and 1e10 < down < 1e11      # Q715 holds
    v.update({"OWN": power_of_ten(hand["the medium's own scale, eV"]), "UNITS": power_of_ten(hand["units that have passed"]), "UNIT EV": power_of_ten(hand["what a unit may cost more on one side, eV"]), "UNIT": power_of_ten(a), "EDGE EV": power_of_ten(hand["an edge's cost for a step, eV, a pair having two"]), "EDGE": power_of_ten(b), "UP FIELD": power_of_ten(hand["field of 2/3 within a spacing, eV"]), "UP": power_of_ten(up), "DOWN FIELD": power_of_ten(hand["field of 1/3 within a spacing, eV"]), "DOWN": power_of_ten(down), "UP SHARE": power_of_ten(2.16e6 / hand["the medium's own scale, eV"]), "PROTON": power_of_ten(hand["the proton in parts of the own scale"]), "PION": power_of_ten(hand["a pion in parts of the own scale"]), "T UNIT": power_of_ten(tight["in parts of the own scale"]), "T EDGE": power_of_ten(tight["the edge in parts of the own scale"]), "T UP": power_of_ten(tight["over an up quark"])})
    size, sized = hand["that over an up quark"], hand["field of 2/3 within 4.3e-19 m, eV"] / 1e9; assert 300 <= size <= 400; v["SIZED"] = "%.0f" % size; v["SIZED GEV"] = "%.2f" % sized; v["SIZED DOWN"] = "%.0f" % hand["and that over a down quark"]        # Q716 holds
    s, less, more = push["strength at the voxel's scale"], push["one per cent less moves that by"], push["one per cent more moves it by"]; assert .025 <= s <= .035 and all(.15 <= abs(x) <= .35 for x in (less, more)); v["PUSH"] = "%.3f" % s; v["LESS"] = "%.0f" % (-100 * less); v["MORE"] = "%.0f" % (100 * more); f = check["the strong push in first order"]; v["PUSH1"] = "%.3f" % f["strength at the voxel's scale"]; v["SHIFT1"] = "%.0f" % (100 * f["one per cent moves the proton's weight by"])      # Q717 holds
    v["STEPS"] = power_of_ten(hand["steps to a side"])
    soft = max(abs(a - b) for x in check["corners again"] for a, b in zip(x["charges"], x["charges with a window half as soft again"])); assert .004 < soft < .0055
    v["AGAIN"] = power_of_ten(max(x["against the stored charges"] for x in check["corners again"]), 0); assert max(x["against the stored charges"] for x in check["corners again"]) < 1e-6; assert all(x["off the rule"] < 1e-9 for x in check["cones"].values()); v["KNOWN"] = power_of_ten(max(abs(q - 1 / 3) for x in read("known.json") for q in x["charges"]), 0)
    return v


def more_sources(note):
    last = note("2026-12-25_whole-units-give-exact-thirds*_result.md"); return [(last, "a line of one share runs on for ever, or ends where exactly three meet and leave by the odd port"), (last, "By head a layer bent like a quarter of a ball leaves room for that"), ("research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", 'ports map to 1? Like Kirchhoff current law')]
