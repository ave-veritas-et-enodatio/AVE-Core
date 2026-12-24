"""Fills the result note of the step on rows of voxels from the saved outputs in this folder, and refuses if any fixed line's verdict
no longer follows from them. Usage: rw_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import glob, json, os, re, sys

F, root, clock, prereg, commit, out = sys.argv[1:7]
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
ALL = lambda p: [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(F, p + ".json")))]


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]
    assert h, (f, exc)
    return h[0]


def sci(x, n=0):
    a, b = (f"%.{n}e" % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b)) if a != "1" else "$10^{%d}$" % int(b)


def join(words):
    words = [str(w) for w in words]
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def verdict(d):
    """'half': half a unit at the ends. 'none': none. 'open': the units stand still, or the row is of two minds or not settled."""
    if d["reads_same_backward"] < .9999 or d["memory_after_one_repeat"] > .95 or d["standing_unit"] > .02:
        return "open"
    assert abs(abs(d["backward_twice"]) - 1) < 1e-6
    return "half" if d["backward_twice"] < 0 else "none"


# Q414
C = J("contact")
main, more = [c for c in C if c["quanta"] == 7], [c for c in C if c["quanta"] == 9]
assert {(c["slip"], c["twist"]) for c in main} == {(5, 5), (5, 10), (10, 5), (10, 10), (10, 20), (20, 10)} and len(more) == 3
for c in C:
    e = c["levels"]
    assert abs(c["second_over_first"] / 2 - 1) < .1 and c["product"] < -1 and e[3] - e[1] < .3 * (e[1] - e[0]) and e[8] - e[4] < .3 * (e[4] - e[3]) and e[9] - e[8] > e[8] - e[3]
same = {(c["slip"], c["twist"]): c for c in main}
moved = max(abs(c[k] - same[c["slip"], c["twist"]][k]) for c in more for k in ("first_step", "second_over_first", "product"))
over, mean, spread = [[c[k] for c in main] for k in ("second_over_first", "product", "spread_five")]
# Q415
B = J("bends")
S = {int(k): v for k, v in B["short_rows"].items()}
assert len(B["rows"]) == 20 and all(len(r) == 7 and all(a != b for a, b in zip(r, r[1:])) for r in B["rows"]) and B["worst_difference"] < 1e-9
near = [1 - S[10]["triple_above"] / S[8]["triple_above"], 1 - S[12]["triple_above"] / S[10]["triple_above"]]
assert min(near) >= .25 and min(v["fifth_above"] for v in S.values()) >= .41
# Q416
W = {(d["shape"], d["evenness"], d["keep"]): d for d in ALL("window_*")}
want = {("straight", .5): 1, ("straight", 1.05): 1, ("straight", .3): 0, ("straight", 1.2): 0, ("zigzag", .9): 1, ("zigzag", 2): 1, ("zigzag", .6): 0, ("screw", 0): 1, ("screw", 1.2): 1, ("screw", 1.5): 0}
by_rings = [("straight", .3), ("straight", .5)]
for (s, x), yes in want.items():
    if (s, x) not in by_rings:
        assert verdict(W[s, x, 40]) == ("half" if yes else "open"), (s, x)
        assert yes or W[s, x, 40]["standing_unit"] > .7
G = [J("ring_%d" % n) for n in (6, 8, 10, 12)]
assert all(g["places"]["0.50"]["half_unit"] and g["places"]["1.00"]["half_unit"] and not g["places"]["0.30"]["half_unit"] for g in G)
turn = [g["changes_at"] for g in G]
assert all(.4 < b < a < .44 for a, b in zip(turn, turn[1:])) and all(verdict(W["straight", x, k]) == "open" for x in (.3, .5) for k in (40, 60))
assert verdict(W["screw", 0, 60]) == "half"
# Q417 and the rows added after
R = {x: ALL("random_?_%s_32" % x) for x in ("0p90", "1p10", "0p50", "0p25", "0p00")}
assert all(len(r) == 10 for r in R.values()) and all(verdict(d) == "half" for x in ("0p90", "1p10") for d in R[x]) and all(verdict(J(n)) == "half" for n in ("random_0_0p90_48", "random_3_1p10_48"))
low = {x: sum(verdict(d) == "half" for d in R[x]) for x in ("0p50", "0p25", "0p00")}
assert low["0p50"] > low["0p25"] >= low["0p00"] and not any(verdict(d) == "none" for r in R.values() for d in r)
fade = [d["memory_length"] for x in ("0p90", "1p10") for d in R[x]]
assert 4.5 < min(fade) and max(fade) < 7
# Q418
T = {nu: J(n) for nu, n in ((1, "strong_1_40"), (4, "strong_4_32"), (30, "strong_30_40"), (100, "strong_100_32"))}
for d in T.values():
    a, b = d["neighbor_products"]
    assert d["reads_same_backward"] > .9999 and abs(d["backward_twice"] + 1) < 1e-6 and abs(a - b) < 1e-4 and d["lowest_per_voxel"] < d["locked_pairs_per_voxel"] and d["energy_drift"] < 1e-8
gains = [d["locked_pairs_per_voxel"] - d["lowest_per_voxel"] for d in T.values()]
assert gains == sorted(gains)
short = [r["lowest_per_voxel"] for r in J("short_30")["rows"] if not r["closed"]]
assert len(short) == 3 and all(abs(v - .96) < .01 for v in short)
# Q419
H = {x: [r for d in ALL("handon_%s_[0-9]*" % x) for r in d["rows"]] for x in ("1p00", "0p90", "1p10", "0p50")}
assert all(sorted(r["seed"] for r in H[x]) == list(range(100)) for x in ("1p00", "0p90", "1p10")) and len(H["0p50"]) == 25
exact = max(abs(r["share"] - 1) for r in H["1p00"])
share = {x: min(r["share"] for r in H[x]) for x in H}
assert exact < 1e-8 and min(share["0p90"], share["1p10"]) >= .98 and all(abs(r["one_phase"] - 1) < 1e-8 and r["split"] < 1e-9 for h in H.values() for r in h)
above = min(r["gap"] for x in ("1p00", "0p90", "1p10") for r in H[x])
# contacts that resist rolling too, added after
K = {(x, y): (ALL("random_?_%s_rolling_%s_32" % (x, y)), J("handon_%s_rolling_%s_0_9" % (x, y))["rows"]) for x, y in (("1p00", "0p50"), ("0p76", "0p53"), ("1p33", "1p71"), ("2p00", "3p00"))}
rolls = []
for (x, y), (rows, steps) in K.items():
    assert len(rows) == 5 and len(steps) == 10 and all(abs(r["one_phase"] - 1) < 1e-8 for r in steps)
    kept, half, plain = sum(verdict(d) == "half" for d in rows), [r["share"] for r in steps], [r["plain_share"] for r in steps]
    x, y = [float(v.replace("p", ".")) for v in (x, y)]
    assert (min(half) > .98) == (y < 1) and (max(half) < .01) == (y > 1)
    much, little = lambda v: "at least %.3f" % (int(1e3 * min(v)) / 1e3), lambda v: "at most %.4f" % (int(1e4 * max(v) + 1) / 1e4)
    rolls.append("| %g | %g | %d of %d | %s | %s |" % (x, y, kept, len(rows), much(half) if y < 1 else little(half), much(plain) if y > 1 else little(plain)))
ways = J("ways")
least = []
for o in ways:
    follows, apart = [o[k] for k in ("turned_by_the_contact", "as_the_last_one")], [o[k] for k in ("from_the_contact_alone", "square_to_both")]
    turned, plain = (follows, apart) if o["rolling"] < 1 else (apart, follows)
    least += [w["share"] for w in turned] + [w["plain_share"] for w in plain]
    assert all(abs(w["one_phase"] - 1) < 1e-8 for w in follows + apart)
assert len(ways) == 15 and len(least) == 60 and min(least) > .95 and {(o["evenness"], o["rolling"]) for o in ways} == {(1, 0), (.9, 0), (2, 3)}
neck = J("neck")
assert abs(neck["radius_over_half_a_contact"] - .81) < .006 and all(abs(neck[k][w] - v) < .01 for k, w, v in (("solid", "evenness", .76), ("solid", "rolling", .53), ("thin_walled", "evenness", 1.33), ("thin_walled", "rolling", 1.71)))
# Q420
E = J("tied")
off = {k: v["worst_off_four_thirds"] for k, v in E["by_wavenumber_times_contact"].items()}
assert E["directions"] == 100 and off["0.01"] < .01 and off["0.03"] < .01 < off["0.05"] and abs(off["0.01"] / .01 - .2887) < 1e-3 and all(v["worst_off_one_hand_each"] < 1e-6 and v["without_half_turn_worst_off_parabola"] < 1e-3 for v in E["by_wavenumber_times_contact"].values())
assert abs(E["half_turns_round_a_ring_of_six"] + 5 / 27) < 1e-12
thin, thin_ring = [[a / b for a, b in zip(E[k], E[k][1:])] for k in ("half_turn_hop", "half_turn_hop_and_a_minus_round_each_ring")]
assert max(thin + thin_ring) < 5
# Q421
D = J("both")
blocks = [k for k in D if k.startswith("four_ports")]
assert len(blocks) == 3 and all(D[k]["every_cut_even"] and D[k]["product_round_a_voxel"] == 1 for k in blocks) and D["three_ports"]["product_round_a_voxel"] == -1
assert [r[2:] for r in D["parted_of_the_last_step"]["rows"] if r[0] == "sign" and r[1] == .5][0][:2] == [-1, 1.]
# three voxels with springs, added after
P = J("three")
prefer = []
for d in P:
    e, n = d["levels"], d["neighbors"]
    assert e[3] < e[4] < e[7] and n[1] < n[4] < n[7]
    prefer.append(e[7] - e[1])
assert [d["rate"] for d in P] == [5, 10, 20] and prefer == sorted(prefer, reverse=True)
# against published numbers
known, wide = W["straight", 1, 40], W["straight", 1, 80]
mine = wide["energy_per_contact"] + 2
assert abs(mine + 1.401484038971) < 5e-9 and known["memory_length"] < wide["memory_length"] < 6.03 and wide["memory_length"] > 5.4

V = {
    "Q414": "**Holds** for six pairs of springs, the softest at 5. The second step is %.2f to %.2f times the first. In the lowest level the mean is %.2f to %.2f. Within a group the levels spread by at most %.0f per cent of the first step. Keeping more swings in the springs moves nothing by more than %s." % (min(over), max(over), max(mean), min(mean), 100 * max(spread), sci(max(moved, 1e-12))),
    "Q415": "**Holds.** Over the 20 rows no level moves by more than %s couplings; that part is bookkeeping. The four lowest draw together by %.0f per cent from 8 to 10 voxels and by %.0f per cent from 10 to 12. The fifth lies %.2f to %.2f above." % (sci(B["worst_difference"]), 100 * near[0], 100 * near[1], min(v["fifth_above"] for v in S.values()), max(v["fifth_above"] for v in S.values())),
    "Q416": "**Holds in all ten places.** Eight are read off the endless rows. For the straight row at 0.3 and 0.5 I go by a second way, closed rings of 6, 8, 10 and 12 voxels, since the endless rows did not settle there (section 11). The rings put the change at %s." % join("%.3f" % v for v in turn),
    "Q417": "**Holds** for all 20. A mark made on such a row fades over %.1f to %.1f voxels, or a little more (section 11)." % (min(fade), max(fade)),
    "Q418": "**Fails in its second half.** At strength 1 the minus is kept, as said. At 30 it is kept too, and no pairs form: a unit times its half-turned neighbor has the same mean at every contact, %.2f. *Added after:* the same at 4 and at 100. What I had left out: on a long row the voxels near an end take up what the half unit there brings with it, and then sharing is cheaper (section 2). Short open rows do go to pairs. With 6 to 10 voxels at strength 30 they cost %.2f to %.2f a voxel, near the pairs' cost and far from the shared one." % (T[30]["neighbor_products"][0], min(short), max(short)),
    "Q419": "**Holds.** At evenness 1 the share is 1 to %s on all 100 rows. At 0.9 the least share is %.5f and at 1.1 it is %.5f. The two states of the half unit lie at one level to $10^{-9}$ couplings or better, and the next level is at least %.2f higher. This is for the way of handing on that the test note fixed; section 5 has others." % (sci(max(exact, 1e-13)), share["0p90"], share["1p10"], above),
    "Q420": "**Holds for waves long enough.** The worst direction is off by %.1f per cent at a wavenumber of 0.01 over the contact's length, by %.1f at 0.03 and by %.1f at 0.05. The line should have said how long the waves must be, and did not. Each level has one state along the motion and one against. Without the half turn the level is a parabola." % tuple(100 * off[k] for k in ("0.01", "0.03", "0.05")),
    "Q421": "**Holds, and is bookkeeping.** Round one voxel the loops of all its necks cancel. So half a fluxoid in each neck asks for an even number of ports: four will do and three will not. On closed blocks of 8, 64 and 216 voxels every flat cut is crossed by an even number of contacts as well. The swap and the full turn are those of Q407 in the last step.",
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

places = {s: {"half": [], "open": []} for s in ("straight", "zigzag", "screw")}
for (s, x, k), d in sorted(W.items()):
    if k == 40:
        v = {("straight", .3): "open", ("straight", .5): "half"}.get((s, x)) or verdict(d)
        places[s][v].append("%g" % x)
shapes = ["| Straight (not on our net) | %s | %s | 0.40 to 1.11 |", "| Zigzag, two ports by turns | %s | %s | 0.79 to about 4 |", "| Screw, the four ports by turns | %s | %s | below 0 to 1.29 |"]
shapes = [line % (", ".join(places[s]["half"]), ", ".join(places[s]["open"])) for line, s in zip(shapes, places)]
shapes.append("| Ten random shapes | 0.9 and 1.1: all ten | 0.5: %d of 10 have it; 0.25: %d; 0: %d | not made |" % (low["0p50"], low["0p25"], low["0p00"]))

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
last = one("2026-12-24_half-spin-and-exclusion-both-come*_result.md")
src = [
    (last, "There is a known case in which plain parts make such a minus by themselves."),
    (last, "It is a second yes or no: whether running time backward twice counts minus for an end."),
    (one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes*_result.md"), "A contact passes a wave with half a unit of turning about its own axis, either way round."),
    (one("2026-12-24_round-voxels-joined-by-smooth-necks*_result.md"), "There is exactly one light electron there,"),
    (live, "Is a charge turned with the voxel it sits on as it hops?"),
    (live, "May the half unit of turning at a contact be named as an input, as Planck's constant is?"),
    (live, "What ties an electron's spin to its motion?"),
    (live, "The four-port net has a debt."),
]
R_ = dict(
    CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SHAPES="\n".join(shapes), ROLLS="\n".join(rolls),
    SOURCES="\n".join('- `%s`:%d: "%s"' % (f, find(f, x), x) for f, x in src),
    STRENGTHS="\n".join("| %d | %.2f | %.2f |" % (nu, d["lowest_per_voxel"], d["locked_pairs_per_voxel"]) for nu, d in T.items()),
    SPRINGS=join("%.3f" % v for v in prefer), SHARE="%.4f" % (int(1e4 * min(share["0p90"], share["1p10"])) / 1e4), SHARELOW="%.2f" % (int(100 * share["0p50"]) / 100),
    THIN=join("%.1f" % v for v in thin), THINR=join("%.1f" % v for v in thin_ring), EMINE="−%.8f" % -mine, XMINE="%.1f" % known["memory_length"], XWIDE="%.1f" % wide["memory_length"], RINGS=join("%.3f" % v for v in turn),
    NECKSOLID="second", NECKTHIN="third", WAYS=len(least), WAYSLEAST="%.2f" % (int(100 * min(least)) / 100),
)
X = open(os.path.join(F, "rw_note_template.txt"), encoding="utf-8").read()
for x, y in R_.items():
    X = X.replace("<<%s>>" % x, str(y))
assert "<<" not in X, X[X.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n")
print("written", len(X.split("\n")), "lines,", len(X.split()), "words")
