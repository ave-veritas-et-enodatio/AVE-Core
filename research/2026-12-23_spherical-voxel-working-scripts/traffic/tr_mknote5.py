"""Fills the result note on the loop between light's loads and light's line from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: tr_mknote5.py <clock> <out>"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
clock, target = sys.argv[1:3]
import tr_loop as T                                          # noqa: E402  (Between and settle, for the tables' shortcut beside the full loop)

load = lambda name: json.load(open(os.path.join(HERE, "out", "loop_" + name + ".json")))
pc = lambda x, n=0: "%.*f" % (n, 100 * x)
least, usual, blocks, back, inprint = load("least"), load("check_usual"), load("check_blocks_10.6"), load("check_back_4"), load("check_print_4")
ring = {s: load("check_exact_" + s) for s in ("0", ".5", "1")}
full, ours = load("full_ports_1_10.6"), load("full_ports_1_13.56")
store, spin = load("dial_store"), load("dial_tied")
sheet = json.load(open(os.path.join(HERE, "..", "barrier", "out", "sheet.json")))
QUIET, STILL, MOVING, NOBACK = "1/137 asks for, quiet waves", "closed, still", "closed, moving", "no way back, "
main = least["ports_1"]
WINDOW, LINE, LAB = (11.5, 15.6), T.LINE, 137.036
V = {}
of = lambda key, how: least[key][how]["all"]
pair = lambda key, how=(STILL, MOVING), what="all", f="%.1f": " and ".join(f % least[key][h][what] if least[key][h][what] else "none" for h in how)

# ---------------------------------------------------------------- the lines
u = usual["at 30 kinds"]
x30, over, strong = u["square through a ring"], u["over the edge of a plain line, 0.4945"], u["one over light's strength, wave of eight steps"]
assert 1.7 < x30 < 2 and 3.5 < over < 4 and 5 < strong < 12
V["Q1344"] = "**Misses both numbers by a little, and the sense stands.** %.2f square radians, %.1f times what a plain line bears." % (x30, over)
V["Q1345"] = "**Holds.** %.1f." % strong

mean = {s: {r["kinds"]: r["mean of the ring"] for r in ring[s]["solved"]} for s in ring}
loss = lambda s, k: .25 - mean[s][k]
bare = loss("0", 8) / loss("0", 16)
rule = 4 * ring["1"]["rule, over the number of kinds"]       # four times the loss, times the number of kinds, for many kinds
big = [k for k in mean["1"] if k >= 24]
fit = np.linalg.lstsq(np.array([[1 / k, 1 / k ** 2] for k in big]), [4 * loss("1", k) for k in big], rcond=None)[0][0]
assert loss("0", 8) < 0 and loss("0", 16) < 0 and bare > 2.3 and loss("1", 16) > loss("1", 8) and .85 < fit / rule < 1.1, (fit, rule)
V["Q1346"] = ("**Fails in its number, and the sense stands.** With no store at all the noise takes nothing: the ring's mean lies %.4f above its quiet value with 8 kinds and %.4f with 16. With a store of one hop it takes %.4f and %.4f, "
              "so it does not fall yet. The fall as one over the count sets in at some 20 kinds.") % (-loss("0", 8), -loss("0", 16), loss("1", 8), loss("1", 16))

need, asked = (of("ports_1", STILL), of("ports_1", MOVING)), main[QUIET]
alone = [main[h]["left electron"] for h in (STILL, MOVING)]
plain = [main[NOBACK + h]["all"] for h in ("still", "moving")]
assert not any(WINDOW[0] <= n <= WINDOW[1] for n in need) and 9.5 < min(need) and max(need) < 11.5 and all(5 < n < 8 for n in plain) and min(alone) > 5
V["Q1347"] = "**Fails in its numbers, and the miss stands.** All 24 kinds need %.1f and %.1f waves (noise standing still, motion allowed for), the electron alone %.1f and %.1f. Without the way back it would be %.1f and %.1f, as I had it by head. So it is a miss by a quarter and not by a factor of two." % (*need, *alone, *plain)

one, two, half = (least["trial_" + s] for s in ("1", "2", "0.5"))
assert min(of("trial_1", STILL), of("trial_1", MOVING) or 99) > 24 and min(of("trial_2", STILL), of("trial_2", MOVING)) > 17 and half[STILL]["all"] is None and half[MOVING]["all"] is None
V["Q1348"] = "**Fails, but for its last clause.** At one hop the twisted sort needs %s waves, about twice the %.1f that 1/137 asks for. At two hops it needs %s, against %.1f. With steps of half a hop no count up to 50 does it." % (
    pair("trial_1").replace("none", "more than 40"), one[QUIET] + 1e-6, pair("trial_2"), two[QUIET])

S = (.5, .7, .75, 1., 1.5, 2.)
key = lambda s: "ports_%g" % s
gap = {h: [of(key(s), h) - least[key(s)][QUIET] for s in S] for h in (STILL, MOVING)}


def crossing(d):
    """Where the two counts are equal, between two strengths next to each other, in one over the strength."""
    i = [i for i in range(len(S) - 1) if d[i] * d[i + 1] < 0]
    assert len(i) == 1
    i = i[0]
    return 1 / (1 / S[i] + (1 / S[i + 1] - 1 / S[i]) * d[i] / (d[i] - d[i + 1]))


meet = [crossing(gap[h]) for h in (STILL, MOVING)]
part = {s: [abs(of(key(s), h) / least[key(s)][QUIET] - 1) for h in (STILL, MOVING)] for s in S}
assert max(part[.75]) < .15 and all(min(part[s]) > .15 for s in (.5, 1., 1.5, 2.))
best = {float(v): x["all"] for v, x in store.items() if v != "seconds"}
low = min(x for x in best.values() if x)
assert 3 < low < 6 and low == best[.95] and all(.6 < m < .75 for m in meet)
inside = all(.3 < m < .7 for m in meet)
V["Q1349"] = "**Holds in %s of four parts.** The two counts meet once, at %.2f of a hop by either reading%s. At three quarters of a hop they are still only %s per cent apart, so my third part fails. With the wave's store at 3.05 hops in place of four, close to where a row has no light half even on a quiet line, %.1f waves close the loop." % (
    "three" if inside else "two", np.mean(meet), "" if inside else ", just outside my range", pc(np.mean(part[.75])), low)

at = {h: main[h]["at the least count"] for h in (STILL, MOVING)}
here = {h: main[h]["where 1/137 asks, quiet waves"] for h in (STILL, MOVING)}
gain, now = [at[h]["gain"] for h in (STILL, MOVING)], [here[h]["gain"] for h in (STILL, MOVING)]
light = max(full["light's own line, square through a ring"].values())
away = [main[h]["runs away below"] for h in (STILL, MOVING)]
assert .4 < min(gain) and max(gain) < .65 and .15 < min(now) and max(now) < .4 and light < x30 / 3 and max(away) < min(need)
V["Q1350"] = "**Fails in its numbers, and the rest holds.** A small extra jitter comes back %.2f and %.2f times as large at the least count, and %.2f and %.2f times at 13.6 waves. Nothing sudden happens above the least count. Light's own line jitters by %.2f square radians there and stays free until the loads let go, under %.1f and %.1f waves." % (*gain, *now, light, *away)

quiet, noisy = at[STILL]["the same, quiet waves"], [at[h]["one over light's strength"] for h in (STILL, MOVING)]
ends = min(noisy + [quiet]), max(noisy + [quiet])
assert 70 < ends[0] < ends[1] < 90
V["Q1351"] = "**Fails in its number, and the ceiling stands.** %.0f as long as the noise's work on the loads is left out, %.0f to %.0f with it. So the ceiling is %.1f to %.1f times our strength and not two." % (quiet, min(noisy), max(noisy), LINE / ends[1], LINE / ends[0])

# ---------------------------------------------------------------- the rest of the numbers
span = lambda x, f="%.1f": f % min(x) if f % min(x) == f % max(x) else "%s to %s" % (f % min(x), f % max(x))
db = [-20 * math.log10(g) for g in now]
pushed = [n for h in (STILL, MOVING) for n in main[h]["all, with color's noise larger by"].values()]
short = [inprint[b]["in print over drawn"]["three real colors"] for b in ("5.7", "6.0", "6.2")]
other = [load("check_print_3")[b]["in print over drawn"]["three real colors"] for b in ("5.7", "6.0", "6.2")]
assert np.allclose([min(short), max(short)], T.PULL, atol=.01) and np.allclose(short, other, atol=.02) and short == sorted(short)[::-1], (short, other)
full_pull = {s: [n for h in (STILL, MOVING) for n in least[key(s)][h]["all, with color's noise larger by"].values()] for s in S}
meet_pull = [crossing([least[key(s)][h]["all, with color's noise larger by"][str(f)] - least[key(s)][QUIET] for s in S]) for h in (STILL, MOVING) for f in T.PULL]
assert WINDOW[0] < min(pushed) < asked < max(pushed) < WINDOW[1] and all(min(abs(n / least[key(s)][QUIET] - 1) for n in full_pull[s]) > .15 for s in (.5, 1.5, 2.)), (pushed, full_pull)
table = load("table_ports_1")
soft = [table["10"]["ring out"][table["10"]["X"].index(x)] / table["10"]["ring out"][0] for x in (1., 2.)]
edge, motion = load("edge_ports_1"), load("motion_ports_1")
bears = [e["bears"] for e in edge.values()]
STRENGTH = (.3552, .2467, .2144)                             # color's at one step for the three cases, table 1 of arXiv:hep-lat/9209022
little = [1 + a * np.dot(STRENGTH, np.array(short) - 1) / np.dot(STRENGTH, STRENGTH) for a in (1 / 40, 1 / 30)]
i = 0 if edge["10"]["end"] == "t = 0" else 1
r0 = table["10"]["ring for one wave"]
push = motion["at t = 0 and pi: carried, blur, push, and carried and blur standing still"][i]
first = abs(edge["10"]["room"][i]) / (abs(push[3] + push[4]) / r0)
b = T.Between("ports", 1.)
tables = T.settle(full["N"], b)[0]["Q"]
r_, tied, w = T.settings("ports", 1., need[0])
hop = 1.973269804e-16 / 3.5e-29 / (4 * T.settings("ports", 1., 10.6)[1] / 3)
MANY = {"Q": 18, "L": 6, "u": 9, "d": 9, "e": 3}
give = full["what a contact's crossing gives up"]
bill = 2 * full["N"] * full["crossing at rest"] * sum(n * give[j] for j, n in MANY.items())
ledger = sheet["filled levels under nought, for a voxel and its gap"]["ports"]["GeV"]
fine = asked - (LINE - 110) / (16 * T.settings("ports", 1., asked)[2])
power = lambda x: "$%s\\times10^{%d}$" % ("%.1f" % (x / 10 ** math.floor(math.log10(x))), math.floor(math.log10(x)))
ratio = [(s + LAB - LINE) / 2 for s in ends]
tie_ = {float(v): x["all"] for v, x in spin.items() if v != "seconds"}
softens = back["ring out over ring at rest"]
assert min(softens[:3]) > .9 and max(softens[3:]) > 5 and abs(full["noise, round by round"][-1]["Q"] - full["noise, round by round"][-2]["Q"]) < .02
drawn = [inprint[b_]["three real colors"]["off by"] for b_ in ("5.7", "6.0", "6.2")]
real = [inprint[b_]["off by, in print"] for b_ in ("5.7", "6.0", "6.2")]
F = dict(clock=clock, x_need="%.1f" % at[STILL]["noise"]["Q"], deg_need="%.0f" % math.degrees(at[STILL]["noise"]["Q"] ** .5), alone="%.0f to %.0f" % (min(alone), max(alone)), need="%.0f to %.0f" % (math.floor(min(need)), math.ceil(max(need))),
         need_still="%.1f" % need[0], need_moving="%.1f" % need[1], win_lo="11.5", win_hi="15.6", asked="%.1f" % asked, meet="%.2f" % np.mean(meet), meet_pull=span(meet_pull, "%.1f") + " hop", part_half=pc(np.mean(part[.5])), part_2=pc(np.mean(part[2.])),
         short_lo="%.1f" % min(short), short_hi="%.1f" % max(short), pushed=span(pushed), s_lo="%.0f" % ends[0], s_hi="%.0f" % ends[1], line="%.0f" % LINE, cap_lo="%.1f" % (LINE / ends[1]), cap_hi="%.1f" % (LINE / ends[0]), r_lo="%.0f" % ratio[0], r_hi="%.0f" % ratio[1],
         gain_ours=span(now, "%.2f"), margin=span(db, "%.0f"), gain_need=span(gain, "%.2f"), away=span(away), draws="24", bear_lo="%.1f" % min(bears), bear_hi="%.1f" % max(bears), soft_1="%.2f" % soft[0], soft_2="%.2f" % soft[1],
         twist_2=pc(max(abs(of("trial_2", h) / two[QUIET] - 1) for h in (STILL, MOVING))), asked_noise="%.1f and %.1f" % tuple(main[h]["1/137 asks for"] for h in (STILL, MOVING)), asked_fine="%.1f" % fine, tied="%.2f times the least one" % tied,
         tied_lo="%.1f" % tie_[-.15], tied_hi="%.1f" % tie_[.15], s_half="%.1f" % of("ports_0.5", STILL), s_2="%.1f" % of("ports_2", STILL), store_line="%.1f at 3.7 hops, %.1f at 3.4 and %.1f at 3.1" % (best[.3], best[.6], best[.9]), dial_main="%.1f" % best[0.], twist_1="%.0f" % of("trial_1", STILL),
         exact_one=pc(fit / rule) + " per cent", mot_bal="%.2f" % motion["balance"], mot_line="%.2f" % motion["line"], first_bear="%.1f" % first, bear_need="%.1f" % at[STILL]["bears"], big_bear="%.2f" % blocks["128 voxels"]["a light half bears"],
         small_bear="%.2f" % blocks["54 voxels"]["a light half bears"], color_bear="%.2f" % blocks["54 voxels, three real colors"]["a light half bears"], full_x="%.2f" % full["noise, round by round"][-1]["Q"], full_n="%.1f" % full["N"], short_x="%.2f" % tables, full_keep="%d" % full["of them with a light half"],
         full_light=span(full["light's own line, square through a ring"].values(), "%.2f"), print_mine=", ".join("%.2f" % x for x in drawn[:2]) + " and %.2f" % drawn[2], print_real=", ".join("%.2f" % x for x in real[:2]) + " and %.2f" % real[2],
         usual_soft=", ".join("%.2f" % x for x in softens[:2]) + " and %.2f" % softens[2], usual_x="%.1f" % x30, hop_gev=power(hop), give_lo=pc(min(give.values()), 1), give_hi=pc(max(give.values()), 1), give_hops="%.0f" % bill, give_gev=power(bill * hop), filled=power(ledger), known="%.0f" % (LAB - LINE),
         small="%.1f" % np.mean([T.cut(lambda N: T.keeps(N, b, T.SORTS, *h, True, f), 1.5, 20) - T.cut(lambda N: T.keeps(N, b, T.SORTS, *h), 1.5, 20) for h in ((1., 1.), (motion["line"], motion["balance"])) for f in little]), small_f=span([100 * (f - 1) for f in little], "%.0f"),
         )
assert max(usual["answer to an angle that is no field"], back["answer to an angle that is no field"]) < 1e-15 and max(z["misfit of the curves"] for k, z in least.items() if k != "seconds") < 1e-3

NAMES = {"Q": "left quark", "L": "left electron, neutrino", "u": "right up", "d": "right down", "e": "right electron"}
rows = []
for name, x in (("the least count", at[STILL]), ("where 1/137 asks, quiet waves", here[STILL]), ("where 1/137 asks, in this noise", main[STILL]["where 1/137 asks"])):
    rows.append("| %s | %.1f | %s | %.2f | %.2f | %.0f, and %.0f in this noise |" % (name, x["N"], " | ".join("%.2f" % x["noise"][j] for j in "QudLe"), x["bears"], x["gain"], x["the same, quiet waves"], x["one over light's strength"]))
F["table_loop"] = "\n".join(["| at | waves | " + " | ".join(NAMES[j] for j in "QudLe") + " | a light half bears | gain | one over light's strength, quiet waves |", "|---|" + "---|" * 9] + rows)
show = lambda x: "%.1f" % x if x else "none up to %d"
rows = []
for k, name in [(key(s), "even, %s%s" % (dict(zip(S, ("half a hop", "0.7 hop", "three quarters", "**one hop, the main case**", "one and a half", "two hops")))[s], "")) for s in S] + [("plain_1", "even, one hop, all inside the voxel"), ("trial_0.5", "twisted, half a hop"), ("trial_1", "twisted, one hop"), ("trial_2", "twisted, two hops")]:
    z = least[k]
    top = 1.25 * max(T.COUNTS[k.split("_")[0]][float(k.split("_")[1])])
    cell = lambda how, what: " / ".join("%.1f" % z[h][what] if z[h][what] else "none to %.0f" % top for h in how)
    more = [n for h in (STILL, MOVING) for n in z[h]["all, with color's noise larger by"].values()]
    rows.append("| %s | %s | %s%s%s | %s | %s | %.1f |" % (name, cell((NOBACK + "still", NOBACK + "moving"), "all"), "**" if k == "ports_1" else "", cell((STILL, MOVING), "all"), "**" if k == "ports_1" else "", span(more) if all(more) else "none to %.0f" % top, cell((STILL, MOVING), "runs away below"), z[QUIET] + 1e-6))
F["table_counts"] = "\n".join(["| sort, strength of a step | without the way back | **least count** | with color's pull in full | runs away under | 1/137 asks for |", "|---|---|---|---|---|---|"] + rows)

up = os.path.join(HERE, "..", "..")
pre = "".join(open(os.path.join(up, f)).read() for f in os.listdir(up) if f.startswith("2026-12-25_closing-the-loop") and f.endswith("_prereg.md"))
lines = re.findall(r'^- (Q13\d\d): ("[^"]*")', pre, re.M)
assert [n for n, _ in lines] == ["Q%d" % n for n in range(1344, 1352)] and set(V) == {n for n, _ in lines}
F["lines"] = "\n".join("- Frozen (%s): %s %s" % (n, words, V[n]) for n, words in lines)
text = open(os.path.join(HERE, "tr_note5_template.txt")).read()
for a, x in F.items():
    assert "{{%s}}" % a in text, a
    text = text.replace("{{%s}}" % a, x)
missing = re.findall(r"\{\{.*?\}\}", text)
assert not missing, missing
open(target, "w").write(text.replace("\\\\times", "\\times"))
print(json.dumps({a: x for a, x in F.items() if a not in ("lines", "table_loop", "table_counts")}, indent=0))
print(F["table_loop"], F["table_counts"], F["lines"], sep="\n\n")
