"""Writes the result note of the step on the electron in the vacuum's noise (section 9HG). Every figure comes from out/*.json, every verdict is checked here by the wording
fixed beforehand before it is written, and every source line is looked up in the file it is quoted from.

Usage: nz_mknote.py HH:MMZ"""
import json, math, os, re, sys

from nz_closed import share
from nz_mkprereg import OUT as PREREG, QUOTES, ROOT, lines

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = ("research/2026-12-25_the-electron-in-the-vacuums-noise-one-port-shows-nothing-all-ports-together-exactly-one-line-its-own-field-is-about-an-eighth-of-its-weight-and-its-magnet-is-too-strong-"
       "by-what-long-waves-of-light-add_result.md")
J = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"), encoding="utf-8"))
P, N, S, C, M, K, X, KEEP = J("ports"), J("count"), J("shake"), J("charge"), J("magnet"), J("check"), J("closed"), J("net_keeps")
MORE = [("2026-12-25_equal-top-speeds*_result.md", "Light's parts can never move a line's end"),
        ("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md", "light of all energies from one burst arrives in step"),
        ("2026-12-21_vacuum-voxel-hardware-requirements_note.md", "Correlations no local medium can make")]
AL = 1 / 137.035999; LAM = 3.8615926744e-13; HOP = 5e-28 / 2.99792458e8
f = lambda x, n=2: ("%.*f" % (n, x)).replace("-", "−")
big = lambda x, n=0: "{:,.{}f}".format(x, n).replace("-", "−")
p10 = lambda x, n=1: "$%s\\times10^{%d}$" % ((lambda a, b: (a, int(b)))(*("%.*e" % (n, x)).split("e")))
within = lambda x, a, b: a <= x <= b

# ---- Q860: one port, all ports
F1, F2, S1, S2 = (P[k] for k in ("four-port N=14 1/alpha=137.036", "four-port N=14 1/alpha=115", "cubic N=32 1/alpha=137.036", "cubic N=32 1/alpha=115"))
sums = "mean square of the sum over all ports, over that of one port"
assert all(r["own share of a port"] == .25 and within(r["share under the jitter, dB"], 20, 23) for r in (F1, F2)) and all(abs(r["own share of a port"] - 1 / 6) < 1e-15 and within(r["share under the jitter, dB"], 23, 26) for r in (S1, S2))
assert all(r[sums] < 1e-12 and r["spread of that among ports"] == 0 for r in (F1, F2, S1, S2))
# ---- Q861: how fast one port gets quiet; the closed form of light's rates stands for a net without an end
T = F1["T, hop times"]; end = P["smooth vacuum: T^2 x jitter, four ports"]; near = {a: [t * t * j / end[a] - 1 for t, j in zip(T, P["four-port, closed form"][a])] for a in end}
after = P["four-port, closed form, 20 dB after"]; six = [P["cubic N=24 1/alpha=%s" % a]["share 20 dB above after, hop times"] for a in ("137.036", "115")]
assert all(abs(d) < .1 for a in near for t, d in zip(T, near[a]) if t >= 3) and all(within(x, 4, 8) and x * HOP < 2e-35 for x in after.values()) and T[2] == 2 and near["137.036"][2] > .1
# ---- Q862: how sharp the count is
q = N["quickness at which the count jitters by"]; one = q["1.0"]; row = {(r["ball, own lengths"], r["meter, s"]): r["jitter of the count"] for r in N["rows"]}
assert within(one["1.0"], 5e-23, 1e-22) and within(one["0.1"], 3e-22, 1e-21) and row[1., 3e-21] < 1e-3 and one["0.001"] < 3e-21 and max(N["a ball of one voxel, 5e-28 m, after 5.33 hop times"]) < 1e-3
# ---- Q863: what the own field weighs
w = M["weight"]; ways = M["largest difference between the two ways"]; tot, tot2 = 100 * w["added in all at 5e-28 m"], 100 * w["added in all at 3.5e-29 m"]
assert abs(w["added per factor e over 3 alpha/2 pi, finest pair"] - 1) < .03 and abs(w["the same between 20 and 40 hops"] - 1) < .03 and abs(w["steady part of it"] - 2 / 3) < 1e-4 and within(tot, 11, 14)
assert ways < 1e-3 and w["the same in electrons at 5e-28 m"] > 1e12
fine = next(v for k, v in KEEP.items() if k.startswith("m=0.0001 way=C")); steady = 100 * (fine["parts of the energy at rest over m"]["steady"] + AL / math.pi * math.log(1e-4 * LAM / 5e-28)); assert 8.5 < steady < 9.5
# ---- Q864: the pull on the top speed
v0, v1 = (-100 * M["speed"][x]["electron over light, less one"] for x in ("keeps", "turns")); assert within(v0, .2, 3) and within(v1, .2, 3) and M["speed"]["difference over the larger"] > .1
# ---- Q865: the excess on a net
D = {x: {int(float(k.split()[0])) if float(k.split()[0]) >= 5 else 2.5: v for k, v in M["magnet on the nets"][x]["excess over alpha/2 pi, less one"].items()} for x in ("keeps", "turns")}
W = {x: {tuple(float(a) for a in k.replace(" hops", "").split(" and ")): v for k, v in M["magnet on the nets"][x]["power between"].items()} for x in ("keeps", "turns")}
low = [v for (a, b), v in W["keeps"].items() if a >= 5]; mid = [v for (a, b), v in W["turns"].items() if 20 <= a and b <= 100]; far = [v for (a, b), v in W["turns"].items() if a >= 100]
assert abs(D["keeps"][20]) < .05 and abs(D["keeps"][100]) < .01 and all(within(v, 1.5, 2.5) for v in low) and not any(within(v, .7, 1.3) for v in mid) and all(within(v, .7, 1.3) for v in far)
own_miss, own_field = M["magnet on the nets"]["at 5e-28 m, change of the magnet: the net's own miss, and the own field's"]; assert abs(own_miss) + abs(own_field) < 1e-14
# ---- Q866: which waves make it
B = M["bands"]; half, nine, cut, gev = B["half reached at"], B["nine tenths reached at"], B["running sum at the own wave number"], B["the same, GeV"]
assert within(half, .15, .6) and nine < 1.5 and cut > 1.1 and within(gev, 5, 100)                                                 # first and last clause hold, second and third fail
assert abs(share(half) - .5) < 1e-9 and abs(share(nine) - .9) < 1e-9 and abs(share(1.) - (2 / 3) * (2 * math.sqrt(2) - 1)) < 1e-12 and abs(share(1e6) - 1) < 1e-9 and B["largest difference of the running sum from the closed form"] < 2e-4
# ---- Q867: band by band
b = B["bands of a quarter of a power of ten, from 1e-3 to 1e3"]; lose = [k for k, i, m in zip(b["from"], b["inertia"], b["moment"]) if i + m < 0]
ine, mom = B["inertia and moment in all down to 5e-28 m, by the smooth sum"]
assert min(b["inertia"]) > 0 and max(b["moment"]) < 0 and len(b["from"]) == 24 and len(lose) == 12 and abs(min(lose) - 1) < 1e-9     # signs as fixed, "the first is the larger" fails from 1 on
assert all(within(100 * abs(x), 11, 14) for x in (ine, mom)) and round(100 * (ine + mom), 3) == .116
# ---- Q868, Q869
sh, lift, full = S["shake, m"], S["lift of 2S by the shake, MHz"], S["2S over 2P, MHz"]; assert within(sh, 6.5e-14, 8e-14) and within(S["shake, own lengths"], .17, .23) and within(lift, 1000, 1080) and abs(full / 1057.8298 - 1) < .01 and within(S["blur over shake"], 4, 5)
c = C["5e-28 m"]; assert within(c["pushes harder by"], 1.12, 1.28) and within(c["of that by pairs of electrons"], 7.0, 7.6) and within(c["1/alpha smaller by"], 19, 25)
# ---- the rules for the pictures
assert tot < 50 and max(b["moment"]) < 0 and abs(S["pairs alone, MHz"] / 1057.8298 - 1) > .1 and F1["share under the jitter, dB"] > 0 and S["hardest hits: ball of that width, q r at 200 GeV"] > 1e4
assert cut - 1 > .001                                                                                                             # P3: my rule said "short", it is too large; said so in the note
apart = max(abs(r["separate working"] / r["nz_core, one way of splitting light"] - 1) for r in K["bands"].values()); assert apart < 1e-4 and all(abs(r["the other way"] / r["nz_core, one way of splitting light"] - 1) < 1e-12 for r in K["bands"].values()) and abs(K["the same, N to infinity"] - .325714) < 2e-6 and abs(B["sum over all"] - 1) < 2e-7

VERDICT = {
    860: "**Holds.** %s and %s dB on four ports, %s and %s on six. The sum over the ports is nought in whole numbers. By script its mean square is $%s\\times10^{-16}$ of one port's." % (
        f(F1["share under the jitter, dB"], 1), f(F2["share under the jitter, dB"], 1), f(S1["share under the jitter, dB"], 1), f(S2["share under the jitter, dB"], 1), f(1e16 * F1[sums], 0)),
    861: "**Holds.** Within %s per cent from 3 hop times on (%s at 2). The share stands 20 dB above after %s and %s hop times, which is %s s." % (
        f(100 * max(abs(d) for a in near for t, d in zip(T, near[a]) if t >= 3), 1), f(100 * near["137.036"][2], 0), f(after["137.036"], 1), f(after["115.0"], 1), p10(after["137.036"] * HOP)),
    862: "**Holds.** One whole unit for %s s, a tenth for %s, a thousandth for %s. At $3\\times10^{-21}$ s it is %s." % (p10(one["1.0"]), p10(one["0.1"]), p10(one["0.001"]), p10(row[1., 3e-21], 0)),
    863: "**Holds.** %s times that figure between 20 and 40 hops, and %s times on the finest nets. Steady and moving part stand as two to one. %s per cent in all. The two ways agree to 1 part in $10^{12}$. A weight of its own of %s electrons on the other net." % (
        f(w["the same between 20 and 40 hops"], 3), f(w["added per factor e over 3 alpha/2 pi, finest pair"], 6), f(tot, 1), p10(w["the same in electrons at 5e-28 m"])),
    864: "**Holds.** %s and %s per cent slower. The two differ by %s per cent of the larger." % (f(v0), f(v1), f(100 * M["speed"]["difference over the larger"], 0)),
    865: "**Holds in part.** With the halves kept apart it is off by %s per cent at 20 hops and by %s at 100, and the power is %s to %s from 5 hops on. With links that turn the halves the power is %s to %s between 20 and 100 hops, where this clause fails, and %s to %s from 100 hops on. The last clause holds: the net's own miss changes the magnet by %s parts in $10^{15}$, the own field by %s." % (
        f(100 * D["keeps"][20], 1), f(100 * D["keeps"][100], 2), f(min(low), 1), f(max(low), 1), f(min(mid), 1), f(max(mid), 1), f(min(far), 1), f(max(far), 1), f(1e15 * abs(own_miss), 1), f(1e15 * abs(own_field), 1)),
    866: "**Fails in two of its four clauses.** Half comes from waves under %s, as fixed. Nine tenths come from waves under %s, and not under 1.5 to 6. A noise that ends at the electron's own length leaves the excess %s per cent *too large*, and not short. The last clause holds with %s GeV." % (
        f(half), f(nine), f(100 * (cut - 1), 0), f(gev, 1)),
    867: "**Fails.** The own field adds to the inertia and takes from the moment in every band, as fixed. But in the %d of the %d bands above the electron's own wave number the second is the larger. The last clause holds: %s and %s per cent, and %s between them." % (
        len(lose), len(b["from"]), f(100 * ine), f(100 * abs(mom)), f(100 * (ine + mom), 3)),
    868: "**Holds** (*standard*). %s m, %s of its own length. %s MHz by the shake, %s in full, %s per cent under the measured. The blur is %s times wider." % (
        p10(sh), f(S["shake, own lengths"]), big(lift), big(full, 1), f(100 * (1 - full / 1057.8298), 1), f(S["blur over shake"], 1)),
    869: "**Holds** (*arithmetic with published figures*). %s times as hard, and %s of the %s." % (f(c["pushes harder by"]), f(c["of that by pairs of electrons"], 1), f(c["1/alpha smaller by"], 1))}

prereg = open(os.path.join(ROOT, PREREG), encoding="utf-8").read()
fixed = dict(re.findall(r'^- (Q\d+): "([^"]*)"$', prereg, re.M)); assert sorted(fixed) == ["Q%d" % n for n in VERDICT]
published = prereg.split("Published, looked up for this note:")[1].split("*Standard, from memory:*")[0].strip()
less = lambda x, m, n: f(1 + D[x][m], n)
fill = {"CLOCK": sys.argv[1] if len(sys.argv) > 1 else "", "PREREG": PREREG, "LINES": "\n".join('- Frozen (Q%d): "%s" %s' % (n, fixed["Q%d" % n], v) for n, v in VERDICT.items()), "SOURCES": lines(QUOTES + MORE), "PUBLISHED": published,
        "j4": f(F1["jitter of one port, lines"]), "j6": f(S1["jitter of one port, lines"]), "db4": f(F1["share under the jitter, dB"], 1), "db4b": f(F2["share under the jitter, dB"], 1), "db6": f(S1["share under the jitter, dB"], 1),
        "db6b": f(S2["share under the jitter, dB"], 1), "t4": f(after["137.036"], 1), "t6": f(six[0], 1), "q377": f(P["any lossless circuit of light's impedance: its charge at rest jitters by, electrons"]),
        "c23": f(row[1., 1e-23], 1), "c321": p10(row[1., 3e-21], 0), "tot": f(tot, 1), "tot2": f(tot2, 1), "stead": f(steady, 1), "own": p10(w["the same in electrons at 5e-28 m"]), "v0": f(v0), "v1": f(v1), "ine": f(100 * ine), "mom": f(100 * abs(mom)),
        "r01": f(share(.1)), "r1": f(share(1.), 3), "rmax": f(B["largest running sum, and where"][0], 3), "r10": f(share(10.), 3), "left": f(100 * (1 - share(10.) + share(.01)), 0), "gev": f(gev, 1),
        **{"k%d" % m: less("keeps", m, n) for m, n in ((5, 3), (20, 3), (100, 4), (1000, 5))}, **{"t%d" % m: less("turns", m, 3) for m in (5, 20, 100, 1000)},
        "rate": f(S["mean rate of 2S, eV"], 0), "sh": p10(sh), "lift": big(lift), "full": big(full), "meas": "1,057.8", "pairs": f(S["pairs alone, MHz"], 0), "pairsabs": f(abs(S["pairs alone, MHz"]), 0), "ratio": f(S["blur over shake"], 1),
        "al": f(c["1/alpha there"], 1), "alb": f(c["one step deep"], 1), "push": f(c["pushes harder by"]), "dal": f(c["1/alpha smaller by"], 1), "own7": f(c["of that by pairs of electrons"], 1), "wil": f(K["the same, N to infinity"], 6)}

if __name__ == "__main__":
    assert len(os.path.basename(OUT).encode()) < 250, len(os.path.basename(OUT))
    t = open(os.path.join(HERE, "nz_note_template.txt"), encoding="utf-8").read()
    places = set(re.findall(r"\{([A-Za-z_][A-Za-z_0-9]*)\}", t)); assert places == set(fill), places ^ set(fill)
    for k, v in fill.items():
        t = t.replace("{%s}" % k, v)
    assert "—" not in t and "→" not in t
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", len(t.split()), "words", len(os.path.basename(OUT)), OUT)
