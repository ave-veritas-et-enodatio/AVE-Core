"""The picture of the result: what a wall is while it opens, how the two kinds come into step, and
what it takes. Writes a_wall_opens_from_nothing.png."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import ho_added as a
import ho_common as h

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
                     "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})

alpha, beta = 0.5 * h.G / h.TRI, 3 / 0.5 / h.G
fig = plt.figure(figsize=(12, 9.4), dpi=130, facecolor="white")
fig.text(0.04, 0.965, "A new wall between two voxels opens from a point, with no phase of its own.",
         fontsize=16, weight="bold")
fig.text(0.04, 0.936, "Its three neighbors pull it into step while it grows. The rings that were there before keep their phase.",
         fontsize=12, color=SOFT)

# ---- top row: the swap, drawn
el = np.radians(24)
view = np.array([[0, 1, 0], [-np.sin(el), 0, np.cos(el)]])


def flat(p):
    return (view @ np.asarray(p, float).T).T


ang = np.radians([160, 38, 278])                                    # the one at the back first
out3 = np.column_stack([np.cos(ang), np.sin(ang), np.zeros(3)])
titles = ["1  Three voxels meet along a seam.\nThe two at its ends do not touch.",
          "2  The seam has shrunk to a point.\nAll five voxels meet there.",
          "3  A wall with three sides opens.\nThe two at the ends now touch."]
for col, (half, tri) in enumerate(((0.42, 0), (0, 0), (0, 0.42))):
    ax = fig.add_axes([0.04 + 0.315 * col, 0.545, 0.29, 0.315])
    for k in range(3):
        rise = 0.80 + 0.35 * half
        far_u, far_d = 1.2 * out3[k] + [0, 0, rise], 1.2 * out3[k] - [0, 0, rise]
        if tri:
            corner_ = tri * out3[k]
            wing, seams = [corner_, far_u, far_d], [(corner_, far_u), (corner_, far_d)]
        else:
            up, dn = np.array([0, 0, half]), np.array([0, 0, -half])
            wing, seams = [up, far_u, far_d, dn], [(up, far_u), (dn, far_d)]
        ax.fill(*flat(wing).T, color="#9db4c8", alpha=0.30, lw=0)
        for p, q in seams:
            ax.plot(*flat([p, q]).T, color="#7b8a97", lw=2, solid_capstyle="round")
    if half:
        ax.plot(*flat([[0, 0, half], [0, 0, -half]]).T, color=INK, lw=3.4, solid_capstyle="round")
        ax.annotate("seam", (0, 0.02), (-0.62, -0.02), color=INK, fontsize=11, va="center", ha="right",
                    arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.8))
    elif tri:
        t = flat(tri * out3)
        ax.fill(*t.T, color=BLUE, alpha=0.9, lw=0)
        ax.plot(*np.vstack([t, t[:1]]).T, color=INK, lw=2.2, solid_joinstyle="round")
        ax.annotate("new wall", t.mean(0), (-0.30, -0.70), color=INK, fontsize=11, va="center", ha="center",
                    arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.8))
    else:
        ax.plot(0, 0, "o", color=INK, ms=9)
    ax.text(-0.05, 1.12, "end voxel", ha="center", color=SOFT, fontsize=10)
    ax.text(-0.05, -1.22, "end voxel", ha="center", color=SOFT, fontsize=10)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.text(0.05 + 0.315 * col, 0.868, titles[col], fontsize=11, va="bottom")


def dress(ax, title, sub):
    ax.set_facecolor("white")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.text(0, 1.15, title, transform=ax.transAxes, fontsize=12.5, weight="bold", va="bottom")
    ax.text(0, 1.055, sub, transform=ax.transAxes, fontsize=10.2, color=SOFT, va="bottom")


# ---- bottom left: coming into step
ax = fig.add_axes([0.065, 0.075, 0.415, 0.345])
s = np.concatenate([np.linspace(0.002, 0.25, 90), np.linspace(0.255, 0.8, 60)])
cos, line = [], []
for x in s:
    n, e, v = h.one(alpha / x**2, beta * x, levels=1)
    g = v[:, 0]
    cos.append((g[1:] * g[:-1]).sum())
    line.append(1 - g[n == 0][0] ** 2)
J, Ga = beta * s, 0.5 * alpha / s**2
right = 0.5 * (1 + J / np.hypot(J, Ga))
ax.plot(s, right, color=ORANGE, lw=2.2)
ax.plot(s, cos, color=BLUE, lw=2.2)
ax.plot(s, line, color=AQUA, lw=2.2)
five = json.loads((h.HERE / "ho_five_2_0.0917_regular.json").read_text())
al5, be5 = 0.5 * h.G * 1.3 / h.TRI, 3 / (0.5 * 1.3 * 0.65) / h.G
scale = ((alpha / beta) / (al5 / be5)) ** (1 / 3)                   # that swap's own shape, brought to this one's
for r in five["rows"]:
    if 0 < r["s"] * scale < 0.8:
        ax.plot(r["s"] * scale, np.mean(r["new"]), "o", color=BLUE, ms=7, mec="white", mew=1.4)
ax.set_xlim(0, 0.8)
ax.set_ylim(0, 1.03)
ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
ax.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
ax.set_xlabel("side of the new wall, in voxel spacings")
for y, c, text in ((0.52, ORANGE, "the sign is right (the odd-or-even kind)"), (0.42, BLUE, "in step (the kind that wraps)"),
                   (0.32, AQUA, "a field line is on the wall")):
    ax.plot([0.32, 0.35], [y, y], color=c, lw=2.6, solid_capstyle="round")
    ax.text(0.365, y, text, va="center", fontsize=10, color=INK)
dress(ax, "Both kinds of phase settle by themselves",
      "One contact, exactly. Dots: all five voxels of a swap worked whole")

# ---- bottom right: what it takes
ax = fig.add_axes([0.55, 0.075, 0.40, 0.345])
s = np.concatenate([np.linspace(0.002, 0.25, 90), np.linspace(0.255, 0.6, 40)])
wall = [h.lowest(alpha / x**2, beta * x) for x in s]
crn = [h.lowest(3 * 0.5 * h.G * x / 0.45, 1 / (h.G * h.TRI * x * x)) for x in s]
reg = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
al, be = a.corner(reg)
s2 = np.concatenate([np.linspace(0.004, 0.2, 40), np.linspace(0.22, 0.6, 14)])
new = [a.swell(al, be, x)[0] for x in s2]
ax.plot(s, crn, color=ORANGE, lw=2.2)
ax.plot(s2, new, color=AQUA, lw=2.2)
ax.plot(s, wall, color=BLUE, lw=2.2)
ax.set_xlim(0, 0.6)
ax.set_ylim(0, 40)
ax.set_xlabel("side of the new wall or voxel, in voxel spacings")
ax.set_ylabel("light's rest noise in it, in beats")
ax.text(0.17, 1.15, "a wall, if voxels are bubbles", color=INK, fontsize=10.5, va="center")
ax.plot([0.145, 0.163], [1.15, 1.15], color=BLUE, lw=2.6, solid_capstyle="round")
ax.annotate("a whole new voxel at a corner", (0.12, 22.6), (0.19, 26.5), color=INK, fontsize=10.5, va="center",
            arrowprops=dict(arrowstyle="-", color=AQUA, lw=1.4))
ax.annotate("a wall, if voxels are the foam's corners:\nno end to it", (0.0035, 33), (0.055, 35.5), color=INK, fontsize=10.5,
            va="center", arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1.4))
dress(ax, "What it takes: a hump, or no finite price at all",
      "One beat is 5.6e21 eV for voxels 3.5e-29 m apart")
fig.savefig(h.HERE / "a_wall_opens_from_nothing.png", facecolor="white")
