"""Picture: how much of the 137 each supply of light's stiffness gives. Usage: eq_picture.py <folder> <out>"""
import json, os, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F, out = sys.argv[1:3]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); ink, soft, one, two = "#191919", "#666666", "#257de0", "#eb6834"
S, M, G = J("sum"), J("matter"), J("rings"); b = max(v[1] for v in S["all 24 ways"].values())
rows = [("Ends going once round\nthe smallest ring", G["four-port"]["one over the strength at equal speeds"], "0.3"), ("The electron's whole sea,\ngrain and boundary", b + 7.7, "%.0f" % (b + 7.7)), ("All known charged matter,\nW counted", M["with the W"], "%.0f" % M["with the W"]), ("All known charged matter,\nW left out", M["without the W"], "%.0f" % M["without the W"])]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, x = plt.subplots(figsize=(8.4, 4.5)); f.patch.set_facecolor("#ffffff"); y = range(len(rows))[::-1]
x.barh(list(y), [r[1] for r in rows], height=.52, color=one, zorder=3)
for i, r in zip(y, rows): x.text(r[1] + 2, i, r[2], va="center", color=ink, zorder=4)
x.axvline(137.036, color=two, lw=2, zorder=2); x.text(134.5, 3.0, "Needed: 137", ha="right", va="center", color=ink, bbox=dict(fc="white", ec="none", pad=2))
x.set_yticks(list(y), [r[0] for r in rows], color=ink); x.set_xlim(0, 145); x.set_ylim(-.6, 3.6); x.set_xticks([0, 25, 50, 75, 100, 125]); x.grid(True, axis="x", color="#ecebe6", lw=.8); x.set_axisbelow(True)
for s in ("top", "right", "left"): x.spines[s].set_visible(False)
x.spines["bottom"].set_color("#c9c8c2"); x.tick_params(colors=soft, length=3); x.tick_params(axis="y", length=0, labelcolor=ink); x.set_xlabel("Share of 137 (one over the strength of the charge)", color=ink)
f.suptitle("No shared source gives light enough stiffness for 1/137;\nmost of it has to be a part of its own", x=.03, y=.975, ha="left", color=ink, fontsize=13)
f.text(.03, .012, "Equal top speeds assumed. Known matter from a spacing of 5e-28 m. First-order sums.", color=soft, fontsize=9); f.tight_layout(rect=(.005, .035, 1, 1)); f.savefig(out, dpi=170)
