"""Draws charge_on_one_voxel.png: what one voxel of a line made of loads does when charge is pushed onto it.
Usage: tr_picture3.py <out>      (needs matplotlib)

Everything for the row's waves with the tied part 1.39.
Left: out/voxel_cage_1_mix.json, 15 waves a side for each known kind, the 34 nearest voxels neutral, at a warmth of a twentieth of a hop. The ceiling, the electron
charges there and the voltage of one electron charge are the cold ones of out/voxel_edge_1_mix.json. The books' curve has the same slope at rest and the same ceiling.
Right, upper: waves of charge one, 48 places along the row, worked here; every port alike from out/voxel_alternate.json.
Right, lower: out/voxel_gate.json."""
import json, math, os, sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                              # noqa: E402
import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_net as net                                         # noqa: E402
import tr_voxel as tv                                        # noqa: E402

INK, SOFT, GRID = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE, VIOLET = "#257de0", "#f47230", "#6a4ce2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
B = "row, tied part 1.39"


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=6)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.set_axisbelow(True)


label = dict(color=INK, fontsize=9.6, linespacing=1.3)
line = dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=3)
fig = plt.figure(figsize=(12.6, 6.6), dpi=170)
a, b, c = fig.add_axes([.055, .115, .405, .62]), fig.add_axes([.56, .485, .41, .265]), fig.add_axes([.56, .115, .41, .225])

# charge pushed onto one voxel, its neighbors neutral
edge, rows = read("voxel_edge_1_mix"), read("voxel_cage_1_mix")["rows"]
top, spark, unit = edge["ceiling in the cage"], edge["electron charges at the ceiling, 15 waves a side"]["in the cage"], edge["voltage of one electron charge, share of the ceiling, 15 waves a side"]["in the cage"]
volts, charge = np.array([0.] + [r[0] for r in rows]) / top, tv.PER_FAMILY * np.array([0.] + [r[-3] for r in rows])
room = tv.PER_FAMILY * read("voxel_cage_1_mix")["room"]
x = np.linspace(0, room, 500)
a.plot(x, x * unit / np.sqrt(1 + (x * unit) ** 2), color="#cfcfcd", lw=7, solid_capstyle="butt", zorder=2)
a.plot(charge, volts, color=BLUE, lw=2.4, zorder=4, solid_capstyle="round")
a.axvline(room, color="#9a9a98", lw=1.6, ls=(0, (4, 3)), zorder=1)
a.plot([spark], [1], "o", ms=8, color=BLUE, mec="white", mew=1.6, zorder=5)
a.annotate("%d electron charges:\nthe first pair forms" % round(spark), (spark, 1), (118, 1.86), va="center", ha="center", arrowprops=line, **label)
a.annotate("one electron charge makes\n%.1f %% of the ceiling" % (100 * unit), (1, unit), (215, .36), va="center", ha="center", arrowprops=line, **label)
a.annotate("the books' curve\nstays under it", (560, .975), (560, .52), va="center", ha="center", arrowprops=line, **label)
a.annotate("waves of charge 2/3 start\nto spark too", (float(np.interp(1.53, volts, charge)), 1.53), (330, 2.35), va="center", ha="center", arrowprops=line, **label)
a.annotate("then those\nof 1/3", (float(np.interp(3.0, volts, charge)), 3.0), (440, 3.35), va="center", ha="center", arrowprops=line, **label)
a.text(room - 12, .13, "full: %d" % room, color=SOFT, fontsize=9.2, ha="right", va="center")
a.set_xlim(0, room * 1.02)
a.set_ylim(0, 4.3)
a.set_xticks([0, 200, 400, 600], ["0", "200", "400", "600"])
a.set_yticks([0, 1, 2, 3, 4], ["0", "ceiling", "2 ×", "3 ×", "4 ×"])
a.grid(axis="y", color=GRID, lw=1)
bare(a)
a.set_xlabel("electron charges pushed onto the voxel", color=SOFT, fontsize=9.4)

# one voxel, or all alike
v = np.arange(0, 16.01, .1)
k, w = net.grid(10)
o, u = tv.beats(-14., 12., .3)
one = np.mean([tv.pushed(tv.local(net.Wave(2 * math.pi * (i + .5) / 48, tied=1.39), k, w, o)[0], o, u, v)[1] for i in range(24)], 0) / tv.ROOM
every = read("voxel_alternate")[B]
b.plot(v, 100 * one, color=BLUE, lw=2.2, zorder=4, solid_capstyle="round")
b.plot(every["volts"], 100 * np.array(every["charge"]) / tv.ROOM, color=ORANGE, lw=2.2, zorder=3, solid_capstyle="round")
b.annotate("one voxel pushed,\nall others held", (5.6, 100 * float(np.interp(5.6, v, one))), (2.55, 77), va="center", ha="center", arrowprops=line, **label)
b.annotate("all voxels pushed,\nup and down in turn", (9.0, 100 * float(np.interp(9., every["volts"], every["charge"])) / tv.ROOM), (12.2, 41), va="center", ha="center", arrowprops=line, **label)
b.set_ylim(0, 108)
b.set_yticks([0, 50, 100], ["0", "50", "100 %"])

# the voltage as a gate
g = read("voxel_gate")[B]
flow = np.array(g["largest current over that at rest"]) * np.array(g["sign of the largest current"])
gv = np.array(g["volts"])
c.axhline(0, color="#bdbdbd", lw=1, zorder=1)
split = int(np.argmax(flow < 0))
c.plot(gv[:split], 100 * flow[:split], color=VIOLET, lw=2.2, zorder=4, solid_capstyle="round")
c.plot(gv[split:], 100 * flow[split:], color=VIOLET, lw=2.2, zorder=4, solid_capstyle="round")
c.annotate("up to its ceiling the voxel's\nports carry more", (gv[:split][flow[:split].argmax()], 100 * flow.max()), (9.4, 116), va="center", ha="center", arrowprops=line, **label)
c.annotate("past it less, and the current\nruns the other way", (9.0, 100 * float(np.interp(9., gv, flow))), (12.4, 27), va="center", ha="center", arrowprops=line, **label)
c.set_ylim(-72, 152)
c.set_yticks([-50, 0, 50, 100, 150], ["−50", "0", "50", "100", "150 %"])
for ax in (b, c):
    ax.set_xlim(0, 16)
    ax.set_xticks([0, 4, 8, 12, 16])
    ax.grid(axis="y", color=GRID, lw=1)
    bare(ax)
c.set_xlabel("voltage on the voxel against its neighbors, in hops", color=SOFT, fontsize=9.4)

fig.text(.02, .95, "Charge pushed onto one voxel: first it gives way, then a pair forms, and in the end it is full", color=INK, fontsize=14, fontweight="bold", va="center")
fig.text(.02, .862, "Voltage on the voxel, in units of the ceiling where the first pair forms. Its neighbors stay\nneutral. The line is made of loads only, 15 waves a side for each known kind.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.53, .862, "One voxel or the bulk: how much of its room a voxel has used, for waves of charge one.\nPushed alone it jumps. When all are pushed alike nothing jumps.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.53, .385, "The largest current that one of the voxel's ports can carry, against that at rest.", color=SOFT, fontsize=9.6, va="center")
fig.savefig(sys.argv[1])
print("books' curve at the end %.3f; loads at 25 per cent over the ceiling: %.0f charges; share of the room at the last voltage %.2f" % (room * unit / math.sqrt(1 + (room * unit) ** 2), np.interp(1.25, volts, charge), charge[-1] / room))
