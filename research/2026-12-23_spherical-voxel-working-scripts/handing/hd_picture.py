"""Two pictures. Titles and lines of the first one put right 2026-12-26 after an independent check (hd_check.py): momentum goes with the flow, and no voxel was measured.
momentum_hands_voxels_along.png   one rule, three flows: a mass under way, a turning one, one that falls in (drawn from the formulas, lengths not to scale)
the_drain_starts_and_chokes.png   strength of the drain for whatever falls; where voxels and the star's skin go
Usage: python hd_picture.py   (about ten seconds)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                        # noqa: E402
import numpy as np                                                     # noqa: E402

from hd_common import FULL, HERE, load, math                           # noqa: E402
from hd_shell import CH, SHELLS, Shell, late, where                    # noqa: E402

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.edgecolor": GRID, "axes.linewidth": 1})


def head(ax, title, sub, y=1.15, gap=0.085):
    ax.text(0, y, title, transform=ax.transAxes, fontsize=12, fontweight="bold", va="bottom")
    ax.text(0, y - 0.02, sub, transform=ax.transAxes, color=SOFT, fontsize=9.6, linespacing=1.4, va="top")


def flows():
    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.9), dpi=200)
    fig.subplots_adjust(left=0.012, right=0.988, top=0.80, bottom=0.075, wspace=0.05)
    shapes = [
        ("Momentum in a line: they go along", "The Earth under way at 370 km/s: 0.9 mm a second beside it, 1.0\nahead and behind, by the law that the orbits of planets ask for.",
         lambda n: 3.5 * np.array([1, 0]) + 0.5 * n * n[0], 1),
        ("Momentum round an axis: they whirl", "The turning Earth: 0.2 millionths of a meter a second at the equator.\nMeasured are gyroscopes that turn in orbit. No voxel was seen to move.", lambda n: np.array([-n[1], n[0]]), 2),
        ("Inward momentum: they run in", "A star that falls in: 0.32 of light's speed at the edge, once settled.\nWhat stays behind is a black hole that goes on draining.", lambda n: -n, 2)]
    for ax, (t, sub, f, power) in zip(axes, shapes):
        ax.set_xlim(-4.75, 4.75)
        ax.set_ylim(-4.1, 4.1)
        ax.set_aspect("equal")
        ax.axis("off")
        head(ax, t, sub, y=1.12)
        for R, k in ((1.75, 10), (2.75, 16), (3.75, 22)):
            for q in range(k):
                w = 2 * math.pi * (q + 0.5) / k
                n = np.array([math.cos(w), math.sin(w)])
                v = f(n)
                L = np.linalg.norm(v)
                size = (0.95 if power == 1 else 1.05) * (1.75 / R) ** (0.55 * power) * (L / 4 if power == 1 else 1)
                d = v / L * size
                p = R * n
                ax.annotate("", p + d / 2, p - d / 2, arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.7, shrinkA=0, shrinkB=0, mutation_scale=10))
        ax.add_patch(plt.Circle((0, 0), 0.85, fc=ORANGE, ec="white", lw=2, zorder=5))
        if t.startswith("Momentum in"):
            ax.annotate("", (0.55, 0), (-0.55, 0), arrowprops=dict(arrowstyle="-|>", color="white", lw=2.6, mutation_scale=16), zorder=6)
        elif t.startswith("Momentum round"):
            a = np.linspace(0.6, 5.6, 60)
            ax.plot(0.48 * np.cos(a), 0.48 * np.sin(a), color="white", lw=2.6, zorder=6)
            ax.annotate("", (0.48 * math.cos(5.95), 0.48 * math.sin(5.95)), (0.48 * math.cos(5.5), 0.48 * math.sin(5.5)), arrowprops=dict(arrowstyle="-|>", color="white", lw=2.6, mutation_scale=16), zorder=6)
        else:
            for w in (0.25, 0.75, 1.25, 1.75):
                n = np.array([math.cos(w * math.pi), math.sin(w * math.pi)])
                ax.annotate("", 0.18 * n, 0.74 * n, arrowprops=dict(arrowstyle="-|>", color="white", lw=2.4, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=6)
    fig.text(0.012, 0.035, "Orange: the mass and its momentum. Blue: how voxels move against the far stars. Directions are worked; lengths are not to scale. A mass at rest has no momentum of any of the three kinds, and nothing flows.",
             color=SOFT, fontsize=9.6)
    fig.savefig(HERE / "momentum_hands_voxels_along.png")
    plt.close(fig)


def bare(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def track(sh):
    """T after the skin has passed the edge, R, C."""
    T2, stop = sh.T(2.0), sh.stop()
    sign = -1 if sh.C(stop + 1e-3) < FULL else 1
    top = min(sh.R0 * 0.9999, 14)
    pts = []
    for R in stop + (top - stop) * np.geomspace(1, 1e-3, 220):
        if abs(sh.W(R)) > 1e-4:
            pts.append((sh.T(R) - T2, R, sh.C(R)))
    for k in np.linspace(math.log10(abs(sh.d(stop + (top - stop) * 1e-3))), -9, 60):
        R = late(sh, sign * 10**k)
        pts.append((sh.T(R, sign * 10**k) - T2, R, math.sqrt(CH + sign * 10**k)))
    return np.array(sorted(pts))


def drain():
    fig, (a, b) = plt.subplots(1, 2, figsize=(15.6, 6.4), dpi=200, gridspec_kw=dict(width_ratios=[1, 1]))
    fig.subplots_adjust(left=0.045, right=0.985, top=0.80, bottom=0.115, wspace=0.13)

    # ---- a: strength against time
    names = {"from rest at 2.5 m": ("shell let go close to the edge", ORANGE), "from rest at 3 m": ("", ORANGE), "from rest at 10 m": ("", BLUE), "from rest far away": ("shell from far away", BLUE),
             "coming in with 0.99 c": ("shell almost as fast as light", BLUE)}
    for sh in SHELLS:
        if sh.name not in names:
            continue
        t = track(sh)
        a.plot(t[:, 0], t[:, 2], color=names[sh.name][1], lw=2, solid_capstyle="round", zorder=3)
    ball = load("ball.json")[2]["curve"]
    a.plot([r[1] for r in ball], [r[2] for r in ball], color=BLUE, lw=2, ls=(0, (4, 2)), zorder=3)
    a.axhline(FULL, color=INK, lw=1, zorder=2)
    a.text(16, FULL - 0.03, "1.299, set by the mass alone", ha="right", va="top", fontsize=9.6)
    small = dict(fontsize=9.4, color=SOFT, linespacing=1.3)
    a.text(0.35, 2.12, "shell almost as fast as light", va="bottom", **small)
    a.text(-5.9, 2.02, "shell from\nfar away", va="bottom", **small)
    a.annotate("ball of dust from\nfar away (dashed)", (0.12, 1.43), (-5.5, 1.345), arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.8, shrinkA=2, shrinkB=1), va="bottom", **small)
    a.text(1.0, 0.93, "shells let go close to the edge", va="bottom", **small)
    a.set_xlim(-6, 16)
    a.set_ylim(0.5, 2.45)
    a.axvline(0, color=GRID, lw=1, zorder=1)
    a.text(0.15, 0.53, "skin passes the edge", color=SOFT, fontsize=9.4)
    a.grid(axis="y", color=GRID, lw=0.8)
    bare(a)
    a.set_xlabel("far time, in GM/c³ (49 microseconds for ten suns, 21 seconds for our galaxy's hole)")
    head(a, "Whatever falls in, the drain ends at one strength", "Strength in units of (GM/c²)² c. Blue comes to it from above, orange from below.")

    # ---- b: where voxels go. The room inside a voxel's sphere stays the same: that is the count
    s = Shell("", 1.0)
    T2 = s.T(2.0)
    stop = s.stop()
    Rs = list(stop + (9.0 - stop) * np.geomspace(1, 2e-3, 220))
    ds = [s.d(R) for R in Rs]
    for k in np.linspace(math.log10(ds[-1]), -7.5, 60)[1:]:
        Rs.append(late(s, 10**k))
        ds.append(10**k)
    T = np.array([s.T(R, d) - T2 for R, d in zip(Rs, ds)])
    b.plot(T, Rs, color=ORANGE, lw=2.6, zorder=5)
    for r0 in (1.2, 2.0, 3.0, 4.0, 5.0, 6.0):
        b.plot(T, [where(s, r0, R, d) for R, d in zip(Rs, ds)], color=BLUE, lw=1.8, zorder=4)
    b.axhline(2, color=INK, lw=1, ls=(0, (1, 2)), zorder=2)
    b.axhline(1.5, color=INK, lw=1, zorder=2)
    b.text(17.85, 2.06, "edge", ha="right", va="bottom", fontsize=9.6)
    b.text(-17.6, 1.55, "3/4 of the edge's radius", va="bottom", fontsize=9.6)
    b.text(-15.4, 6.95, "the star's skin", fontsize=9.6, color=SOFT)
    b.text(-11.6, 6.12, "voxels, each standing still until the skin has passed it", fontsize=9.4, color=SOFT, va="bottom")
    b.text(-17.6, 1.0, "voxels it never reaches", fontsize=9.4, color=SOFT, va="center", bbox=dict(fc="white", ec="none", pad=1.5))
    b.set_xlim(-18, 18)
    b.set_ylim(0.8, 7.6)
    b.grid(axis="y", color=GRID, lw=0.8)
    bare(b)
    b.set_xlabel("far time, in GM/c³, from the moment the skin passes the edge")
    head(b, "Voxels run out of beats near 3/4 of the edge's radius", "Radius in GM/c². Star from far away. Behind the edge this is a guess that nothing can probe.")
    fig.savefig(HERE / "the_drain_starts_and_chokes.png")
    plt.close(fig)


if __name__ == "__main__":
    flows()
    drain()
