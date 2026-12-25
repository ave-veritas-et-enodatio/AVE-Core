"""The picture of the result note: the voltages of the four terminals against the vacuum's ground (Q737), and which kinds of ends a filling holds (Q744 and the part added after). Nothing is measured here but the charges."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, PAPER, RULE, PHASE, NEUTRAL, PALE = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#2a78d6", "#eb6834", "#e9ecf0"; plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK}); fig = plt.figure(figsize=(12.8, 7.2), dpi=200, facecolor=PAPER)


def ground(ax, x, y, s=.17):
    """The sign for ground: a lead and three bars."""
    ax.plot([x, x], [y, y - .055], color=INK, lw=2, zorder=3); [ax.plot([x - w * s, x + w * s], [y - .055 - .024 * k] * 2, color=INK, lw=2.2, zorder=3, solid_capstyle="round") for k, w in enumerate((1, .62, .25))]


a = fig.add_axes([.03, .04, .56, .92], facecolor=PAPER); a.set_xlim(0, 8); a.set_ylim(-1.30, 1.22); a.axis("off")
a.text(0, 1.20, "Charge is voltage above the vacuum’s ground", fontsize=16, weight="bold", va="top"); a.text(0, 1.085, "Every wire has two terminals: half a step above it (label ▲) and half a step below (label ▼)", fontsize=11, color=SOFT, va="top")
a.plot([0, 7.9], [0, 0], color=RULE, lw=1.4, ls=(0, (5, 4)), zorder=1); a.text(0, .015, "no voltage", fontsize=10.5, color=SOFT, va="bottom")
for d in (-.03, 0, .03): a.plot([1.55, 6.1], [1 / 6 + d] * 2, color=PHASE, lw=2.6, zorder=2, solid_capstyle="round")
a.plot([1.55, 6.1], [-.5] * 2, color=NEUTRAL, lw=3.4, zorder=2, solid_capstyle="round"); a.text(1.42, 1 / 6 + .012, "three phases\n+1/6", fontsize=11.5, ha="right", va="center", linespacing=1.4); a.text(1.42, -.5, "neutral\n−1/2", fontsize=11.5, ha="right", va="center", linespacing=1.4)
for x, y0, y1, c, name, bold in ((2.6, 1 / 6, 2 / 3, PHASE, "up quark  +2/3", False), (4.6, 1 / 6, -1 / 3, PHASE, "down quark  −1/3", False), (2.6, -.5, 0, NEUTRAL, "", False), (4.6, -.5, -1, NEUTRAL, "electron  −1", True)):
    a.plot([x, x], [y0, y1], color=c, lw=2.2, zorder=2); a.plot([x], [y1], "o", ms=15, color=c, mec=PAPER, mew=2, zorder=4); a.plot([x], [y1], marker="^" if y1 > y0 else "v", ms=6.5, color=PAPER, mec=PAPER, zorder=5); a.text(x + .24, y1, name, fontsize=13.5 if bold else 12.5, weight="bold" if bold else "normal", va="center", zorder=6)
a.plot([2.6, 2.05], [0, 0], color=INK, lw=2, zorder=3); ground(a, 2.05, 0); a.text(2.84, -.075, "neutrino  0", fontsize=12.5, va="center"); a.annotate("", (6.75, -1), (6.75, 0), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1.3)); a.text(6.88, -.5, "one whole\nstep of the\nlabel", fontsize=11, color=SOFT, va="center", linespacing=1.4)
a.text(0, -1.115, "The vacuum’s filling sits on the neutrino’s terminal and holds it at no voltage. So light passes, the neutral is cut\noff from the strong push, and an end on it runs free. Without this ground an electron would be locked up as a quark is.", fontsize=11, va="top", linespacing=1.5)

b = fig.add_axes([.63, .04, .355, .92], facecolor=PAPER); b.set_xlim(0, 5); b.set_ylim(-1.30, 1.22); b.axis("off"); b.text(0, 1.20, "What can hold that ground?", fontsize=16, weight="bold", va="top")
def grid(top, title, held, words, below):
    b.text(0, top, title, fontsize=12, weight="bold", va="top"); y0 = top - .245
    for k, (h, l) in enumerate((("left", "▲"), ("left", "▼"), ("right", "▲"), ("right", "▼"))): b.text(1.55 + .85 * k, y0 + .085, "%s %s" % (h, l), fontsize=9.5, color=SOFT, ha="center", va="center")
    for r in range(4):
        y = y0 - .118 * r; b.text(.95, y, "neutral" if r == 3 else "phase", fontsize=10, color=SOFT, ha="right", va="center")
        for k in range(4):
            full = held(r, k); b.scatter([1.55 + .85 * k], [y], s=250, color=(NEUTRAL if r == 3 else PHASE) if full else PALE, edgecolor=INK if full else RULE, linewidth=1.4 if full else .8, zorder=2); b.text(1.55 + .85 * k, y - .003, words(r, k), fontsize=9.5, ha="center", va="center", color=PAPER if full else INK, zorder=3, weight="bold" if full else "normal")
    b.text(0, y0 - .118 * 3 - .10, below, fontsize=10.5, va="top", linespacing=1.45)
grid(1.03, "The ends among themselves", lambda r, k: True, lambda r, k: "", "They hold all kinds alike. No strand is the odd one:\n0 of 400 media (two ends on one grain, by averages).")
grid(-.10, "The ends and one neutral partner (a lead)", lambda r, k: (r, k) == (3, 2), lambda r, k: "" if (r, k) == (3, 2) else ("u", "d", "u", "d")[k] if r < 3 else ("ν", "e", "", "e")[k], "One partner can hold only one kind of the sixteen.\nThe fifteen left over are the electron, the neutrino\nand the quarks that are seen.")
fig.savefig("ground.png", facecolor=PAPER); print("saved")
