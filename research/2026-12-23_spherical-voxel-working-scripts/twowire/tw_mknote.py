"""Fills the result note of the step on a line as a pair of wires from the saved outputs in this folder, and refuses if any fixed line's
verdict no longer follows from them. Usage: tw_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import glob, json, math, os, re, sys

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


def two_states(d):
    """Has the end two states that running time backward exchanges? Yes only if the line settles in one free state."""
    return d["reads_same_backward"] > .9999 and d["mark_left_after_two_pieces"] < .95 and d["backward_twice"] < -.9999


def none(d):
    return d["reads_same_backward"] > .9999 and d["mark_left_after_two_pieces"] < .95 and d["backward_twice"] > .9999


# Q422
L = ALL("links_*")
rows = [r for d in L for r in d["rows"]]
assert sorted(r["line"] for r in rows) == list(range(100))
assert all(sum(d[k] for d in L) == 100 for k in ("lines", "flat_as_twists", "with_crossings_as_added", "inner_unchanged", "end_differs_by_one"))
assert all(r["flat"] == r["full_twists"] and set(r["inner_turned"]) == {r["links"]} and len(r["inner_turned"]) == 12 and r["end_turned_right_and_left"][0] - r["end_turned_right_and_left"][1] == 1 for r in rows)
twist, odd = [r["full_twists"] for r in rows], sum(r["full_twists"] % 2 for r in rows)
# Q423
C = {(d["crossing_over_turning"], d["reversing_over_cut"]): d for d in ALL("corners_*")}
assert set(C) == {(.9, .9), (1.1, .9), (.9, 1.1), (1.1, 1.1)}
by_head = ((1 - .81) * (1 - 1 / 1.21)) ** .125
sense, hand = abs(C[1.1, .9]["sense"][0]), abs(C[.9, 1.1]["hand"][0])
assert two_states(C[.9, .9]) and none(C[1.1, 1.1]) and abs(sense - .65) < .05 and abs(hand - .65) < .05 and max(abs(sense - by_head), abs(hand - by_head)) < 1e-4
assert all(max(map(abs, C[k][q])) < 1e-6 for k, q in (((.9, .9), "sense"), ((.9, .9), "hand"), ((1.1, 1.1), "sense"), ((1.1, 1.1), "hand"), ((1.1, .9), "hand"), ((.9, 1.1), "sense")))
# Q424
S = {w: ALL("small_%s_*_24" % w) for w in ("current", "charge")}
O = {w: [r for d in ALL("open_%s_*" % w) for r in d["rows"]] for w in S}
assert all(sorted(d["seed"] for d in S[w]) == list(range(20)) and {d["size"] for d in S[w]} == {.25} and sorted(r["seed"] for r in O[w]) == list(range(20)) for w in S)
assert all(two_states(d) for d in S["current"]) and all(none(d) for d in S["charge"])
near, wide = [r["spread_over_gap"] for r in O["current"]], [r["spread_over_gap"] for r in O["charge"]]
apart = sum(v > .01 for v in wide)
assert max(near) < .01 and apart >= 18
# stronger disturbances, added after
D = {z: ALL("small_current_*_24_size_%s" % n) for z, n in ((.5, "0p50"), (1, "1p00"), (2, "2p00"), (4, "4p00"), (8, "8p00"))}
assert all(len(v) == 10 and {d["size"] for d in v} == {z} for z, v in D.items())
kept = {z: sum(two_states(d) for d in v) for z, v in D.items()}
assert kept == {.5: 10, 1: 10, 2: 10, 4: 2, 8: 0}
# Q425
free = {(r, k): J("limp_%s_0p00_%d" % (r, k)) for r in ("0p80", "1p10") for k in (16, 24, 32, 48, 64)}
flat = {d["root_of_stiffness_times_inertia"]: d for d in ALL("limp_*_1p00_24")}
assert all(d["inner_backward_twice"] > .9999 and d["share_of_largest_turn"] < 1e-3 for d in list(free.values()) + list(flat.values()))


def for_all_states(r):
    """The slowest fading rate where it closes up with the next one: a straight line through the readings with 48 and 64 states kept."""
    (a, b), (c, d) = [free[r, k]["fading_per_piece"] for k in (48, 64)]
    return c - (d - c) * (a - c) / ((b - a) - (d - c))


rate, lost = for_all_states("0p80"), for_all_states("1p10")
assert .035 < rate < .055 and abs(lost) < .002 and all(free[r, k]["reads_same_backward"] > .9999 for r in ("0p80", "1p10") for k in (48, 64))
assert set(flat) == {.4, .45, .48, .5, .51, .52, .7}
side = {r: d["side_frozen"][0] for r, d in flat.items()}
assert max(side[.4], side[.45]) < 1e-3 and flat[.4]["reads_same_backward"] > .9999 and flat[.45]["reads_same_backward"] > .9999 and .01 < side[.48] < .2 and side[.7] > .7 and side[.5] < side[.51] < side[.52] < side[.7]
change = [(b - q * a) / (1 - q) for a, b in ((.5, .51), (.5, .52), (.51, .52)) for q in [(side[b] / side[a]) ** 8]]
assert max(change) - min(change) < .002 and .48 < min(change) < .5
# Q426
E = J("tie")
yes, stiff, charge = [E[k] for k in ("currents, can turn over", "currents, cannot turn over", "charges, can turn over")]
assert all(e["draws"] == 200 for e in E.values()) and yes["first_order_link_over_hop"]["least"] > 1e-3 and max(e["first_order_link_over_hop"]["most"] for e in (stiff, charge)) < 1e-10
assert max(e["directions_not_alike_two_lowest_apart"]["most"] for e in (yes, stiff)) < 1e-9 < .1 < charge["directions_not_alike_two_lowest_apart"]["least"]
# Q427
W = J("walk")
ways = {(s["to_the_right"], s["on_the_gap_side"]): (s["half_turns_by_the_right_hand"], s["moves_left_by"]) for s in W["steps"]}
assert ways == {(True, True): (1, -1), (True, False): (-1, -1), (False, True): (-1, 1), (False, False): (1, 1)}
pairs, chosen = W["rows"][:20], {(r["gap_side"], r["voxel_side"]): r for r in W["rows"][20:]}
assert len(W["rows"]) == 23 and set(chosen) == {(.7, .7), (.7, -.7), (.7, 0)}
worst = max(r["worst_off"] for r in pairs)
assert worst < .01 and all(abs(r["turns_of_the_state"] + 1) < 1e-6 for r in pairs) and chosen[.7, .7]["found_most"] < 1e-12 and chosen[.7, -.7]["worst_off"] < .01 and abs(chosen[.7, -.7]["expected"] - 1.4 * .03) < 1e-12
short = {r["wavenumber_times_width"]: r for r in W["short_waves_without_sliding"]}
assert all(abs(r[k] - r["expected"]) < .003 for r in short.values() for k in ("found_least", "found_most")) and max(r["found_most"] for r in short.values()) == short[1.841]["found_most"]
# Q428
G = J("light")
closed, opened = max(g["closed_largest_difference"] for g in G), min(g["open_lowest_is_lower_without_the_rule_by_at_least"] for g in G)
price = [g["closed_lowest_is_lower_without_the_rule_if_a_crossing_can_turn_into_a_cut"] for g in G]
assert [(g["pieces"], g["draws"]) for g in G] == [(3, 20), (4, 20), (5, 20)] and closed < 1e-9 and opened > 0 and min(p["least"] for p in price) > 0 and {p["strength"] for p in price} == {.2}
assert [g["closed_largest_difference"] for g in G[1:]] == [0, 0]
# the rough estimates of section 4 and 8: two thin wires, spacing over radius from e to e^4
alpha = 1 / 137.036
for log in (1, 4):
    charge_a_width, fluxoid_a_square = alpha * log / 2, math.pi ** 2 / (32 * alpha * log)
    assert .003 < charge_a_width < .02 and fluxoid_a_square > 10 and .14 < math.sqrt(.96 / fluxoid_a_square) < .31
assert 2e-15 < 1.602e-19 * 2.998e8 * 5e-28 / 9.274e-24 < 3e-15

V = {
    "Q422": "**Holds** on all 100 lines, for every count in it. The lines have %d to %d corners. Lying flat they carry %s to %s full twists, an odd number on %d of them. As drawn they have up to %d crossings." % (min(r["corners"] for r in rows), max(r["corners"] for r in rows), ("%d" % min(twist)).replace("-", "−"), max(twist), odd, max(r["crossings"] for r in rows)),
    "Q423": "**Holds in all four corners.** What is frozen is %.4f of its full size for the sense and %.4f for the hand." % (sense, hand),
    "Q424": "**Holds.** With currents the minus stays in 20 draws of 20, and the four lowest levels of an open line lie within %s of the gap above them. With charges it is a plus in 20 of 20, and the four levels spread over %.2f to %.2f of the gap, more than a hundredth in %d of 20." % (sci(max(near)), min(wide), max(wide), apart),
    "Q425": "**Holds in all four places.** No preferred side: at 0.8 the inner pieces settle in one free state, and a mark made on the line fades over about %d pieces. At 1.1 it does not fade: its rate, carried on to all states, is %s a piece and not to be told from nought. Twist waves then run along the whole line, and no end stands by itself. Flat preferred: free at 0.4, and at 0.7 frozen on one side to %.2f of its full size." % (round(1 / rate), sci(abs(lost)), side[.7]),
    "Q426": "**Holds.** With currents and a strip that can turn over, the link is %.2f to %.2f of the hop's size, in 200 draws of 200. If the strip cannot turn over, or if charges tell the edges apart, it is %s at the most. With the six directions no longer alike the two lowest levels agree to %s with currents. With charges they are at least %.1f apart, where the random terms have entries of size one." % (yes["first_order_link_over_hop"]["least"], yes["first_order_link_over_hop"]["most"], sci(max(e["first_order_link_over_hop"]["most"] for e in (stiff, charge))), sci(max(e["directions_not_alike_two_lowest_apart"]["most"] for e in (yes, stiff))), int(10 * charge["directions_not_alike_two_lowest_apart"]["least"]) / 10),
    "Q427": "**Holds.** For 20 pairs and 100 directions each the worst is off by %.3f per cent, at a wave 200 widths long. The state turns once round. At a = b the two levels agree to %s. *Added after:* where the two sides count opposite, b = −a, the two add." % (100 * worst, sci(chosen[.7, .7]["found_most"])),
    "Q428": "**Holds.** The closed lines agree to %s. The open ones lie lower without the rule by at least %.2f of the largest strength." % (sci(closed), int(100 * opened) / 100),
}
assert abs(2 * math.pi / W["wavenumber_times_width"] - 209) < 1
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 7 and not V

corners = ["| 0.9 | 0.9 | **Two states,** which running time backward exchanges |", "| 1.1 | 0.9 | No pair. All currents are frozen one way round, to %.3f of full size |" % sense,
           "| 0.9 | 1.1 | No pair. All crossings are frozen to one hand, to %.3f of full size |" % hand, "| 1.1 | 1.1 | Nothing |"]
limp = ["| nothing | 0.8 | **two states** |", "| nothing | 1.1 | lost: twist waves run along the whole line |", "| one turning unit of a piece | 0.4 and 0.45 | **two states** |", "| one turning unit | 0.48 | too close to the change to settle |",
        "| one turning unit | 0.50, 0.51 and 0.52 | lost: the strip is frozen on one side, to %s of full size |" % join("%.2f" % side[r] for r in (.5, .51, .52)), "| one turning unit | 0.7 | lost, frozen to %.2f |" % side[.7]]
sizes = ["| 0.25 (Q424) | 20 of 20 |", "| 0.5, 1 and 2 | 10 of 10 each |", "| 4 | %d of 10 |" % kept[4], "| 8 | none of 10 |"]

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
twist_note, rows_note = one("2026-12-24_half-spin-and-exclusion-both-come*_result.md"), one("2026-12-24_a-row-of-touching-voxels*_result.md")
src = [
    (twist_note, "It is a second yes or no: whether running time backward twice counts minus for an end."),
    (rows_note, "Running time backward swaps the two edges. That is the strip turned over, half a twist."),
    (rows_note, "a strip that lies flat on the surface cannot turn over without leaving it."),
    (live, "What ties an electron's spin to its motion?"),
    (live, "Trading voxels for gaps turns every level into its opposite"),
    (live, "A single wave of the electron's kind lives only on a wall between two media that send it back half a turn"),
    (live, "May a voxel's surface have a thickness, so that a wave can sit at a depth in it?"),
]
R_ = dict(
    CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), CORNERS="\n".join(corners), LIMP="\n".join(limp), SIZES="\n".join(sizes),
    SOURCES="\n".join('- `%s`:%d: "%s"' % (f, find(f, x), x) for f, x in src),
    FREEZE="%.2f" % (sum(change) / 3), TOP="%.2f" % short[1.841]["found_most"], NOUGHT="%.4f" % short[3.832]["found_most"],
    PRICELEAST="%.2f" % min(p["least"] for p in price), PRICEMOST="%.2f" % max(p["most"] for p in price),
    BYHEAD="%.4f" % by_head, FROZENSIZE="%.4f and %.4f" % (sense, hand), RUNS=len(glob.glob(os.path.join(F, "*.json"))),
)
X = open(os.path.join(F, "tw_note_template.txt"), encoding="utf-8").read()
for x, y in R_.items():
    assert "<<%s>>" % x in X, x
    X = X.replace("<<%s>>" % x, str(y))
assert "<<" not in X, X[X.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n")
print("written", len(X.split("\n")), "lines,", len(X.split()), "words")
