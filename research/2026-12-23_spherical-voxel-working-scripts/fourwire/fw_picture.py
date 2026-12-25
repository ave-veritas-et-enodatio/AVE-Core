"""The picture of the result note: what a loose end is on each of four strands, and how a hydrogen atom and a neutron add up. Shares and labels only; nothing is measured here but the charges."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, PAPER, RULE, PHASE, NEUTRAL = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#2a78d6", "#eb6834"; plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK}); fig = plt.figure(figsize=(12.6, 7), dpi=200, facecolor=PAPER)
wires = [("phase wire", "share +1/6", PHASE)] * 3 + [("neutral", "share −1/2", NEUTRAL)]; y = [3, 2, 1, 0]


def panel(box, title, sub, width):
    ax = fig.add_axes(box, facecolor=PAPER); ax.set_xlim(0, width); ax.set_ylim(-1.75, 4.5); ax.axis("off"); ax.text(0, 4.4, title, fontsize=16, weight="bold", va="top"); ax.text(0, 3.95, sub, fontsize=11.5, color=SOFT, va="top"); return ax


def end(ax, x0, x1, row, up, name, strong=False):
    """A line that comes along one strand and stops, with its label up or down."""
    c = wires[row][2]; ax.plot([x0, x1], [y[row]] * 2, color=c, lw=3.4, solid_capstyle="round", zorder=2); ax.plot([x1], [y[row]], marker="o", ms=17, color=c, mec=PAPER, mew=2, zorder=3); ax.plot([x1], [y[row]], marker="^" if up else "v", ms=7.5, color=PAPER, mec=PAPER, zorder=4); ax.text(x1 + .2, y[row] - .01, name, fontsize=12.5, va="center", ha="left", weight="bold" if strong else "normal")


a = panel([.035, .05, .565, .92], "One loose end is one particle", "Its charge: the strand's share, and 1/2 more for label ▲ or 1/2 less for label ▼", 7.6)
for i, (n, s, c) in enumerate(wires): a.text(0, y[i] + .03, n, fontsize=12, va="bottom"); a.text(0, y[i] - .04, s, fontsize=11, va="top", color=SOFT)
for row in range(3): end(a, 1.6, 2.35, row, True, "up quark  +2/3"); end(a, 4.7, 5.45, row, False, "down quark  −1/3")
end(a, 1.6, 2.35, 3, True, "neutrino  0"); end(a, 4.7, 5.45, 3, False, "electron  −1", True)
a.plot([0, 7.35], [-.55, -.55], color=RULE, lw=1); a.text(0, -.72, "The four shares add to nought: what the three phases carry out,\nthe neutral brings back. The strong push acts between the three\nphases only, so an end on the neutral does not feel it.", fontsize=12, va="top", linespacing=1.5)
b = panel([.645, .05, .34, .92], "Together", "One end on each strand is a hydrogen atom", 4.6)
for x, name, parts, lines in ((.05, "hydrogen", [(0, True, "u"), (1, True, "u"), (2, False, "d"), (3, False, "electron")], ("charge 0", "four ends: whole spin")), (2.45, "neutron", [(0, True, "u"), (1, False, "d"), (2, False, "d")], ("charge 0", "three ends: half a unit"))):
    for row, up, n in parts: end(b, x, x + .75, row, up, n, n == "electron")
    if len(parts) == 3: b.text(x, y[3], "no end here", fontsize=11, color=SOFT, va="center")
    b.text(x, -.72, name, fontsize=13, weight="bold", va="top"); [b.text(x, -1.06 - .3 * k, t, fontsize=11.5, va="top") for k, t in enumerate(lines)]
b.plot([0, 4.5], [-.55, -.55], color=RULE, lw=1); fig.savefig("four_strands.png", facecolor=PAPER); print("saved")
