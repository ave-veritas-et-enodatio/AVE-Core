"""The picture of the result: four pulls at one corner, and how far an electron flies by each rule. Reads out/, writes four_pulls_at_a_corner.png."""
import json
import os

import ho_limits as hl
import ho_net as ho
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})


def head(ax, title, under):
    ax.text(0, 1.135, title, transform=ax.transAxes, fontsize=14, fontweight="bold", va="bottom")
    ax.text(0, 1.115, under, transform=ax.transAxes, fontsize=10.5, color=SOFT, va="top", linespacing=1.35)


def chain(ax, steps, at, color):
    """pulls drawn nose to tail, centered on `at`; gives the start and the end"""
    p = np.vstack([[0, 0], np.cumsum(steps, axis=0)])
    p += at - (p.max(0) + p.min(0)) / 2
    for a, b in zip(p[:-1], p[1:]):
        ax.annotate("", b, a, annotation_clip=False, arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.7", color=color, lw=2.4, shrinkA=0, shrinkB=0, joinstyle="round"))
    ax.plot(*p[0], "o", color="white", mec=color, mew=2, ms=8, zorder=5)
    return p


def main():
    lim = json.load(open(os.path.join(ho.OUT, "limits.json")))
    fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.1), facecolor="white")
    fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.115, wspace=0.16)

    # one corner of an evened foam whose alike pulls miss by about the usual amount
    net = ho.foam("evened", 54, 0)
    seam, _, sign = ho.ports(net)
    d = net["n"][seam] * sign[:, :, None]
    miss = np.linalg.norm(d.sum(1), axis=1)
    usual = lim["evened"]["alike"]["pull"]
    pick = np.argsort(abs(miss - usual))[:40]
    w = net["w"][seam] / net["w"][seam].mean(1)[:, None]
    c = pick[np.argmin(abs(w[pick] - 1).max(1))]                                                 # of those the one whose triangles differ least, so that both chains look alike
    left = d[c].sum(0)
    x = left / np.linalg.norm(left)                                                              # look at it so that what is left over lies flat in the picture
    y = d[c, 0] - (d[c, 0] @ x) * x
    y /= np.linalg.norm(y)
    flat = np.stack([d[c] @ x, d[c] @ y], 1)
    order = np.argsort(np.arctan2(flat[:, 1], flat[:, 0]))                                       # by angle: the chain does not cross itself
    flat, pull = flat[order], w[c][order]
    head(a, "At a corner the four pulls have to cancel", "The four seams of one uneven corner, as pulls laid nose to tail, like four ropes\non a knot. A gap means that part of the electron's wave comes back")
    p = chain(a, flat, np.array([-1.5, 0.35]), ORANGE)
    a.plot(*p[[0, -1]].T, color=INK, lw=1.8, ls=(0, (2, 1.6)), zorder=4)
    q = chain(a, flat * pull[:, None], np.array([1.35, 0.35]), BLUE)
    assert np.linalg.norm(q[0] - q[-1]) < 1e-9
    mid = p[[0, -1]].mean(0)
    a.annotate("gap: %.1f of one pull" % miss[c], mid + np.array([0, 0.07]), xytext=mid + np.array([0.0, 0.42]), ha="center", va="bottom", fontsize=10.5, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    a.text(-1.5, -0.62, "all seams alike:\nthe chain does not close", ha="center", va="top", fontsize=11, linespacing=1.4)
    a.text(1.35, -0.62, "each seam as strong as the triangle\nit pierces: it always closes", ha="center", va="top", fontsize=11, linespacing=1.4)
    a.set(xlim=(-3, 3), ylim=(-1.6, 1.6))
    a.set_aspect("equal", adjustable="datalim")
    a.axis("off")

    # how far it flies
    e, f = lim["evened"], lim["fell"]
    s = np.geomspace(1.616e-35, 3.5e-29, 300)
    for side in ("top", "right"):
        b.spines[side].set_visible(False)
    b.grid(True, color=GRID, lw=1)
    b.set_axisbelow(True)
    b.tick_params(length=0)
    head(b, "How far an electron flies by each rule", "2.3 PeV, on an uneven foam that stands still, before chance bumps throw it off.\nIts own field is left out")
    b.axhline(hl.TURN, color=SOFT, lw=1.5, dashes=(6, 4))
    b.text(2.0e-35, hl.TURN * 6, "what the Crab nebula's electrons do at least: $7\\times10^{14}$ m", color=SOFT, fontsize=10.5)
    good = 6 * np.pi / (hl.K0 ** 6 * s ** 5 * np.sqrt(e["stop"]["W"] * f["stop"]["W"]))
    ok = good < 1e27
    b.plot(s[ok], good[ok], color=BLUE, lw=2, solid_capstyle="round")
    b.plot(s, 2 * np.pi / (e["alike"]["S"] * f["alike"]["S"] * hl.K0 ** 2 * s), color=ORANGE, lw=2, solid_capstyle="round")
    b.text(1.6e-32, 3e25, "each seam as strong\nas its triangle", fontsize=11, ha="right", va="top")
    b.text(1.7e-34, 2e-5, "all seams alike", fontsize=11)
    widest = np.mean([e["stop"]["size"], f["stop"]["size"]])
    b.plot(widest, hl.TURN, "o", color=BLUE, ms=9, mec="white", mew=1.6, zorder=5)
    b.annotate("clear for voxels up to\n$2.1\\times10^{-29}$ m", (widest, hl.TURN / 4), xytext=(1.5e-30, 3e8), ha="center", fontsize=10.5, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    b.annotate("a hundredth of an atom\nat the widest voxel", (3.3e-29, 3.5e-12), xytext=(1.5e-30, 3e-5), ha="center", fontsize=10.5, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    b.set(xscale="log", yscale="log", xlim=(1.616e-35, 4e-29), ylim=(1e-13, 1e27))
    b.set_yticks([1e-9, 1e-3, 1e3, 1e9, 1e15, 1e21, 1e27], ["$10^{-9}$ m", "$10^{-3}$", "$10^{3}$", "$10^{9}$", "$10^{15}$", "$10^{21}$", "$10^{27}$"])
    b.set_xlabel("width of a voxel in meters, from the Planck length to the widest voxel")
    b.minorticks_off()
    fig.savefig(os.path.join(ho.HERE, "four_pulls_at_a_corner.png"), dpi=160, facecolor="white")
    print("corner", c, "miss", miss[c], "triangles over their mean", np.round(pull, 3), "sizes", e["stop"]["size"], f["stop"]["size"], "ways", e["alike"]["crab_way"], f["alike"]["crab_way"])


if __name__ == "__main__":
    main()
