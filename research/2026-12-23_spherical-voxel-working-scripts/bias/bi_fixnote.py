"""Fills the correction note on section 9KA from out/audit.json. Usage: bi_fixnote.py <clock> <result note> <out>"""
import json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); clock, result, out = sys.argv[1:4]; a = json.load(open(os.path.join(HERE, "out", "audit.json"))); S = ("5e-28 m", "3.5e-29 m", "Planck length")
def p10(x): e = math.floor(math.log10(abs(x))); return r"$%.1f\times10^{%d}$" % (abs(x) / 10 ** e, e)
def three(key, f, d): return dict(zip(d, (f % a[key][w] for w in S)))
D = {"CLOCK": clock, "RESULT": result, "BOTHF": "%.0f" % a["1 in, both together"][S[1]], "BOTHP": "%.0f" % a["1 in, both together"][S[2]]}
ans = a["sea's answer over a plain wave's, by the ratio of the hops"]; D["HOPS"] = "\n".join("| %g | %.3f |" % (float(k), v) for k, v in ans.items()); need, turn = a["needed to push the bias on"], a["ratio of the hops at which noise changes sides"]
assert ans["1.0"] < min(need.values()) and ans["4.0"] > max(need.values())
D.update(three("needed to push the bias on", "%.2f", ("NEED5", "NEEDF", "NEEDP"))); D.update(three("ratio of the hops at which noise changes sides", "%.2f", ("TURN5", "TURNF", "TURNP"))); D.update(FIRST="%.3f" % abs(a["first slope per voxel at equal hops"]))
D.update(dict(zip(("L5", "LF", "LP"), (p10(a["first-order term over the square one at 174 GeV"][w]) for w in S)))); w = a["long W from a top quark's decay at 0.577 of light's speed, GeV"]; D.update(PW="%.0f" % w["its momentum"], WHI="%.0f" % w["seems to weigh, momentum kept"], WLO="%.0f" % w["momentum if the decay keeps energy at that speed, and what it seems to weigh"][1])
D.update(three("two balance points that merge, bias at 246.2 GeV: trim 1 in", "%.0f", ("M5", "MF", "MP"))); D["MP"] = "{:,}".format(int(D["MP"])); s = list(a["what the sea leaves on a voxel for each unit of weight, and by what a push of 0.01 hop multiplies a weight"].values()); D.update(SEA="%.2f" % s[1][0], FAC="%.3f" % s[1][1]); assert max(x[1] for x in s) - min(x[1] for x in s) < 1e-3
D.update(A0="%.3f" % a["the same at 246.2 GeV"][S[1]], A1="%.3f" % a["strength g^2/4pi at the voxel, usual counting, two kinds of load, 1,067 GeV"][S[1]]); l = a["lines joined by 1,000 GeV: trim 1 in, with the half and without"]; D.update(dict(zip(("LN5", "LNF", "LNP"), ("%.0f" % l[w][0] for w in S))))
assert ["%.0f" % l[w][1] for w in S] == ["335", "377", "607"]; D.update(dict(zip(("LX", "LY", "LZ"), ("%.0f" % x for x in a["the same with hops of 1 and 1/100: full sum, with the half, without"]))))
e = json.load(open(os.path.join(HERE, "..", "fade", "out", "ledger.json"))); v = e["per voxel, GeV"][S[1]]; assert v["the bowl"] < 0 < v["noise's share that hangs on the bias, at 174 GeV"]
D.update(HALF=p10(v["half a quantum of one plain wave"]), EBOWL="$-" + p10(v["the bowl"])[1:], ENOISE=p10(v["noise's share that hangs on the bias, at 174 GeV"]), ERATIO=p10(v["that share over the bowl"]), HUND=p10(.0075 * 1.973269804e-16 / 3.5e-29), EDN="%.0f" % v["half quanta of one plain wave, digits over what is measured of the whole"])
t = open(os.path.join(HERE, "bi_fix_template.txt")).read()
for k, v in D.items(): assert "{{%s}}" % k in t, k; t = t.replace("{{%s}}" % k, v)
assert not re.findall(r"{{\w+}}", t); open(out, "w").write(t); print("written", len(t.split()), "words")
