"""The picture of this step. Left: a zigzag of the ohms from voxel to voxel, and what it does to the energy of light that is sent in and of the hum with its prestrain, stiff or soft. Right: a foam 16 voxel layers deep that starts uneven and runs downhill, its stiff prestrain eased in the middle by the same share on walls and seams."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from lr_build_added import *
from lr_balance import tip

INK, SOFT, GRID = "#191919", "#666666", "#e6e6e6"; WALL, SEAM, STIFF, LIGHT, SLACK = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})


def pane(ax, title, sub, x, y):
    ax.set_title(title, loc="left", fontsize=12.5, fontweight="bold", color=INK, pad=48); ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=9.8, color=SOFT, va="bottom", linespacing=1.35)
    ax.set_xlabel(x); ax.set_ylabel(y); ax.grid(True, axis="y", color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)


if __name__ == "__main__":
    top = math.log(1.2); zw, zs, w0, s0, lc, ll, aw, as_ = push(1., ask=top, rough=.1, places=True); pc = lambda x: 100 * np.expm1(x); H = 16; up_w, up_s = pc(lc[aw > .97 * top].mean()), pc(ll[as_ > .97 * top].mean()); mid = lambda z: z - H / 2
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 6.1), dpi=160, gridspec_kw=dict(width_ratios=[1, 1.25], wspace=.24, left=.065, right=.975, top=.835, bottom=.15)); fig.text(.065, .022, "Calculated on small model nets, not measured. Left: a ring of 120 voxels; stiff, its force goes as 1/gap²; soft, a force that never changes. Right: 304 walls and seams, one search downhill.", fontsize=8.8, color=SOFT)

    t, stiff, slack = np.array(tip()), np.array(zigzag(1.)), np.array(zigzag(-1.)); x = 100 * t[:, 0]; a.axhline(0, color="#bdbdbd", lw=1)
    for v, c in ((stiff[:, 1], STIFF), (slack[:, 1], SLACK), (t[:, 1], LIGHT)): a.plot(x, 100 * v, color=c, lw=2.2, solid_capstyle="round")
    a.plot([0], [0], "o", ms=9, color=INK, mec="white", mew=2, zorder=5); a.set_xlim(-31, 31); a.set_ylim(-5.4, 8.4); a.set_xticks([-30, -15, 0, 15, 30]); a.set_yticks([-4, -2, 0, 2, 4, 6, 8]); lab = dict(fontsize=10.5, color=INK, fontweight="medium", ha="center"); sub = dict(fontsize=9.8, color=SOFT, ha="center"); box = dict(fc="white", ec="none", pad=1.2, alpha=.9)
    a.text(0, 4.35, "Voxels with a stiff prestrain", **lab); a.text(0, 3.65, "a bowl: they roll back", bbox=box, **sub)
    a.annotate("Soft prestrain", (-21, 100 * np.interp(-.21, slack[:, 0], slack[:, 1])), (-22.3, .62), fontsize=10.5, color=INK, fontweight="medium", ha="center", arrowprops=dict(arrowstyle="-", color="#9a9a9a", lw=1, shrinkB=3))
    a.text(0, -3.55, "Light that is sent in", **lab); a.text(0, -4.25, "a hilltop: it tips away", bbox=box, **sub)
    a.annotate("all matched:\nboth rules rest here", (0.5, .06), (14.6, .92), fontsize=9.3, color=SOFT, arrowprops=dict(arrowstyle="-", color="#9a9a9a", lw=1, shrinkB=4), va="center", linespacing=1.3, bbox=box)
    pane(a, "Same resting place. Stiffness decides who stays there", "Change of energy as neighboring voxels stop matching,\nfor light that is sent in and for the vacuum's own hum", "Neighbors' ohms off, up and down by turns (%)", "Change of energy (% of the waves' own)")

    b.plot(np.r_[mid(zw), mid(zs)], pc(np.r_[w0, s0]), "o", ms=4.5, color="#c9c9c9", mec="none", zorder=1)
    for z, v, c, m, o in ((zw, lc, WALL, 12.5, 3), (zs, ll, SEAM, 6.5, 4)): i = np.argsort(z); b.plot(mid(z[i]), pc(v[i]), "o", ms=m, color=c, mec="white", mew=1., zorder=o)
    b.set_xlim(-8.4, 8.4); b.set_ylim(-34, 42); b.set_xticks([-8, -4, 0, 4, 8]); b.set_yticks([-30, -20, -10, 0, 10, 20, 30, 40]); near = lambda z, v, at: (mid(z)[np.argmin(abs(mid(z) - at))], pc(v[np.argmin(abs(mid(z) - at))]))
    b.annotate("Walls (capacitors) +%.0f%%" % up_w, near(zw, lc, .5), (2.1, 32), fontsize=10.5, color=INK, fontweight="medium", arrowprops=dict(arrowstyle="-", color="#9a9a9a", lw=1, shrinkB=5), va="center")
    b.annotate("Seams (coils) +%.0f%%" % up_s, near(zs, ll, -.33), (-5.6, 32), fontsize=10.5, color=INK, fontweight="medium", arrowprops=dict(arrowstyle="-", color="#9a9a9a", lw=1, shrinkB=5), va="center", ha="center")
    b.text(-8.2, -28.3, "gray: each wall and seam\nat the start, 10% uneven", fontsize=9.8, color=SOFT, va="center", linespacing=1.3, bbox=dict(fc="white", ec="none", pad=1.5))
    pane(b, "With a stiff prestrain walls and seams go up together", "A foam 16 voxel layers deep. In the middle the prestrain is eased by hand,\nby the same share on walls and on seams", "Voxel layers from the middle", "Shift from the even vacuum (%)")
    fig.savefig(os.path.join(OUT, "least-reflection-picture.png")); save("picture", {"walls and seams at the top, per cent": [up_w, up_s], "asked for": 20., "zigzag at 30 per cent: stiff, soft, light": [stiff[-1, 1], slack[-1, 1], t[-1, 1]]})
