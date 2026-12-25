"""Picture: how much room is left before a second electron wave comes. Usage: cr_picture.py <folder> <out>"""
import glob, json, os, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F, out = sys.argv[1:3]; ink, soft, one, two = "#191919", "#666666", "#257de0", "#eb6834"
def room(l): c = json.load(open(glob.glob(os.path.join(F, "block_%d_0*_1*_13.json" % l))[0]))["changes at K"]; return c[0] - c[1]
rows = [("Two lanes", 2), ("Four", 4), ("Six", 6), ("Ten", 10), ("Forty (1/137 needs\n41 to 64)", 40), ("No limit", 0)]; v = [room(l) for _, l in rows]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, x = plt.subplots(figsize=(8.4, 4.7)); f.patch.set_facecolor("#ffffff"); y = list(range(len(rows)))[::-1]
x.barh(y, v, height=.55, color=one, zorder=3)
for i, a in zip(y, v): x.text(a - .012, i, "%.2f" % a, va="center", ha="right", color="white", weight="bold", zorder=4)
x.axvline(.945, color=two, lw=2, zorder=2); x.text(.945, 5.62, "without light: 0.945", ha="center", va="bottom", color=ink)
x.set_yticks(y, [r[0] for r in rows], color=ink); x.set_xlim(0, 1.08); x.set_ylim(-.6, 5.55); x.set_xticks([0, .2, .4, .6, .8, 1]); x.grid(True, axis="x", color="#ecebe6", lw=.8); x.set_axisbelow(True)
for s in ("top", "right", "left"): x.spines[s].set_visible(False)
x.spines["bottom"].set_color("#c9c8c2"); x.tick_params(colors=soft, length=3); x.tick_params(axis="y", length=0, labelcolor=ink); x.set_xlabel("Room before a second electron wave comes (in units of v/a)", color=ink)
f.suptitle("Other lines on a contact leave one electron alone,\nas long as the contact has more than two lanes", x=.03, y=.98, ha="left", color=ink, fontsize=13)
f.text(.03, .012, "One ring of four grains, worked exactly. In the endless medium the room is about 3.6.", color=soft, fontsize=9); f.tight_layout(rect=(.005, .035, 1, 1)); f.savefig(out, dpi=170)
