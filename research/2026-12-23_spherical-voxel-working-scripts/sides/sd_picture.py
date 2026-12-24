"""Draws two_states_one_electron.png: the electron's wave on the wall between the two states of the medium, and its weight against the voxels' share of space for four grain sizes.
Usage: sd_picture.py          (needs the middle_* and gather_28 files; works the wave out anew, a few seconds)"""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from scipy.interpolate import RectBivariateSpline
from sd_medium import Medium, nearest

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, WAVE, IN, OUT = "#191919", "#666666", "#e7e7e7", "#f47230", "#cfe2fa", "#f3f2ee"
RAMP = ["#9cc6f7", "#5b9ff0", "#257de0", "#0f4f9e"]                                              # one hue, finer grain darker
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def wave(m):
    """How much of the electron is at each grain point, all four of its levels together, at the share where it weighs nothing."""
    s = Medium(m); c = s.at_share(load("middle_%d" % m)["share without weight"])
    e, u = nearest((s.turn @ s.rate(c)).tocsr(), 2); assert (abs(e) * s.R < 1e-6).all()
    p = (abs(u) ** 2).sum(1).reshape(-1, 2).sum(1)
    return s, c, p + p[s.index(-m // 2 - s.n)]


def cut(ax, m=20):
    """A plane through voxels and their necks: one way along (1,1,0), the other along (0,0,1)."""
    s, c, p = wave(m); n = np.arange(-2 * m, 3 * m + 1); i, l = np.meshgrid(n, n, indexing="ij")
    f = RectBivariateSpline(n, n, p[s.index(np.c_[i.ravel(), i.ravel(), l.ravel()])].reshape(i.shape))
    x, z = np.linspace(-19, 31, 1000), np.linspace(-21.6, 20.6, 740); d = np.clip(f(x, z), 0, None).T
    X, Z = np.meshgrid(x * math.pi / m, z * math.pi / m); inside = np.cos(X) ** 2 * np.cos(Z) - np.sin(X) ** 2 * np.sin(Z) > c
    k = .95 * (d / d.max())[..., None] ** .9; tint = np.where(inside[..., None], to_rgb(IN), to_rgb(OUT))
    box = [x[0] * math.sqrt(2) / s.R, x[-1] * math.sqrt(2) / s.R, z[0] / s.R, z[-1] / s.R]
    ax.imshow(tint * (1 - k) + np.array(to_rgb(WAVE)) * k, extent=box, origin="lower", interpolation="bilinear"); ax.set_xticks([]); ax.set_yticks([])
    for side in ax.spines.values(): side.set_visible(False)
    a, b = box[1] - 1.25, box[3] - .22
    ax.plot([a, a + 1], [b, b], color=INK, lw=2, solid_capstyle="butt"); ax.text(a + .5, b - .08, "one voxel radius", ha="center", va="top", fontsize=8.5, color=INK)


def curves(ax):
    ax.axhline(0, color="#b9b9b9", lw=1, zorder=1); ax.axvline(50, color=GRID, lw=1, zorder=0)
    x = np.array([45.2, 50.9]); ax.plot(x, -1.7534 * (x / 100 - .5), color="#8a8a8a", lw=1.4, ls=(0, (4, 3)), zorder=2); ax.text(47.25, .079, "smooth surface\nwithout grain", color=SOFT, fontsize=8.8, va="top")
    for tone, name in zip(RAMP, ("middle_10", "middle_14", "middle_20", "gather_28")):
        q = load(name); h = np.array(q["share tried"]) * 100; w = np.array(q["weight there"]) / (1.5 * np.mean(q["top speed"])); o = np.argsort(h); ends = [h.argmin(), h.argmax()]
        ax.plot(h[o], w[o], color=tone, lw=2, zorder=3); ax.plot(h[ends], w[ends], ls="none", marker="o", ms=4.5, color=tone, zorder=4); ax.plot([q["share without weight"] * 100], [0], marker="o", ms=9, color=tone, mec="white", mew=1.6, zorder=5)
        ax.text(50.25, w[ends[1]], "%d%s" % (q["radius in grains"], " grains to a radius" if name == "middle_10" else ""), color=INK, fontsize=9, va="center")
    ax.set_xlim(40, 54.4); ax.set_ylim(-.185, .085); ax.set_xticks([42, 44, 46, 48, 50], ["42", "44", "46", "48", "50%"]); ax.set_yticks([-.15, -.1, -.05, 0, .05]); ax.tick_params(color=GRID, labelcolor=SOFT, labelsize=9)
    for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.set_xlabel("space inside voxels", color=SOFT, fontsize=9); ax.text(40.1, .079, "electron's weight, in surface\nspeed over voxel radius", color=SOFT, fontsize=8.8, va="top")


fig, (left, right) = plt.subplots(1, 2, figsize=(11.4, 4.8), dpi=160, facecolor="white")
cut(left); curves(right)
for ax, title, below in ((left, "The electron sits on the wall between two states", "Blue: voxels, in one state. Pale: gaps, in the other. Orange: the electron.\nThe same state on both sides would leave it nowhere to live."),
                         (right, "Unlike sides do not balance at half and half", "Large dots: where the weight is nought. It misses one half by about\nhalf a grain, so a finer grain comes closer.")):
    ax.text(0, 1.155, title, transform=ax.transAxes, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); ax.text(0, 1.03, below, transform=ax.transAxes, color=SOFT, fontsize=9.3, va="bottom", linespacing=1.35)
fig.text(.012, .014, "Four-port net, calculated. Left: a cut through voxels and their necks, 10 grains to a voxel radius. The real electron's weight asks for an offset of 3 parts in 10$^{16}$, far too small to draw.", color=SOFT, fontsize=8.3)
fig.subplots_adjust(left=.012, right=.988, top=.805, bottom=.15, wspace=.11)
fig.savefig(os.path.join(HERE, "two_states_one_electron.png"), facecolor="white")
