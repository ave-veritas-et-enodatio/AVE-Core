"""Draws vacuum_at_its_edge.png: where light's lines tie up on eight nets, against what our vacuum needs, and the same edge for a line made of loads.
Usage: tr_picture4.py <out>      (needs matplotlib)

Left: out/edge_NET.json and out/edge_sets_N_four.json. The readings by slow light are published: 5.44 on the cubic net (arXiv:hep-lat/0311006), 5 on the four-port net
(arXiv:2009.04499). For linked sets they are those two times the share worked here. The band is the window fixed in the test note, 94 to 124.
Right: out/edge_rest.json."""
import json, os, sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                              # noqa: E402
import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
SMALL, NOISE = "1/alpha by small signals", "1/alpha with the line's own noise, next order"
label = dict(color=INK, fontsize=9.6, linespacing=1.3)
thin = dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=3)


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=6)
    ax.minorticks_off()
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.set_axisbelow(True)


fig = plt.figure(figsize=(12.6, 6.5), dpi=170)
a, b = fig.add_axes([.235, .115, .385, .62]), fig.add_axes([.715, .115, .265, .62])

rows = [("three ports", "three", None), ("four ports, our net", "four", (5.,)), ("six ports, cubic", "cubic", (5.44,)), ("twelve ports, packed balls", "twelve", None),
        ("foam, lines through its 14 walls", "faces", None), ("foam, lines along its seams, four ports", "seams", None)]
spots = [0, 1, 2, 3, 4, 5, 6.6, 7.6]
a.axvspan(94, 124, color="#dcebdc", lw=0, zorder=0)
a.axvline(111, color="#3b7d3b", lw=1.6, zorder=1)
one = read("edge_four")["at the edge"]
names = []
for y, (name, key, slow) in zip(spots, rows):
    e = read("edge_" + key)["at the edge"]
    names.append(name)
    a.plot([e[NOISE], e[SMALL]], [y, y], color="#cfcfcd", lw=2, zorder=2)
    a.plot(e[SMALL], y, "o", ms=8, mfc="white", mec=SOFT, mew=1.8, zorder=4)
    a.plot(e[NOISE], y, "o", ms=8.5, color=BLUE, mec="white", mew=1.2, zorder=5)
    if slow:
        a.plot(slow[0], y, "D", ms=7.5, color=ORANGE, mec="white", mew=1.2, zorder=6)
for y, N, name in ((spots[6], 2, "two linked sets, four ports"), (spots[7], 3, "three linked sets, four ports")):
    small = read("edge_sets_%d_four" % N)["edge, order 2, groups up to 4"]["1/alpha of the light that moves all alike, small signals"]
    share = small / one[SMALL]
    names.append(name)
    a.plot([share * 5.2, small], [y, y], color="#cfcfcd", lw=2, zorder=2)
    a.plot(small, y, "o", ms=8, mfc="white", mec=SOFT, mew=1.8, zorder=4)
    a.plot(share * one[NOISE], y, "o", ms=8.5, color=BLUE, mec="white", mew=1.2, zorder=5)
    a.plot(share * 5.2, y, "D", ms=7.5, color=ORANGE, mec="white", mew=1.2, zorder=6)
a.set_xscale("log")
a.set_xlim(3.6, 170)
a.set_ylim(8.35, -.75)
a.set_xticks([5, 10, 20, 50, 100], ["5", "10", "20", "50", "100"])
a.set_yticks(spots, names)
bare(a)
a.tick_params(axis="y", labelsize=9.6, labelcolor=INK)
a.grid(axis="x", color=GRID, lw=1)
a.annotate("our vacuum at\na voxel: 111", (111, 3.0), (47, 3.0), va="center", ha="center", arrowprops=thin, **label)
a.set_xlabel("one over light's strength at the edge", color=SOFT, fontsize=9.4)
for x, mark, text in ((.022, dict(marker="o", ms=8, mfc="white", mec=SOFT, mew=1.8), "for a small fast signal"), (.215, dict(marker="o", ms=8.5, color=BLUE, mec="white", mew=1.2), "with the line's own noise"),
                      (.425, dict(marker="D", ms=7.5, color=ORANGE, mec="white", mew=1.2), "as slow light reads it (published)")):
    fig.add_artist(plt.Line2D([x + .006], [.782], ls="", **mark))
    fig.text(x + .017, .782, text, color=INK, fontsize=9.6, va="center")

# the line of loads
r = read("edge_rest")
hi, lo = r["loads, tied part 1"], r["loads, tied part 1.39"]
x = 100 * np.array(hi["own store"])
up, down = np.array(hi["waves at the edge"]), np.array(lo["waves at the edge"])
b.fill_between(x, down, up, color=BLUE, alpha=.22, lw=0, zorder=2)
b.plot(x, up, color=BLUE, lw=2, zorder=3, solid_capstyle="round")
b.plot(x, down, color=BLUE, lw=2, zorder=3, solid_capstyle="round")
b.axhline(240, color="#3b7d3b", lw=1.6, zorder=1)
cut = [100 * lo["own store with 240 waves at the edge"], 100 * hi["own store with 240 waves at the edge"]]
b.plot(cut, [240, 240], "o", ms=8, color="#3b7d3b", mec="white", mew=1.4, zorder=5)
b.set_xscale("log")
b.set_yscale("log")
b.set_xlim(.03, 10)
b.set_ylim(55, 1500)
b.set_xticks([.03, .1, .3, 1, 3, 10], ["0.03", "0.1", "0.3", "1", "3", "10 %"])
b.set_yticks([60, 100, 240, 500, 1000], ["60", "100", "240", "500", "1000"])
bare(b)
b.grid(axis="y", color=GRID, lw=1)
b.text(2.0, 720, "lines free,\nthere is light", ha="center", va="center", **label)
b.text(.16, 82, "lines tied up,\nno light", ha="center", va="center", **label)
b.annotate("%.2f to %.2f %%" % tuple(cut), (float(np.sqrt(cut[0] * cut[1])), 240), (3.4, 330), va="center", ha="center", arrowprops=thin, **label)
b.text(.033, 205, "what our strengths\nneed: 240 waves", ha="left", va="top", color="#3b7d3b", fontsize=9.6, linespacing=1.3)
b.set_xlabel("store of the line's own, as a part of what the loads bring", color=SOFT, fontsize=9.4)

ohm = r["ohms at the edge, as slow light reads it"]
fig.text(.02, .95, "If the vacuum sat right where light's lines tie up, free space would have about %s ohms, not 377" % format(int(round(ohm[0], -2)), ","), color=INK, fontsize=14, fontweight="bold", va="center")
fig.text(.02, .865, "A line with a store and a spring of its own, on six nets, and two or three linked sets of lines.\nA diamond in the green band was to count as a hit. None comes near. Foam moves the dots by less than half.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.655, .865, "A line that is nothing but its loads: waves needed at a port\nto stay free. The edge is a curve and picks no count.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.savefig(sys.argv[1])
