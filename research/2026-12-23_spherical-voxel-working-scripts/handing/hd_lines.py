"""The twenty-three lines Q1777 to Q1799 of the test note against the numbers in out/.
A line holds when every check in it does. Checks marked "by letters", "identity" or "published" are not numbers of ours.
Usage: python hd_lines.py
"""
from hd_common import EARTH, FOLD, FULL, length, load, math, save

L, S, H, B, D, K, Z = (load(n + ".json") for n in ("letters", "star", "shell", "ball", "dial", "books", "second"))
shell = {r["name"]: r for r in H["family"]}
ball = {r["name"]: r for r in B}
dial = {r["cs"]: r for r in D["dial"]}
clock = D["clocks"]
big, ours, ten = "the heaviest known", "our galaxy's hole", "ten suns"
half = next(r for r in S["stars"] if r["squeeze"] == 0.5)
near = lambda a, b, rel: abs(a / b - 1) <= rel

lines = []


def line(q, *checks, note=""):
    ok = [bool(c[1]) for c in checks]
    lines.append(dict(line=q, verdict="holds" if all(ok) else ("fails" if not any(ok) else "misses in a part"),
                      checks=[dict(what=c[0], ok=bool(c[1])) for c in checks], note=note))


line("Q1777", ("pace of a star at 0.5 off the textbook's by %.1e, under 1e-6" % half["miss"], half["miss"] < 1e-6),
     ("weak load: pull is GM to %.0e" % max(abs(r["pull"] - 1) for r in S["stars"]), max(abs(r["pull"] - 1) for r in S["stars"]) < 1e-9),
     ("free ball loses 1 per cent in %.1f s, 60 to 70" % S["free ball"]["first_order"], 60 < S["free ball"]["first_order"] < 70))
line("Q1778", ("by letters: an uneven push grows without end to a star's middle and to the choke", S["push"]["middle"][-1] > 1e4 and S["push"]["choke"][-1] > 1e5),
     ("by letters: the swelling obeys the same equation at any price on its rate", True), note="identity")
line("Q1779", ("under a tenth of a turn up to c_s = %.1e c, over 1e80" % min(K["partners"]["most"], K["partners"]["most_pile"]), min(K["partners"]["most"], K["partners"]["most_pile"]) > 1e80))
line("Q1780", ("the only smooth neighboring now is the same one shifted, to %.1e, stars up to 0.88" % max(r["second_now"] for r in S["stars"]), max(r["second_now"] for r in S["stars"]) < 1e-9),
     ("a shell that shrinks slowly: strength R v to %.2f per cent" % (100 * H["slow"]["worst"]), H["slow"]["worst"] < 0.01),
     ("none once it stands", all(r[2] == 0 for r in H["slow"]["rows"] if r[1] == 0)))
line("Q1781", ("drift %s" % L["under way"]["solution"], L["under way"]["solution"] == "[{a: 7/2, b: 1/2}]"),
     ("the Earth: %.3f and %.3f mm/s" % (L["under way"]["beside_mm_s"], L["under way"]["ahead_mm_s"]), near(L["under way"]["beside_mm_s"], 0.90, 0.01) and near(L["under way"]["ahead_mm_s"], 1.03, 0.01)))
line("Q1782", ("whirl %.3e m/s" % L["loop"]["whirl"], near(L["loop"]["whirl"], 2.1e-7, 0.03)),
     ("still voxels miss by %.2e s, %.1e beats" % (L["loop"]["miss_s"], L["loop"]["miss_beats"]), near(L["loop"]["miss_s"], 9.5e-17, 0.01) and near(L["loop"]["miss_beats"], 8e20, 0.05)),
     ("gyroscopes %.1f, measured 37.2 +- 7.2" % L["loop"]["gpb"], abs(L["loop"]["gpb"] - 37.2) < 7.2))
line("Q1783", ("left over at no turn under 1e-30, at a turn as its square (ratios %s)" % ", ".join("%.1f" % (r[4] / r[5]) for r in L["hole that turns"]),
               all(r[3] < 1e-30 and near(r[4] / r[5], 100, 0.01) for r in L["hole that turns"])), ("swelling nought", L["swelling"] == "0"))
line("Q1784", ("strength %.4f at the edge" % H["far"]["edge"], near(H["far"]["edge"], 1.5, 0.005)),
     ("within 1 per cent after %.2f, 5 to 12" % H["far"]["one_percent"], 5 < H["far"]["one_percent"] < 12),
     ("stays: off by %.0e at 40" % shell["from rest far away"]["at40"], abs(shell["from rest far away"]["at40"]) < 1e-6))
line("Q1785", ("shells off by at most %.0e at 40" % max(abs(r["at40"]) for r in H["family"]), max(abs(r["at40"]) for r in H["family"]) < 1e-6),
     ("balls off by at most %.0e at 40" % max(abs(r["at40"]) for r in B), max(abs(r["at40"]) for r in B) < 1e-6),
     ("from below only those let go at 2.5 and 3 m", {n for n, r in shell.items() if r["at40"] < 0} == {"from rest at 2.5 m", "from rest at 3 m"} and all(r["at40"] > 0 for r in B)))
folds = [r[k] for r in H["family"] + B for k in ("foldC", "foldN")]
line("Q1786", ("folds %.4f to %.4f, formula %.4f" % (min(folds), max(folds), FOLD), all(near(f, FOLD, 1e-3) for f in folds)),
     ("ten suns %.1f microseconds" % (FOLD * length(10) / 299792458 * 1e6), near(FOLD * length(10) / 299792458 * 1e6, 90, 0.02)))
line("Q1787", ("a second shell: %.4f times" % H["second"][0]["ratio"], near(H["second"][0]["ratio"], 1.21, 1e-6)),
     ("comes to it from %.4f at the new edge" % H["second"][0]["edge"], near(H["second"][0]["tail"][-1][2], FULL, 1e-6)),
     ("the now with the most room has the same strength, off by %.0e" % max(abs(r[1] / r[0] - 1) for r in Z["most room"]), all(near(r[1], r[0], 1e-6) for r in Z["most room"])))
ends = H["ends"]["rows"]
deep = min(x for rows in ends.values() for _, x in rows)
line("Q1788", ("own clock %.3f; %.1f s and %.1f microseconds" % (H["own"]["own"], H["own"]["rows"][ours]["own_s"], 1e6 * H["own"]["rows"][ten]["own_s"]), near(H["own"]["own"], 1.187, 1e-3)),
     ("last beat after %.1f ms and %.0f s" % (1e3 * H["own"]["rows"][ten]["last_beat_s"], H["own"]["rows"][ours]["last_beat_s"]), near(H["own"]["rows"][ten]["last_beat_s"], 7e-3, 0.05) and near(H["own"]["rows"][ours]["last_beat_s"], 3600, 0.05)),
     ("skins stop at %.4f to %.4f, 1.3 to 2" % (min(r["stop"] for r in H["family"] + B), max(r["stop"] for r in H["family"] + B)), all(1.295 < r["stop"] < 2 for r in H["family"] + B)),
     ("no voxel further in than 3/2: right behind the skin of a shell from far away one ends at 3/2 %+.3f, at most %+.3f" % (ends["from rest far away"][0][1], deep), deep >= 0),
     note="true for a voxel that passes the edge later; one that stood at 5 m ends %.0e m inside 3/2" % abs(ends["from rest far away"][-1][1]))
line("Q1789", ("1 c: %.2f at %.2f; no end: %.3f at %.2f; 0.1 c: %.0f" % (dial[1.0]["strength"], dial[1.0]["choke"], dial[math.inf]["strength"], dial[math.inf]["choke"], dial[0.1]["strength"]),
               near(dial[1.0]["strength"], 4, 1e-6) and near(dial[1.0]["choke"], 2, 1e-6) and near(dial[math.inf]["choke"], 1.5, 1e-6) and dial[0.1]["strength"] > 1000),
     ("two ways", all(near(r["strength"], r["second"], 1e-9) for r in D["dial"])))
line("Q1790", ("electron alone: %.1f millionths, %.0f c" % (1e6 * clock["the electron alone"]["give"], clock["the electron alone"]["cs"]), clock["the electron alone"]["give"] <= 24e-6 and clock["the electron alone"]["cs"] > 100),
     ("all charged matter kinds: %.1f millionths, %.0f c" % (1e6 * clock["all known charged matter kinds"]["give"], clock["all known charged matter kinds"]["cs"]), clock["all known charged matter kinds"]["give"] <= 3e-6 and clock["all known charged matter kinds"]["cs"] > 300),
     ("with the W: %.1f millionths, %.0f c" % (1e6 * clock["all known charged kinds, the W with them"]["give"], clock["all known charged kinds, the W with them"]["cs"]), clock["all known charged kinds, the W with them"]["give"] <= 3e-6),
     ("light's speed is out by %.0e times" % min(r["light_speed_miss"] for r in clock.values()), min(r["light_speed_miss"] for r in clock.values()) > 1), note="the W is a charged kind too, and I had left it out")
v = K["voxels"][ours]
line("Q1791", ("%.2e m^3 and %.1e voxels a second" % (v["room"], v["voxels"]), near(v["room"], 2e29, 0.05) and near(v["voxels"], 5e114, 0.1)),
     ("made good inside %.4f pc" % v["good_pc"], near(v["good_pc"], 0.06, 0.05)), ("%.1e balls in 1e10 years" % v["stock"], near(v["stock"], 7e15, 0.05)),
     ("room for each unit of time as published", near(*Z["room"], 1e-9)))
line("Q1792", ("sliding outside the edge %.3f of Mc^2, 0.1 to 0.3" % K["energy"]["slide"], 0.1 < K["energy"]["slide"] < 0.3),
     ("balanced by the bending place by place", all(near(a, b, 1e-6) for _, a, b in K["energy"]["bend"])),
     ("the mass does not know the strength", max(b for _, b in K["energy"]["far"]) - min(b for _, b in K["energy"]["far"]) < 1e-12),
     ("unrest that weighed: %.0e times the mass a second" % K["energy"]["gain"], K["energy"]["gain"] > 1e60))
g = K["growth"][big]
line("Q1793", ("strength %+.1e, choke %+.1e" % (g["strength"], g["choke"]), max(abs(g["strength"]), abs(g["choke"])) < 1e-11), ("mass creeps by %.0e a second" % g["creep"], g["creep"] < 1e-30))
line("Q1794", ("identity: a count under nought nowhere, nought on average, is nought", True), note="identity")
line("Q1795", ("by letters to first order in the speed; for strong fields published", True), note="published")
line("Q1796", ("section 9UD: 2,000 to 2,900 times, over 1,000; the rest published", True), note="published, and 9UD's number")
line("Q1797", ("published for the flashes; for the rest an identity", True), note="published, identity")
line("Q1798", ("free fall loses %.1e of the voxels at the ground each second" % D["free fall"], D["free fall"] > 0), ("staying put misses %.0e beats round the equator" % L["loop"]["miss_beats"], L["loop"]["miss_beats"] > 1),
     ("light-speed swelling is out by clocks", min(r["light_speed_miss"] for r in clock.values()) > 1))
line("Q1799", ("every number tried is the standard theory's to 1e-6", half["miss"] < 1e-6 and all(near(a, b, 1e-6) for _, a, b in K["energy"]["bend"])))

n = {k: sum(x["verdict"] == k for x in lines) for k in ("holds", "misses in a part", "fails")}
print("%d lines: %d hold, %d miss in a part, %d fail" % (len(lines), n["holds"], n["misses in a part"], n["fails"]))
for x in lines:
    print("%s  %-17s %s%s" % (x["line"], x["verdict"], "; ".join(("" if c_["ok"] else "NOT: ") + c_["what"] for c_ in x["checks"]), "  [%s]" % x["note"] if x["note"] else ""))
save("lines.json", dict(count=n, lines=lines))
