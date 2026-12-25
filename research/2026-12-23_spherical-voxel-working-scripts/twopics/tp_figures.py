"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: tp_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def values(root):
    loops, sums, fold, click, chain, check = (load(k) for k in ("loops", "sums", "fold", "click", "chain", "check"))
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    # Q779
    whole = sums["whole charges"]
    assert whole["3"]["sums"] == [-3, -1, 1, 3] and not sums["ever both"]
    assert all(v["half_a_unit"] == (int(n) % 2 == 1) and v["nought"] == (int(n) % 2 == 0) for n, v in whole.items())
    # Q780
    w, out = sums["widths"], sums["how far out"]
    assert abs(w["thirds"]["prime"] - 5.0) < .1 and abs(w["thirds"]["eta"] - .63) < .01 and abs(w["whole"]["prime"] - 23) < .5 and abs(w["whole"]["eta"] - 1.4) < .05
    assert abs(w["measured"]["prime"] - 4.3) < .05 and abs(w["measured"]["eta"] - .52) < .01
    assert out["whole"]["prime"] > 3 and max(out["thirds"].values()) < 1.5                                     # the rule fixed in the test note
    # Q781
    most = max(loops["largest factor, same current"], loops["largest factor, same flux"]); assert most < 3
    assert max(loops["fold"].values()) < 3 and min(loops["fold"].values()) > 1 and round(loops["asked"]["each"]) == 612
    assert [round(abs(x), 6) for x in loops["linking"]] == [1, 1]
    # Q782: the first figure fails, the rest holds
    assert loops["changes of sign"] == 0 and loops["least coupling"][1] > 0
    assert abs(loops["right angles"]["coupling"]) < 1e-12 and sums["loose"] == {str(n): max(0, n - 3) for n in range(2, 8)}
    near = [x for x in loops["wider"] if x["away"] <= .6]; assert all(len(x["zero"]) == 1 for x in near)
    # Q783
    m = sums["magnets"]
    assert m["plane"] < 1e-12 and abs(m["ratio"] + 2 / 3) < 1e-9 and round(m["measured"], 3) == -.685 and round(m["third"]) == 336 and round(m["whole"]) == 560 and round(m["three together"], 1) == 1.8
    # Q784
    assert fold["drawn"]["tied"] == fold["drawn"]["tried"] == 60 and [fold["frame"][str(n)] for n in range(1, 8)] == [-1, 1, -1, 1, -1, 1, -1]
    # Q785
    r = fold["round"]; one, three = r["1"]["edges"], r["3"]["edges"]
    assert round(one[-1], 2) == 1.86 and [round(x, 2) for x in three] == [2.15, 3.86] and not fold["round, ever two odd ones at once"] and not fold["straight, three loops steady"] and fold["agree"]
    strip = fold["strip holds both from"]; assert 1.0 < strip < 1.3
    # Q786
    p = sums["passes"]; assert [p[str(n)] for n in range(7)] == [0, 120, 240, 0, 120, 240, 0]
    c = sums["fold with charges"]; assert [c[str(k)]["sum"] for k in range(4)] == [-1, 0, 1, 2] and c["1"]["spin"] == "whole" and c["2"]["spin"] == "half"
    assert {x for v in c.values() for x in v["passes"]} == {"-1/3", "2/3"}
    # Q787
    s = sums["shut"]; assert round(s["asked"]) == 150 and round(s["per_radius"], 1) == 8.0 and round(s["diameter"]) == 16
    # Q788, Q789
    assert all(v["light"] == "1/" + n and all(abs(x - 1 / int(n)) < 1e-12 for x in v["sets"]) for n, v in sums["strands"].items())
    one_each = sums["one on each phase"]; assert abs(one_each[0] - 1) < 1e-12 and max(one_each[1:]) < 1e-12
    a = sums["arrows"]; assert abs(a["4"]["share"] + 1 / 3) < 1e-12 and abs(a["4"]["seen"] - 120) < 1e-6 and a["4"]["room"] == 2 and all(abs(a[n]["seen"] - 120) > 5 for n in ("3", "5", "6"))
    # Q790
    for v in click.values():
        assert v["ways"] == 65536 and not v["a third left behind"] and all(x[1] % 3 == 0 for x in v["here"])
    turns, pointer = click["turns of 9CG"], click["pointer's click of 9CJ"]
    assert turns["behind"] == [[1, 1], [2, 2]] and turns["undone"]["2"] == 16 and turns["undone"]["3"] == 4 and pointer["undone_to_a_sign"]["2"] == 16 and pointer["undone_to_a_sign"]["3"] == 4
    # Q791
    slope = chain["slope, share"]; assert abs(slope / chain["asked"] - 1) < .10
    # the rope, and the second ways
    rope = fold["rope"]
    assert [rope[k]["lines"] for k in ("plaited 1", "plaited 2", "plaited 3", "twisted 1", "twisted 2", "twisted 3")] == [1, 1, 3, 1, 1, 3]
    assert rope["twisted 3"]["linked"] == [1] and rope["plaited 3"]["linked"] == [0] and rope["plaited 1"]["signs"] == 0 and rope["twisted 1"]["signs"] == 2
    assert [rope[k]["determinant"] for k in ("plaited 1", "plaited 2", "plaited 3", "twisted 1", "twisted 2")] == [1, 5, 16, 1, 3]
    assert check["ropes"] == {"twisted 3": [-1.0, -1.0, -1.0], "plaited 3": [0.0, 0.0, 0.0]}
    mix = sums["mixing angle"]
    hold = {r["width"]: r["share"] for r in chain["rows"]}
    return {
        "PRIME THIRDS": f(w["thirds"]["prime"], 1), "PRIME WHOLE": f(w["whole"]["prime"], 1), "PRIME": f(w["measured"]["prime"], 1), "ETA THIRDS": f(w["thirds"]["eta"]), "ETA WHOLE": f(w["whole"]["eta"], 1), "ETA": f(w["measured"]["eta"]),
        "OUT PRIME THIRDS": f(out["thirds"]["prime"], 2), "OUT ETA THIRDS": f(out["thirds"]["eta"], 2), "OUT PRIME WHOLE": f(out["whole"]["prime"], 1), "OUT ETA WHOLE": f(out["whole"]["eta"], 1),
        "MIX LOW": f(min(r[3] for r in mix), 1), "MIX HIGH": f(max(r[3] for r in mix), 1), "FREE SCALE": f(sums["whole charges with a free scale, best worst miss"], 1),
        "MOST": f(most, 2), "FOLD LOW": f(min(loops["fold"].values()), 1), "FOLD HIGH": f(max(loops["fold"].values()), 1), "LEAST TILT": "%.0f" % loops["least coupling"][0], "LEAST": f(loops["least coupling"][1], 3),
        "ZERO LOW": f(min(x["zero"][0] for x in near), 0), "ZERO HIGH": f(max(x["zero"][0] for x in near), 0), "WEAK": f(-min(x["least"] for x in loops["wider"]), 2),
        "SIZE": f(loops["asked"]["size"], 2), "PULL": "%.0f,000" % (loops["asked"]["pull"] / 1000), "THIRD": f(m["third"], 0), "WHOLE": f(m["whole"], 0), "THREE": f(m["three together"], 1),
        "ONE TO": f(one[-1], 3), "THREE FROM": f(three[0], 3), "THREE TO": f(three[1], 3), "STRIP": f(strip, 2), "ASKED": f(s["asked"], 0), "DIAMETER": f(s["diameter"], 0), "RADII": f(s["needed"], 0),
        "SLOPE": f(slope, 2), "OFF": f(100 * (1 - slope / chain["asked"]), 0), "HOLD 1": f(100 * hold[1.0], 1), "HOLD 06": f(100 * hold[.6], 0), "HOLD 2": "%.0f" % (hold[2.0] * 1e7),
        "CUT 5": "%.0f" % (sums["cut at one voxel"]["5e-28"] / 1e18), "CUT 35": "%.0f" % (sums["cut at one voxel"]["3.5e-29"] / 1e22), "SMALL": "%.0f" % (sums["voxel for the life"] * 1e32),
    }


def more_sources(note):
    living = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
    return [
        ("manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex", "derived from the mutual inductance coupling between the orthogonal LC flux loops at their crossings"),
        (living, "loads one strand and an up quark two, an electron all three alike."),
        (living, "voxel's three axes let one quark or a pair go free."),
        (living, "three-phase line with a neutral, and the electron is a loose end on the neutral."),
        (living, "Count the four ports outward. The common mode is the charge. The three differential modes are the field along x, y and z:"),
    ]


if __name__ == "__main__":
    for k, v in values(sys.argv[1]).items():
        print("%-18s %s" % (k, v))
