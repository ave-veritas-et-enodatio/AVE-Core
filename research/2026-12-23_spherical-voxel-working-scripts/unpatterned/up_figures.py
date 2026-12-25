"""The two pictures of the result note. Usage: up_figures.py MESHFILE (a sheet at rest kept by up_rest.py; the note shows small_14).

Run after up_light.py, up_rest.py and up_fell.py.
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import up_common as up

BLUE, ORANGE, INK, SOFT, GRID, AXIS = "#257de0", "#f47230", "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "DejaVu Sans"], "font.size": 11,
                     "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1, "figure.facecolor": "white"})


def shade(color, k):
    c = np.array(matplotlib.colors.to_rgb(color))
    k = k[:, None]
    return np.clip(np.where(k < .62, c * (.34 + k / .62 * .66), c + (1 - c) * (k - .62) / .38 * .6), 0, 1)


def within_box(tri):
    """The triangles of a sheet that repeats, cut off clean at the faces of the box from 0 to 1."""
    inside = ((tri > 0) & (tri < 1)).all((1, 2))
    keep = [tri[inside]]
    for t0 in tri[~inside]:
        for shift in np.stack(np.meshgrid(*[(-1, 0, 1)] * 3, indexing="ij"), -1).reshape(-1, 3):
            p = t0 + shift
            if (p.max(0) <= 0).any() or (p.min(0) >= 1).any():
                continue
            for d in range(3):
                for side in (0, 1):
                    q, h = [], (p[:, d] if side == 0 else 1 - p[:, d])
                    for i in range(len(p)):
                        j = (i + 1) % len(p)
                        if h[i] >= 0:
                            q.append(p[i])
                        if (h[i] >= 0) != (h[j] >= 0):
                            q.append(p[i] + h[i] / (h[i] - h[j]) * (p[j] - p[i]))
                    p = np.array(q)
                    if len(p) < 3:
                        break
                if len(p) < 3:
                    break
            if len(p) >= 3:
                keep.append(np.array([[p[0], p[i], p[i + 1]] for i in range(1, len(p) - 1)]))
    tri = np.concatenate(keep)
    n = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)
    return tri[n > 1e-9]


def draw(ax, s, t):
    p = s[t[:, 0]]
    tri = within_box(np.stack([p, p + up.wrap(s[t[:, 1]] - p), p + up.wrap(s[t[:, 2]] - p)], 1))
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1)[:, None]
    el, az = np.radians(20), np.radians(-58)
    eye = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    lamp = np.array([.25, -.6, .76])
    front = n @ eye > 0
    k = np.clip(abs(n @ (lamp / np.linalg.norm(lamp))), 0, 1)
    col = np.where(front[:, None], shade(BLUE, k), shade(ORANGE, k))
    far = tri.mean(1) @ eye
    col = 1 - (1 - col) * np.interp(far, [far.min(), far.max()], [.5, 1])[:, None]             # what lies deeper is paler
    ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolors=col, linewidths=.15, antialiaseds=False))
    ax.set(xlim=(0, 1), ylim=(0, 1), zlim=(0, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.1)
    ax.set_proj_type("ortho")
    ax.view_init(20, -58)
    ax.set_axis_off()


def sheets(mesh):
    f = up.cube_of_four(2).moved((.0123, .0271, .0377))
    s, t = up.mesh_of(f.on_grid(60))
    s = f.onto(s)
    z = np.load(mesh)
    fig = plt.figure(figsize=(10.4, 6.3), dpi=170)
    for x, (a, b), name, note in ((0, (s, t), "With a pattern", "four ports to each voxel, 64 voxels"),
                                  (.5, (z["s"], z["t"]), "With no pattern", "a random sheet taken to rest, %d voxels" % round(float(z["voxels"])))):
        draw(fig.add_axes([x + .02, 0, .46, .8], projection="3d", computed_zorder=False), a, b)
        fig.text(x + .25, .845, name, ha="center", fontweight="bold", fontsize=12.5)
        fig.text(x + .25, .808, note, ha="center", color=SOFT, fontsize=10.5)
    fig.suptitle("Both sheets are at rest: the bend averages to nought at every point", x=.02, y=.985, ha="left", fontsize=13.5, fontweight="bold")
    fig.text(.02, .915, "The surface between voxels and gaps, cut off at the faces of a box. Its voxel side is blue, its gap side orange.", ha="left", color=SOFT, fontsize=10.5)
    fig.savefig(up.HERE / "a_sheet_with_a_pattern_and_one_without.png")


def levels():
    rest = [r for r in up.rest_rows("small") if "rest" in r and r["through_itself"][0] <= 20 and r["bend"] < .02]
    f = up.cube_of_four(2).moved((.0123, .0271, .0377))
    s, t = up.mesh_of(f.on_grid(44))
    s = f.onto(s)
    s, _ = up.to_rest(s, t, f.A)
    R = .5 * (abs(np.linalg.det(f.A)) / 64) ** (1 / 3)
    M12 = up.stores(s, t, f.A)[2]
    r0 = np.sqrt(1 / np.linalg.eigvalsh(M12))
    lev, _ = up.electron(*up.on_mesh(s, t, f.A), f.A, R, cap=3.4, many=14)
    lev = lev / (4 / 3 * np.pi / 8 * 1)                                    # two thirds of 2 pi / L, with L = 8 R
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.9), dpi=170, sharey=True, gridspec_kw=dict(wspace=.08, left=.135, right=.985, top=.74, bottom=.17))
    g = np.random.default_rng(1)
    for ax, own, name in ((axs[0], r0 / r0.mean(), "Light's twelve longest waves"), (axs[1], lev, "The electron's fourteen lowest levels")):
        ax.plot(own, np.full(len(own), 1.0), "o", ms=8, mfc=BLUE, mec="white", mew=1, alpha=.9, clip_on=False, zorder=3)
        ax.set_title(name, loc="left", fontsize=11.5, color=INK)
        ax.grid(True, axis="x", color=GRID, lw=1)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    for r in rest:
        w = np.sqrt(np.array(r["rest"]["rates"]))
        axs[0].plot(w / w.mean(), g.uniform(-.17, .17, len(w)), "o", ms=5, mfc=ORANGE, mec="white", mew=.5, alpha=.75, zorder=3)
        v = np.array(r["levels"][:14]) / r["first"]
        axs[1].plot(v, g.uniform(-.17, .17, len(v)), "o", ms=5, mfc=ORANGE, mec="white", mew=.5, alpha=.75, clip_on=False, zorder=3)
    axs[0].set(xlim=(.6, 1.4), ylim=(-.5, 1.5), xlabel="rate, against the mean of the twelve")
    axs[1].set(xlim=(-.03, 1.4), xlabel="level, against that of the longest wave on an even sheet")
    axs[0].set_yticks([1, 0], ["with a\npattern", "with no\npattern"], color=INK)
    axs[1].annotate("the one light electron:\nat nought on every sheet", (0, .5), (.04, .5), va="center", color=INK, fontsize=10.5)
    fig.suptitle("Without a pattern the light electron stays at nought, but both kinds of wave run unevenly", x=.012, y=.975, ha="left", fontsize=13, fontweight="bold")
    fig.text(.012, .865, "Each dot is a wave. One ordered sheet of 64 voxels against %d sheets at rest with no pattern, of about 36 voxels each" % len(rest), ha="left", color=SOFT, fontsize=10.5)
    fig.savefig(up.HERE / "what_a_pattern_does_for_light_and_the_electron.png")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sheets(sys.argv[1])
    levels()
