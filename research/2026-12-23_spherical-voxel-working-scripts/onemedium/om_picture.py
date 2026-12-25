"""Picture: the electron's weight against the voxels' share of space on both spec sheets, with one part as it is and 5 per cent stronger. Usage: om_picture.py <folder> <out>"""
import json, os, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F, out = sys.argv[1:3]; J = lambda n: json.load(open(os.path.join(F, n))); ink, soft, one, two = "#191919", "#666666", "#257de0", "#eb6834"
A = [np.array(J("curve_a_1.json")), np.array(J("curve_a_1.05.json"))]; b = J("curve_b.json"); B = [np.array(b["1.0"]), np.array(b["1.05"])]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, ax = plt.subplots(1, 2, figsize=(10.6, 5.0), sharey=True); f.patch.set_facecolor("#ffffff")
for x, D, t in ((ax[0], A, "Sides unlike, the electron alone"), (ax[1], B, "Sides alike, with a partner")):
    x.axhline(0, color="#8a8984", lw=1); x.set_title(t, loc="left", color=ink, fontsize=12)
    for d, c, w, z in ((D[1], two, 2, 2), (D[0], one, 2, 3)):
        g = np.linspace(d[0, 0], d[-1, 0], 100); x.plot(g * 100, np.polyval(np.polyfit(d[:, 0], d[:, 1], 2 if D is A else 3), g), color=c, lw=w if D is A else (5 if c == two else 2), zorder=z); 
    for s in ("top", "right"): x.spines[s].set_visible(False)
    for s in ("left", "bottom"): x.spines[s].set_color("#c9c8c2")
    x.tick_params(colors=soft, length=3); x.grid(True, color="#ecebe6", lw=.8); x.set_axisbelow(True); x.set_xlabel("Voxels' share of space (%)", color=ink); x.set_xticks(range(34, 53, 3) if D is A else range(42, 59, 4))
zero = [np.roots(np.polyfit(d[:, 0], d[:, 1], 2)) for d in A]; zero = [float(z[(z > .3) & (z < .6)][0].real) * 100 for z in zero]
for z, c in zip(zero, (one, two)): ax[0].plot([z], [0], "o", ms=8, color=c, mec="white", mew=1.5, zorder=5)
ax[1].plot([50], [0], "o", ms=8, color=one, mec="white", mew=1.5, zorder=5)
ax[0].text(.03, .95, "No weight at %.1f%%, or at %.1f%%\nonce one part is 5%% stronger" % tuple(zero), transform=ax[0].transAxes, va="top", color=ink); ax[1].text(.03, .95, "No weight at 50%, whatever\nthe strength of the parts", transform=ax[1].transAxes, va="top", color=ink)
ax[0].set_ylabel("Electron's weight, above or below the balance (v/R)", color=ink)
from matplotlib.lines import Line2D
f.legend(handles=[Line2D([], [], color=one, lw=2), Line2D([], [], color=two, lw=2)], labels=["Parts as they are", "One part 5% stronger"], loc="upper left", bbox_to_anchor=(.055, .94), ncol=2, frameon=False, fontsize=10, labelcolor=ink)
f.suptitle("With unlike sides the electron's weight hangs on every part; with like sides it does not", x=.065, y=.985, ha="left", color=ink, fontsize=13); f.text(.065, .012, "Worked on the four-port net. Left: ends of lines, 5 grains to a voxel radius. Right: the medium slipped by one step, 3.5 grains.", color=soft, fontsize=8.5)
f.tight_layout(rect=(.005, .035, 1, .905)); f.savefig(out, dpi=170); print(zero)
