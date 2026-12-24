"""Fills the result note of the step that put the ripple in and checked the list, from the saved outputs in this folder.
Usage: check_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); re_, z, fa, me, la, lb, lc = J("rest"), J("zone"), J("fast"), J("measured"), J("light_a"), J("light_b"), J("light_c")
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
M = ("0.02", "0.01", "0.005"); el, po = [re_[m]["electron"] for m in M], [re_[m]["positron"] for m in M]; tie = lambda s: [x["rest_energy_over_inertia_speed_squared"] for x in s]; hg = lambda s: [abs(x["half_g"][0][0]) for x in s]; wt = lambda s: [x["worst_from_two"] for x in s]
assert max(re_[m][k] for m in M for k in ("alike_above", "alike_below")) < 1e-9 and max(x["uneven_by_direction"] for x in el + po) < 1e-8
for s in (el, po):
    d = [abs(t - 1) for t in tie(s)]; g = wt(s); assert all(a < 2 * re_[m]["R"] for a, m in zip(d, M)) and all(a < 2 * re_[m]["R"] for a, m in zip(g, M)) and d[0] / d[1] > 1.8 and d[1] / d[2] > 1.8 and g[0] / g[1] > 1.8 and g[1] / g[2] > 1.8
for v in z["zone"].values():
    for w in v.values(): assert w["starts_that_reach_it"] == 24 and w["farthest_of_these_from_the_meeting"] < 1e-6 and not w["other_ends"]
assert fa["fastest_electron_less_slowest_light"][1] < -.1 and me["over_0.01_MHz"] > 1000 and me["magnet_over_allowed"] > 1000 and me["lithium_holds_its_third_by_eV"] > 20 and lb["answer to an even contact angle, 16 a side"] < 1e-9 and re_["level up and down by 0.02"]["half_gap"] < 1e-9
big, co = me["at a grain of 5e-28 m"], me["at a grain of 7.5e-32 m"]; rg = lambda a: "%.2f to %.2f" % tuple(sorted(abs(x) for x in a))
V = dict(Q107="**Holds,** to 1 part in $10^{12}$, with the ripple on the contacts only.", Q108="**Holds.** All 24 searches of each level, from a grid of 8,000 places, end at the one meeting.", Q109="**Holds.** Off by %s at $R=0.02$ and four times less at each halving." % sci(1 - tie(el)[0]), Q110="**Holds.** Off by half of $R$, in opposite senses for the two; %s of itself for the electron at a grain of $5\\times10^{-28}$ m." % sci(big["magnet_moves_by"]),
         Q111="**Holds.** The fastest electron or positron is behind the slowest light by %s of the square of momentum times grain." % rg(fa["fastest_electron_less_slowest_light"]), Q112="**Holds.** %.0f MHz, some %s times what is allowed at 0.01 MHz; and %s in the magnet, some %s times." % (me["three_more_move_lamb_MHz"], "{:,.0f}".format(round(me["over_0.01_MHz"], -2)), sci(me["three_more_move_magnet_by"]), "{:,.0f}".format(round(me["magnet_over_allowed"], -4))),
         Q113="**Holds.** %.0f eV." % me["lithium_holds_its_third_by_eV"], Q114="**Holds** (*bookkeeping*).", Q115="**Holds** (*bookkeeping*). The sum falls about sevenfold for every four points a side: %s at 36 a side with a ripple of 0.3, a hair over the mark and still falling, and %s at 16 with a ripple of 1." % (sci(lc["answer to an even contact angle, 36 a side"], 2), sci(lb["answer to an even contact angle, 16 a side"])))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 9
g_ = [(one("2026-12-24_nothing-in-the-medium-sets*_result.md"), "with the extra hop"), (one("2026-12-24_a-twist-at-every-contact-makes*_result.md"), "It doubles the copies, from two to four."), (one("2026-12-23_linking-the-two-hands*_result.md"), "So on these nets the second copy is a second electron"), (one("2026-12-24_a-standing-wave-can-make*_result.md"), "The ripple needs a stiffness of its own")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "check_note_template.txt"), encoding="utf-8").read(); six, five = "%.6f", "%.5f"
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, LI="%.0f" % me["lithium_holds_its_third_by_eV"], LAMB="%.0f" % me["three_more_move_lamb_MHz"], HEAVY="{:,.0f}".format(round(me["by_search_in_electrons"], -4)), SPEED="a part in $2\\times10^{18}$", MAG=sci(big["magnet_moves_by"]), EL=rg(fa["electron_term"]), PO=rg(fa["positron_term"]), LT=rg(fa["light_term"]), RF=sci(co["rest_energy_in_hops"]), MOV=sci(me["three_more_move_magnet_by"]), L2="%.1f" % -me["lithium_two_in_the_lowest_orbit_eV"], L2M="%.1f" % -me["same_measured_eV"], ONE="%.1f" % -me["one_copy_screens_2S_by_MHz"])
for i in range(3): R.update({"T%d" % (i + 1): six % tie(el)[i], "P%d" % (i + 1): six % tie(po)[i], "G%d" % (i + 1): five % hg(el)[i], "H%d" % (i + 1): five % hg(po)[i]})
assert 2e18 < 1 / me["speeds_equal_to"] < 3e18
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
