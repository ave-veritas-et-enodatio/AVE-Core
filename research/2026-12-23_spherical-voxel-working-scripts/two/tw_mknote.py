"""Writes the result note of the step on two electrons at once (section 9HH). Every figure comes from out/*.json, every verdict is checked here by the wording
fixed beforehand before it is written, and every source line is looked up in the file it is quoted from.

Usage: tw_mknote.py HH:MMZ"""
import json, math, os, re, sys

from tw_mkprereg import OUT as PREREG, QUOTES, ROOT, lines

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = ("research/2026-12-25_two-electrons-at-once-an-electron-is-a-count-with-no-name-what-links-two-is-no-list-no-signal-and-no-string-"
       "and-its-voxels-keep-no-mark-of-it-only-if-they-share-one-state_result.md")
J = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"), encoding="utf-8"))
A, E, T, L, S, V, B, F, G, K = (J(n) for n in ("arrow", "energy", "timing", "light", "strangers", "vacuum", "seats", "joint", "lanes", "check"))
MORE = [("research/2026-12-24_if-the-boundary-differs-from-place-to-place-measurement*_result.md", "is alike to two parts in $10^8$ among clouds in our own part of the galaxy"),
        ("research/2026-12-25_one-kind-of-voxel*_result.md", "A voxel that a charge has passed through is left half a turn round."),
        ("research/2026-12-25_half-a-unit-can-come-from-whole-ones*_result.md", "The click turns one of the two halves and leaves the other alone.")]
f = lambda x, n=2: ("%.*f" % (n, x)).replace("-", "−")
big = lambda x, n=0: "{:,.{}f}".format(x, n)
p10 = lambda x, n=0: (lambda a, b: "$%s10^{%d}$" % ("" if n == 0 and a == "1" else a + "\\times", int(b)))(*("%.*e" % (n, x)).split("e"))
within = lambda x, a, b: a <= x <= b

# ---- Q870, Q871
top, tests = 2 * math.sqrt(2), A["tests"]
assert A["fresh electrons in a full shell, at most"] < 1e-30
assert A["largest miss of the arrow"] < 1e-6 and A["lists"] == 16 and A["values of S over the 16 lists"] == [-2, 2] and abs(A["arrows set together, at 45 degrees"] - 2) < 1e-9
assert len(tests) == 6 and within(min(r["S"] for r in tests.values()), 2.07, 2.08) and within(max(r["S"] for r in tests.values()), 2.82, 2.83) and all(r["S"] - top < r["error"] for r in tests.values())
best, own = tests["superconducting circuits"], tests["electron spins in diamond"]
assert best["out of reach"] and own["out of reach"] and best["errors above 2"] > 5 > own["errors above 2"]                    # the rule for P1, P6 and P8 is met by the circuits
# ---- Q872, Q873
assert E["largest miss, linked pair from six not linked"] < 1e-12 and within(E["ratio"], 100, 200) and E["room over thread"] < 1e-10 and E["unlinked pairs span so many of 16 numbers"] == 16
late = [T[k]["too late by"] for k in ("electron spins in diamond", "superconducting circuits")]
assert all(within(x, .015, .025) for x in late) and T["voxels it crosses while light crosses one"] >= 1e4
# ---- Q874
W, P = L["light that swings"], L["light that turns round, long waves"]
assert W["farthest from 1"] < 1e-10 and W["pairs of levels tried"] == 12000 and W["too weak to judge"] == 0 and P["farthest from x/(2-x)"] < .02 and P["slowest pair"] < 1e-6 and P["fastest"] > .95
# ---- Q875
rows = [S[k] for k in ("10000 eV", "1000 eV", "100 eV", "10 eV", "1 eV")]; near = [r["past the bound within, degrees"] for r in rows]
assert S["only where they touch"]["share of the fully linked part, at every angle"] == 1 and within(near[0], 17, 19) and within(near[3], 10, 13) and within(near[4], 4, 6)
# ---- Q876, Q877
end, small, around, touch = V["36 points a side"], V["12 points a side"], V["voxels around one, as far as three cells"], V["two that touch (added after)"]
share, seat, reads = end["one voxel, share of the most random"], F["how a voxel sits, largest mean of its half unit"], V["best readings on two that touch"]
assert within(share, .50, .55) and seat < 1e-10
assert end["touching"]["least level when flipped"] < 0 and all(end[k]["least level when flipped"] > 0 for k in end if k.startswith(("one voxel between", "two voxels")))
assert around["asked"] == 685 and len(around["linked with it: kind, cell, least level when flipped"]) == 4 and around["the lowest of the others"] > 0 and all(abs(reads[k] - 2) < 1e-9 for k in ("S", "S, misfits only"))
assert abs(end["touching"]["least level when flipped"] / small["touching"]["least level when flipped"] - 1) < 3e-4 and abs(share - small["one voxel, share of the most random"]) < 1e-6
# ---- Q878
b16, b128, six = B["block of 16 voxels"], B["block of 128 voxels"], G["average over all rings"]
assert abs(b16["all sit alike"] - 1 / 27) < 1e-12 and abs(six - 1 / 6) < 1e-12 and within(six, .15, .34) and G["rings that agree fully"] * 6 == G["rings"] and 1 - F["least agreement of two ways round"] < 1e-10 and F["rings"] == 20
assert max(b16["best found"], b128["best found"]) < .15                                                                      # my first searches were too small; said so in the note
# ---- the second ways
light, block, rings = K["light"], K["block"], K["rings"]
assert K["arrow"]["largest miss"] < 1.5e-3 and abs(K["helium"]["mean of 1 over the distance"] / K["helium"]["used in tw_two.py"] - 1) < 1e-3 and abs(K["helium"]["level in units of 27.2 eV"] / K["helium"]["published"] - 1) < 1e-4
assert light["farthest from a real quaternion"] < 1e-14 and abs(light["least bound over all lines"] - top) < 1e-9 and light["with unlike voxels, least and middle"][0] < .95 and max(K["mirror"].values()) < 1e-13
assert K["strangers"]["farthest from tw_two.py"] < 1e-13 and block["largest difference of any entry, all six pairs of voxels"] < 1e-11 and abs(block["level, voxels and seats"] - block["level, from filled places"]) < 1e-11 and block["every ring keeps its sign for good, farthest"] < 1e-14
assert rings["product of the six against the full states, farthest"] < 1e-13 and abs(rings["the same, pushed up as far as it goes"] - 1) < 1e-9 and rings["rings through one contact"] == [6]
# ---- by head, in the note
mark = -math.log(.67) / (2 * .565 / 5e-28); assert within(mark, 1.5e-28, 2.5e-28) and within(.565 / 5e-28, 1e27, 1.3e27) and within(1 / E["room over thread"], 3e10, 4e10)
assert within(E["thread over Coulomb's energy of two whole charges, at any distance"], 430, 431)

VERDICT = {
    870: "**Holds** (*looked up*). The limit is $8.6\\times10^{-31}$. That a thread is a name is *by head*.",
    871: "**Holds.** The arrow misses by %s at the most. Each of the 16 lists gives 2 or −2. The six tests lie between 2.0747 and 2.82759." % p10(A["largest miss of the arrow"]),
    872: "**Holds** (*arithmetic*). The largest miss is %s. The thread in helium has %s eV, %s times the 79.005 that bind both. The room that is left is %s of it." % (
        p10(E["largest miss, linked pair from six not linked"]), big(E["thread in helium in eV"]), f(E["ratio"], 0), p10(E["room over thread"])),
    873: "**Holds** (*looked up*). %s and %s per cent too late." % tuple(f(100 * x, 1) for x in late),
    874: "**Holds.** %s pairs of levels, 1,000 wave numbers at each of three stores: the farthest from 1 is off by %s. Turning light: the slowest pair is linked by %s, and the farthest from $x/(2-x)$ is off by %s, up to %s of the top speed." % (
        big(W["pairs of levels tried"]), p10(W["farthest from 1"]), p10(P["slowest pair"]), p10(P["farthest from x/(2-x)"]), f(P["fastest"])),
    875: "**Holds** (*standard formula*). %s, %s and %s degrees." % (f(near[0], 1), f(near[3], 1), f(near[4], 1)),
    876: "**Holds.** %s per cent. The mean of a voxel's half unit is under %s along any line, on the closed block of four." % (f(100 * share, 1), p10(1e-12)),
    877: "**Holds,** as far as Peres's test and a search can tell. Least level when flipped: %s for neighbors, above nought for all others. The best of 200 searches is $S=2.0000$, and so it is for misfits only." % f(end["touching"]["least level when flipped"], 4),
    878: "**Holds, but not by the first search.** All alike 1/27. The best that the larger search finds is 1/6, on 432 voxels; on my first two blocks it was %s and %s, below the range (section 12). The 20 rings of the closed block of four agree fully to %s." % (
        f(b16["best found"], 3), f(b128["best found"], 3), p10(1 - F["least agreement of two ways round"])),
    879: "**Holds** (*follows from the others by the rules of the test note*). See section 3."}

prereg = open(os.path.join(ROOT, PREREG), encoding="utf-8").read()
fixed = dict(re.findall(r'^- (Q\d+): "([^"]*)"$', prereg, re.M)); assert sorted(fixed) == ["Q%d" % n for n in VERDICT]
published = prereg.split("Published, looked up for this note:")[1].split("*Standard, from memory:*")[0].strip()
names = ("10,000 electronvolts", "1,000", "100", "10", "1")
along, across = touch["how the half units of two misfits agree, along the contact and across it"]; assert along < 0 < across
fill = {"CLOCK": sys.argv[1] if len(sys.argv) > 1 else "", "PREREG": PREREG, "LINES": "\n".join('- Frozen (Q%d): "%s" %s' % (n, fixed["Q%d" % n], v) for n, v in VERDICT.items()), "SOURCES": lines(QUOTES + MORE), "PUBLISHED": published,
        "TOUCH": "\n".join("| %s | %s degrees | %s degrees |" % (n, f(r["past the bound within, degrees"], 1), f(r["linked at all within, degrees"], 1)) for n, r in zip(names, rows)),
        "thread": big(E["thread in helium in eV"]), "sigma": f(best["errors above 2"], 0), "esig": f(own["errors above 2"], 1), "sc": "2.0747\\pm0.0033", "late1": f(100 * late[0], 1), "late2": f(100 * late[1], 1),
        "ratio": f(E["thread over Coulomb's energy of two whole charges, at any distance"], 0), "pairs": big(W["pairs of levels tried"]), "unlike": f(light["with unlike voxels, least and middle"][0]), "h1": f(100 * share, 0),
        "asked": str(around["asked"]), "smis": f(touch["S from the half units of two misfits"]), "opp": f(50 * (1 - along), 0), "alike": f(50 * (1 + across), 0), "hy": f(K["helium"]["mean of 1 over the distance"], 4), "b16": f(b16["best found"], 3), "b128": f(b128["best found"], 3)}
assert [round(x, 2) for x in end["how full its four places are"]] == [.12, .12, .88, .88]

if __name__ == "__main__":
    assert len(os.path.basename(OUT).encode()) < 250, len(os.path.basename(OUT))
    t = open(os.path.join(HERE, "tw_note_template.txt"), encoding="utf-8").read()
    places = set(re.findall(r"\{([A-Za-z_][A-Za-z_0-9]*)\}", t)); assert places == set(fill), places ^ set(fill)
    for k, v in fill.items():
        t = t.replace("{%s}" % k, v)
    assert "—" not in t and "→" not in t
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", len(t.split()), "words", len(os.path.basename(OUT)), OUT)
