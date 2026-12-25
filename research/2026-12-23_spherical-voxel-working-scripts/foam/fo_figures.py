"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: fo_figures.py"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
LOOSE = ("Weaire-Phelan", "random 1", "random 2", "random 3", "cubes, shaken")      # foams whose voxels and corners all are of one kind
ORDER = (("Kelvin", "Kelvin's"), ("Weaire-Phelan", "Weaire and Phelan's"), ("random", "random, three of them"), ("cubes, shaken", "cubes, shaken by a twentieth"), ("squashed balls, fcc", "squashed balls, fcc"),
         ("squashed balls, hcp", "squashed balls, hcp"), ("cubes", "cubes, stacked"))


def power(v, d=1):
    e = math.floor(math.log10(abs(v)) + 1e-12)
    m = round(v / 10 ** e, d)
    if m >= 10:
        m, e = m / 10, e + 1
    return "$%.*f\\times10^{%d}$" % (d, m, e)


def prices():
    """The price of a stray third per layer, for every tube."""
    out = []
    for n in (3, 6, 9, 12):
        for t in load("tubes_seams_%d" % n):
            p = t["ln root per layer"]
            assert t["voxels a layer"] == n and abs(p["1"] - p["2"]) < 1e-9 and t["last change"] < 1e-8 and t["groups a voxel"] == 12
            out.append((n, p["0"] - p["1"], t["vectors"], p["0"] / n))
    return out


def values(root):
    c, k, ph = load("cells"), load("check"), load("phases")
    # Q1500
    three_four = lambda r: list(r["voxels at a seam"]) == ["3"] and list(r["voxels at a corner"]) == ["4"]
    assert all(three_four(c[n]) for n in LOOSE + ("Kelvin",)) and all(r["Euler"] == 0 for r in c.values())
    for n in ("squashed balls, fcc", "squashed balls, hcp"):
        assert list(c[n]["voxels at a seam"]) == ["3"] and list(c[n]["voxels at a corner"]) == ["4", "6"] and c[n]["windows of a voxel"] == 12
    assert list(c["cubes"]["voxels at a seam"]) == ["4"] and list(c["cubes"]["voxels at a corner"]) == ["8"] and c["cubes"]["windows of a voxel"] == 6
    many = [c["random %d" % i]["windows of a voxel"] for i in (1, 2, 3)]
    assert c["Kelvin"]["windows of a voxel"] == 14 and c["Weaire-Phelan"]["windows of a voxel"] == 13.5 and all(15 <= m <= 16 for m in many)
    # Q1501
    alone = lambda r, what: (r["marks"][what]["free numbers"], r["marks"][what]["counts in"])
    seam3 = [n for n, r in c.items() if list(r["voxels at a seam"]) == ["3"]]
    assert len(seam3) == 10 and all(alone(c[n], "seams") == (0, [3]) and alone(c[n], "windows") == (0, [2]) for n in seam3)
    # Q1502
    assert all(alone(c[n], "corners") == (0, [4]) for n in LOOSE) and alone(c["Kelvin"], "corners") == (3, []) and c["Kelvin"]["every corner has one of each kind"] and c["Kelvin"]["kinds of voxel by far ends"] == 4
    assert all(int(s) % 2 == 0 for s in c["Kelvin"]["sides of a window"]) and all(any(int(s) % 2 for s in c[n]["sides of a window"]) and c[n]["kinds of voxel by far ends"] == 1 for n in LOOSE)
    # Q1503
    assert all(c[n]["voxels a third can reach"] == c[n]["voxels"] for n in LOOSE + ("Kelvin",))
    # Q1504
    price = prices()
    six, twelve = [p for n, p, *_ in price if n == 6], [p for n, p, *_ in price if n == 12]
    falls = min(six) / max(twelve), max(six) / min(twelve)
    assert falls[0] >= 10 and max(twelve) < .01
    # Q1505
    tubes, by = k["partners from the tubes"], k["averages"]
    ratio = [tubes[n]["fit"]["ratio"] for n in ("8", "10", "12")]
    assert all(1.2 <= r <= 1.8 for r in ratio) and abs(by["costs of one more of one kind and one less of another, least one as 1"][2] - 1.5) < 1e-9
    assert [round(x, 9) + 0. for x in by["how the other three kinds answer the push of one"]] == [0, .5, .5]
    straight = tubes["8"]["direct"]["ratio"], tubes["12"]["direct"]["ratio"]
    assert straight[0] > 1.8 and 1.2 < straight[1] < 1.8         # the line's figures hang on the square form, and the note has to say so
    # Q1506
    both = "seams, corners keep count too"
    assert all(alone(c[n], both) == (1, []) and c[n]["marks"][both]["3 and -2 add to nought on every seam"] for n in LOOSE) and alone(c["Kelvin"], both) == (2, [3])
    lights = {n: c[n]["lights with ends and sides"] for n in LOOSE + ("Kelvin",)}
    assert all(lights[n]["rules that stop being independent"] == (2 if n == "Kelvin" else 1) and lights[n]["how fast they part, least over directions"] > .02 for n in lights)
    # Q1507
    assert c["Kelvin"]["share of seams with all three phases"] == .5 and all(set(r["seams with all three phases at a corner"]) == {"0", "2"} and r["most in one throw"] <= .5 for r in k["phases thrown at random"].values())
    # Q1508
    ways = k["shortest closed ways of seams"]
    assert all(list(c[n]["seams at a corner"]) == ["4"] for n in LOOSE + ("Kelvin",)) and set(ways["Kelvin"]) == {"4", "6"} and set(ways["Weaire-Phelan"]) == {"5", "6"} and set(k["shortest closed ways of the four-port net itself"]) == {"6"}
    # Q1509
    star = lambda n: [[round(n * x) for x in line] for line in ((1, -1 / n), (0, 0))]
    good = 0
    for n, r in ph.items():
        if n == "one family":
            continue
        e = r["phases on seams"]
        assert e["free numbers"] == 2 and e["counts in"] == [] and e["the same at every place, worst"] < 1e-9
        assert all(abs(e["pushes"][i][j] - (2 if i == j else -1) / 3) < 1e-5 for i in range(3) for j in range(3))
        good += 1
    assert good == 9
    # Q1510
    for n in LOOSE:
        e = ph[n]["phases on corners"]
        assert e["free numbers"] == 3 and e["counts in"] == [] and all(abs(e["pushes"][i][j] - (3 if i == j else -1) / 4) < 1e-5 for i in range(4) for j in range(4))
    e = ph["Kelvin"]["phases on corners"]
    assert e["free numbers"] == 6 and e["differences between kinds the same at every place, worst"] < 1e-9
    # Q1511 and Q1512
    for n in LOOSE:
        e, g = ph[n]["phases on sides, ends without"], ph[n]["phases on sides, labels on ends"]
        assert e["free numbers"] == 3 and e["counts in"] == [] and e["free numbers that no end carries"] == 2 and e["free numbers that no side carries"] == 0
        assert g["free numbers"] == 4 and g["counts in"] == [] and g["free numbers that no end carries"] == 2 and g["free numbers that no side carries"] == 1
    fam = ph["one family"]
    assert fam["lists agree"] and fam["patterns on five places"] == fam["members with opposites"] == 32
    # second ways
    boxes = k["boxes counted out in full"]
    assert len(boxes) == 5 and all(a == b for a, b in boxes.values()) and len(k["ranks"]) == 44
    # tables
    def row(key, name):
        rs = [c["random %d" % i] for i in (1, 2, 3)] if key == "random" else [c[key]]
        f = lambda g: " to ".join(dict.fromkeys(g))
        w = f(["%.4g" % min(r["windows of a voxel"] for r in rs), "%.3g" % max(r["windows of a voxel"] for r in rs)]) if len(rs) > 1 else "%.4g" % rs[0]["windows of a voxel"]
        assert len({json.dumps(r["marks"]["seams"]) for r in rs}) == 1
        def says(what):
            free, counts = alone(rs[0], what)
            said = (["%d free number%s" % (free, "" if free == 1 else "s")] if free else []) + ["a count in %s" % {2: "twos", 3: "threes", 4: "fours"}[d] for d in sorted(set(counts))]
            return " and ".join(said)
        return "| %s | %s | %s | %s | %s | %s | %s |" % (name, w, " or ".join(rs[0]["voxels at a seam"]), " or ".join(rs[0]["voxels at a corner"]), says("windows"), says("seams"), says("corners"))
    nets = {n: c[n + "-port net, swollen"] for n in ("four", "three")}
    big = {n: list(nets[n]["windows by size, as many and their share of all wall"].items()) for n in nets}
    assert big["four"][0][1][0] == 4 and big["four"][0][0].endswith("6 sides") and big["three"][0][1][0] == 3 and big["three"][0][0].endswith("8 sides")
    price_rows = "\n".join("| %d | %s | %s |" % (n, "$(%d,%d)$ and $(%d,%d)$" % (*v[0], *v[1]), "%.4f" % p if p > 1e-3 else power(p)) for n, p, v, _ in price)
    f = lambda x, d=2: "%.*f" % (d, x)
    fits = "\n".join("| %s | %s | %s | %s |" % (n, *((f(t["direct"]["kinds that share a square window"], 3), " and ".join(dict.fromkeys(f(x, 3) for x in t["direct"]["the other two"])), f(t["direct"]["ratio"])) if t["direct"] else ("", "", "")), ) + " %s |" % f(t["fit"]["ratio"]) for n, t in tubes.items())
    return {
        "FOAMS": "\n".join(row(*x) for x in ORDER), "PRICES": price_rows, "FALLS": "%.0f to %.0f" % (math.floor(falls[0]), math.ceil(falls[1])), "PRICE SIX": "%.4f and %.4f" % tuple(sorted(six, reverse=True)), "PRICE TWELVE": " and ".join(power(p) for p in sorted(twelve, reverse=True)),
        "DISORDER": f(min(s for n, p, v, s in price if n == 12), 3), "FITS": fits, "RATIOS": "%s, %s and %s" % tuple(f(r) for r in ratio), "STRAIGHT": "%s and %s" % tuple(f(r) for r in straight),
        "SLOPES": "%s to %s" % tuple(f(g([lights[n]["how fast they part, least over directions"] for n in LOOSE])) for g in (min, max)),
        "BIG FOUR": "%.0f" % (100 * big["four"][0][1][1]), "BIG THREE": "%.0f" % (100 * big["three"][0][1][1]), "WINDOWS FOUR": "%.0f" % nets["four"]["windows of a voxel"], "WINDOWS THREE": "%.0f" % nets["three"]["windows of a voxel"],
        "SEAMS A VOXEL": "%d" % (3 * c["Kelvin"]["seams"] / c["Kelvin"]["voxels"]), "CORNERS A VOXEL": "%d" % (4 * c["Kelvin"]["corners"] / c["Kelvin"]["voxels"]),
        "BOXES": ", ".join("{:,}".format(a) for a, _ in boxes.values()), "RANKS": len(k["ranks"]), "MOST THROWN": "%.0f" % (100 * max(r["most in one throw"] for r in k["phases thrown at random"].values())),
        "REACH": power(1e-15 / 3.5e-29, 0),
    }


if __name__ == "__main__":
    for key, v in values(None).items():
        print("%-14s %s" % (key, v))
    print("every verdict on Q1500 to Q1512 holds")
