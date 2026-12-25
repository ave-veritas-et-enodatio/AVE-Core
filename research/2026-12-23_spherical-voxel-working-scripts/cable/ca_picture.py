"""Draws three_strands.png: loads on the three strands of a contact. Left: single ends, with what light sees of each. Right: sets of quarks, and how they add up to the same load on every strand. A drawing of counts, nothing worked."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__)); INK, SOFT, PLUS, MINUS, LINE, FAINT = "#191919", "#666666", "#257de0", "#f47230", "#b5b5b5", "#eef3fa"; plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
ROW = .42                                                                                         # distance between strands
fig = plt.figure(figsize=(11.4, 6.0), dpi=160, facecolor="white"); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 11.4); ax.set_ylim(0, 6.0); ax.axis("off"); strands = lambda y: [y + ROW, y, y - ROW]


def dot(x, y, units, r=.155):
    if units: ax.add_patch(plt.Circle((x, y), r, color=PLUS if units > 0 else MINUS, lw=0, zorder=3)); ax.text(x, y - .008, "+1" if units > 0 else "−1", ha="center", va="center", color="white" if units > 0 else INK, fontsize=8.6, fontweight="bold", zorder=4)
    else: ax.add_patch(plt.Circle((x, y), .045, facecolor="white", edgecolor=LINE, lw=1.3, zorder=3))


def end(x, y, load, name, sees, even):
    """The end of a line on one contact: its load on each strand."""
    ax.add_patch(plt.Rectangle((x - .12, y - ROW - .27), 1.92, 2 * ROW + .54, color=FAINT if even else "#ffffff", ec="#d5dfec" if even else "#dddddd", lw=1, zorder=0))
    for h, u in zip(strands(y), load): ax.plot([x, x + 1.3], [h, h], color=LINE, lw=2.2, zorder=1, solid_capstyle="round"); dot(x + 1.45, h, u)
    ax.text(x - .12, y - ROW - .38, name, ha="left", va="top", color=INK, fontsize=10.6, fontweight="bold"); ax.text(x - .12, y - ROW - .62, "light sees " + sees, ha="left", va="top", color=INK, fontsize=9.8)


def add(x, y, parts, names, name, total):
    """Quarks side by side, strand by strand, and their sum."""
    n = len(parts); step = .52; wide = step * n + .93; ax.add_patch(plt.Rectangle((x - .3, y - ROW - .27), wide, 2 * ROW + .54, color=FAINT, ec="#d5dfec", lw=1, zorder=0))
    for k, (p, q) in enumerate(zip(parts, names)):
        for h, u in zip(strands(y), p): dot(x + k * step, h, u)
        ax.text(x + k * step, y + ROW + .33, q, ha="center", va="bottom", color=SOFT, fontsize=9.6)
    for h, u in zip(strands(y), map(sum, zip(*parts))): ax.text(x + n * step - .1, h - .01, "=", ha="center", va="center", color=SOFT, fontsize=11); ax.text(x + n * step + .3, h - .01, "+1" if u > 0 else "0", ha="center", va="center", color=INK, fontsize=11.4, fontweight="bold")
    ax.text(x - .3, y - ROW - .38, name, ha="left", va="top", color=INK, fontsize=10.6, fontweight="bold"); ax.text(x - .3, y - ROW - .62, "light sees " + total, ha="left", va="top", color=INK, fontsize=9.8)


end(.45, 4.02, (-1, -1, -1), "electron", "−1", True); end(2.85, 4.02, (0, 0, 0), "neutrino", "0", True); end(.45, 1.86, (-1, 0, 0), "down quark", "−1/3", False); end(2.85, 1.86, (1, 1, 0), "up quark", "+2/3", False)
add(5.95, 4.02, ((1, 1, 0), (1, 0, 1), (-1, 0, 0)), ("up", "up", "down"), "proton", "+1"); add(8.95, 4.02, ((1, 1, 0), (-1, 0, 0), (0, -1, 0)), ("up", "down", "down"), "neutron", "0"); add(5.95, 1.86, ((1, 1, 0), (0, 0, 1)), ("up", "anti-down"), "pion", "+1")
for x, title, below in ((.33, "One line's end on a contact of three strands", "Light sees the average of the three. Whole units only, on each strand."), (5.65, "Quarks together load all three alike", "Strand by strand. Only an even load can be free.")): ax.text(x, 5.55, title, color=INK, fontsize=12, fontweight="bold", va="bottom"); ax.text(x, 5.47, below, color=SOFT, fontsize=9.6, va="top")
ax.text(8.65, 2.5, "Even load (blue ground): seen free.\nUneven load: feels the strong push,\nnever seen free.\n\nNothing may tell the strands apart.\nThat keeps uneven loads in, and it\nmakes the thirds exact.", color=INK, fontsize=9.8, va="top", linespacing=1.45)
ax.text(.33, .16, "A drawing of counts. The dots are whole units on one strand, either way round. Three strands to a contact are put in by hand.", color=SOFT, fontsize=8.4, va="bottom"); fig.savefig(os.path.join(HERE, "three_strands.png"), facecolor="white")
