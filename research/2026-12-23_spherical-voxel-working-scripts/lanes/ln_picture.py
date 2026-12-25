"""Picture: a contact's strength against the rate at which lines swap lanes. Usage: ln_picture.py <folder> <out>"""
import json, os, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, sys.argv[1]); from ln_work import Contact, row, bundle
F, out = sys.argv[1:3]; E = json.load(open(os.path.join(F, "endless.json"))); J = E["light's stiffness, and what is left of it"][1]; ink, soft, one, two = "#191919", "#666666", "#257de0", "#eb6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, x = plt.subplots(figsize=(8.4, 4.7)); f.patch.set_facecolor("#ffffff")
for C, name, col, label, at, ha in ((Contact(row(40)), "row of 40", one, "40 lanes in a row", (.195, .56), "left"), (Contact(bundle(3)), "bundle of 37", two, "37 lanes in a bundle", (.147, .42), "right")):
    g0 = E["limits"][name]["alone"]; g = np.linspace(0, g0 * .9995, 40); s = [C.least(a, J, 4)[0] for a in g]; x.plot(g, s, color=col, lw=2); x.plot([g0, g0], [s[-1], 0], color=col, lw=2, ls=(0, (2, 2))); x.plot([g0, .27], [0, 0], color=col, lw=2); x.text(*at, label, color=ink, ha=ha, va="center")
x.set_xlim(0, .27); x.set_ylim(-.03, 1.08); x.set_yticks([0, .25, .5, .75, 1]); x.grid(True, axis="y", color="#ecebe6", lw=.8); x.set_axisbelow(True)
for s in ("top", "right"): x.spines[s].set_visible(False)
for s in ("left", "bottom"): x.spines[s].set_color("#c9c8c2")
x.tick_params(colors=soft, length=3); x.set_xlabel("How readily lines swap lanes (an end sliding one grain = 1)", color=ink); x.set_ylabel("Strength left on the contact", color=ink)
f.suptitle("Lines may swap lanes a little.\nPast a limit the contact gives way all at once", x=.03, y=.98, ha="left", color=ink, fontsize=13)
f.text(.03, .012, "Cubic grain, light at 1/137, light's pull alone. A simple sum, checked on one small ring.", color=soft, fontsize=9); f.tight_layout(rect=(.005, .035, 1, 1)); f.savefig(out, dpi=170)
