"""One picture of the result: a line's end goes round the three voxels at a seam, to the left and to the right. Do the two ways add up?
Writes two_ways_round_a_seam.png. A drawing to look at; the signs are those of sm_rings.py."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

from sm_common import OUT

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})
fig = plt.figure(figsize=(10.4, 4.6), dpi=200, facecolor="white")

# left: three voxels round a seam, seen along the seam
ax = fig.add_axes([.015, .02, .37, .86]); ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-1.75, 1.75); ax.set_ylim(-1.55, 1.85)
s = .86
for k in range(3):
    c = s * np.array([np.cos(np.pi / 2 + 2 * np.pi * k / 3), np.sin(np.pi / 2 + 2 * np.pi * k / 3)])
    hexagon = c + s * np.array([[np.cos(a), np.sin(a)] for a in np.pi / 6 + np.pi / 3 * np.arange(6)])
    ax.add_patch(Polygon(hexagon, closed=True, fc=PALE, ec=RIM, lw=2, joinstyle="round"))
ax.add_patch(Circle((0, 0), .055, fc=INK, ec="none", zorder=5))
ax.text(0, -.12, "seam", color=SOFT, ha="center", va="top", bbox=dict(fc=PALE, ec="none", pad=1.5), zorder=5)
start = np.radians(90)
def way(radius, sense, color):
    a = start + sense * np.radians(np.linspace(16, 332, 400))
    x, y = radius * np.cos(a), radius * np.sin(a)
    ax.plot(x, y, color=color, lw=2.6, solid_capstyle="round", zorder=3)
    tip, back = np.array([x[-1], y[-1]]), np.array([x[-14], y[-14]])
    along = (tip - back) / np.linalg.norm(tip - back); side = np.array([-along[1], along[0]])
    ax.add_patch(Polygon([tip + .13 * along, tip - .06 * along + .085 * side, tip - .06 * along - .085 * side], fc=color, ec="none", zorder=4))
way(.62, 1, BLUE); way(.86, -1, ORANGE)
ax.add_patch(Circle((0, .74), .15, fc=INK, ec="white", lw=1.5, zorder=6))
ax.text(0, 1.02, "a line’s end", ha="center", va="bottom", color=INK, zorder=7)
fig.text(.2, .925, "Two ways round three voxels", ha="center", va="bottom", fontsize=11, fontweight="bold")

# right: do they add up?
t = np.linspace(0, 2 * np.pi, 200)
cols, rows = ("no exclusion", "ends exclude each other"), ("The end carries\nhalf a turn", "The end carries\na whole turn")
fig.text(.71, .925, "Do the two ways add up?", ha="center", va="bottom", fontsize=11, fontweight="bold")
for r in range(2):
    fig.text(.405, (.575, .195)[r], rows[r], ha="left", va="center")
    for c in range(2):
        a = fig.add_axes([.535 + .235 * c, (.455, .075)[r], .205, .24]); a.axis("off")
        same = (r == 0) == (c == 1)
        a.set_xlim(0, 2 * np.pi); a.set_ylim(-2.35, 2.35)
        a.axhline(0, color=RIM, lw=.8, zorder=0)
        a.plot(t, np.sin(t), color=BLUE, lw=2)
        a.plot(t, (1 if same else -1) * np.sin(t) * (.86 if same else 1), color=ORANGE, lw=2)
        a.plot(t, 2 * np.sin(t) if same else 0 * t, color=INK, lw=3, zorder=5)
        fig.text(.6375 + .235 * c, (.44, .06)[r], "they add up" if same else "nothing is left", ha="center", va="top", color=INK, fontweight="bold" if same else "normal")
        if r == 0:
            fig.text(.6375 + .235 * c, .755, cols[c], ha="center", va="bottom", color=SOFT)
for x, color, word, w in ((.505, BLUE, "one way", 2), (.63, ORANGE, "the other way", 2), (.795, INK, "both together", 3)):
    fig.add_artist(plt.Line2D([x, x + .025], [.862, .862], color=color, lw=w))
    fig.text(x + .032, .862, word, ha="left", va="center", color=SOFT)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT.parent / "two_ways_round_a_seam.png")
