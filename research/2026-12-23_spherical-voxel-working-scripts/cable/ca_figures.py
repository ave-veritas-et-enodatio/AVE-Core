"""The figures of the result note, read from the saved outputs. Every verdict in the note is asserted here."""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: json.load(open(os.path.join(HERE, name)))


def power_of_ten(x, digits=1):
    e = math.floor(math.log10(abs(x))); m = round(x / 10 ** e, digits)
    if abs(m) >= 10: m, e = m / 10, e + 1
    return "$%.*f\\times10^{%d}$" % (digits, m, e)


def values(root):
    c, s = read("count.json"), read("strengths.json"); L, T, m = c["loads"], c["threes"], s["marks"]; v = {}
    assert L["the two are the same sets"] and L["every one of them has a whole charge"] and L["the even load is the charge"] and not L["sets with a whole charge that cannot"]                  # Q718 holds
    v["SETS"], v["EVEN"] = L["sets counted"], L["sets that can load the three alike"]
    alone = lambda r: r["pions"] == r["protons"] == 1 and r["as measured"] and r["how the hold grows on the way out with six kinds"] > 0
    assert all(r["one quark"] or r["two quarks"] for r in T[:4]) and not any(r["only whole charges free up to six"] for r in T[:4]) and all(r["only whole charges free up to six"] for r in T[4:]) and [alone(r) for r in T] == [False] * 9 + [True]      # Q719 holds
    for i, r in enumerate(T, 1): v["T%d" % i] = "%s | %d | %d | %d" % ("one quark, two quarks" if r["one quark"] else "two quarks" if r["two quarks"] else "whole charges only", r["pions"], r["protons"], r["carriers"])
    a = s["at the voxel's scale, one over"]; q = s["Q720"]; assert .27 <= q["light over the strong push"] <= .31 and -.40 <= q["mutual coupling needed"] <= -.33; v.update({"STRONG": "%.1f" % a["strong push"], "LIGHT": "%.0f" % a["light"], "RATIO": "%.2f" % q["light over the strong push"], "M": "%.2f" % -q["mutual coupling needed"], "MEET": power_of_ten(q["without help the two would fit at a spacing of, m"], 0), "FROM STRANDS": "%.0f" % (2 / 3 * a["strong push"]), "ELSEWHERE": "%.0f" % (a["light"] - 2 / 3 * a["strong push"])})      # Q720 holds
    q = s["Q721"]; six = q["six kinds, strong push, at the grain alone"]["0.0125"]; assert .5 <= six <= 4 and q["and with the larger figure at a leftover of 0.2"] > 1e10; v["SIX"] = "%.1f" % six; v["HEAVY"] = power_of_ten(q["the proton would weigh too much by"], 0)      # Q721 holds
    q = s["Q722"]; x, y = q["shift in voxels and gaps"]; assert .15 <= x <= .25 and .15 <= y <= .25 and max(q["with its own light as well"]["up"]) < .5; v.update({"SHIFT V": "%.2f" % x, "SHIFT G": "%.2f" % y, "WITH LIGHT": "%.2f" % max(q["with its own light as well"]["up"]), "TIMES": "%.1f" % q["push on a quark's end over light on the electron's"]})      # Q722 holds
    d, w = m["Q723 delta"], m["Q724 w"]; assert d["6"] >= .1 and w["6"] >= .1 and .05 <= m["Q726 kappa"] <= .1                                                                                    # Q723, Q724, Q726 hold
    for n in ("1", "3", "6"): v["D" + n] = "%.2f" % d[n]; v["W" + n] = "%.2f" % w[n]
    v.update({"D HARD": "%.3f" % m["delta if the pull were twice as strong, and half"][0], "D SOFT": "%.2f" % m["delta if the pull were twice as strong, and half"][1], "W HARD": "%.2f" % m["w if the pull were twice as strong, and half"][0], "W SOFT": "%.2f" % m["w if the pull were twice as strong, and half"][1], "KAPPA": "%.3f" % m["Q726 kappa"], "SKIP": "%.2f" % m["w if the hop skipped the contacts' turns"]["6"], "D PLANCK": "%.2f" % m["the same at other spacings"]["1e-35"]["delta"], "W PLANCK": "%.2f" % m["the same at other spacings"]["1e-35"]["w"], "K PLANCK": "%.3f" % m["the same at other spacings"]["1e-35"]["kappa"], "QUARK LOAD": "%.3f" % m["a quark's load on one voxel, hops"], "CARRIER LOAD": "%.2f" % m["a carrier's load on one voxel, hops"]})
    q = s["Q725"]; x, y = q["all stiffness from whole families: spacing, m, and GeV"], q["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"]; assert 1e-31 <= x[0] <= 1e-30 and 1e-30 <= y[0] <= 1e-29; l, k, g = q["and at the second"]; assert abs(l - 2 * k - 2 / 3 * g) < 1e-6; v.update({"FAMILIES": power_of_ten(x[0]), "FOURTH": power_of_ten(y[0]), "FOURTH GEV": power_of_ten(y[1]), "F LIGHT": "%.1f" % l, "F WEAK": "%.1f" % k, "F STRANDS": "%.1f" % (2 / 3 * g)})      # Q725 holds
    k = read("marks_16.json"); u, r = k["unlike strands"], read("check_running.json")["order 2"]; fine = read("marks_20.json")["unlike strands"]["with the product of the roots"][0]; lam = u["with the product of the roots"][0]; assert abs(fine / lam - 1) < 5e-4 and u["with the product of the roots"][1] == k["own way"]["pull"][1] == [0, 0, 0]; v["PULL"] = "%.2f" % lam; v["ROOTS"] = "%.2f" % (lam - u["pull in second order alone"][0]); v["PULL W"] = "%.3f" % k["own way"]["pull"][0]
    t = read("check_tensors.json"); x = read("check_mixing.json"); assert t["all the same"]; v["AGAIN"] = t["ways counted again"]; v["DRAWN"] = ", ".join("%.2f" % x[n][0] for n in ("pions", "protons", "four quarks and one antiquark", "six quarks")); assert all(abs(x[n][0] - z) < 4 * x[n][1] for n, z in (("one quark", 0), ("two quarks", 0), ("pions", 1), ("protons", 1), ("four quarks and one antiquark", 3), ("six quarks", 5))); assert max(abs(z - 1) for z in x["mean square of a turned mark in a pull, over the formula"] + [x["the same for a joint of like to like"]]) < .005
    n = read("check_net.json"); assert abs(n["run out to none left"] / n["used"] - 1) < 1e-4; lost = lambda side, seeds, what, size: float(np.mean([read("check_block_%d_%d.json" % (side, z))["energy lost for each voxel by turning at random, over the square of the mark"][what][size] for z in seeds]))
    for side, seeds in ((3, (1, 2, 3, 4)), (4, (1, 2))):
        e = read("lean_%d.json" % side); v["B%d" % side] = "%.2f" % lost(side, seeds, "unlike strands", "0.03"); v["S%d" % side] = "%.2f" % e["unlike strands"]["at rest, the same everywhere"]; v["BW%d" % side] = "%.2f" % lost(side, seeds, "own way", "0.05"); v["SW%d" % side] = "%.2f" % (9 * e["own way"]["at rest, the same everywhere"]); v["BIG%d" % side] = "%.2f" % lost(side, seeds, "unlike strands", "0.1378"); v["BIGW%d" % side] = "%.2f" % lost(side, seeds, "own way", "0.2316")
    assert abs(float(v["B3"]) / float(v["S3"]) - 1) < .03 and abs(float(v["B4"]) / float(v["S4"]) - 1) < .03 and abs(float(v["BW3"]) / float(v["SW3"]) - 1) < .1 and abs(float(v["BW4"]) / float(v["SW4"]) - 1) < .1
    v["W LESS"] = "%.2f" % (w["6"] * math.sqrt(float(v["SW4"]) / float(v["BIGW4"]))); v.update({"RATIO2": "%.2f" % r["light over the strong push"], "M2": "%.2f" % -r["mutual coupling"], "FAMILIES2": power_of_ten(r["whole families, m"]), "FOURTH2": power_of_ten(r["fourth strand, m"])}); v["SIMPLE"] = "%.2f" % (6 * (3 + 2 * 2 ** .5))
    return v


def more_sources(note):
    living = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"; return [("research/2026-06-23_witten-angular-momentum-charge_result.md", "The denominator equals `N` for every `N`"), (living, "One at a time asks for a spacing under"), (living, "A line that counted baryons plus leptons would fit all fourteen tried"), (note("2026-12-25_letting-the-patch-float-free-does-not-save-it*_result.md"), "## 7. What is left for quarks")]
