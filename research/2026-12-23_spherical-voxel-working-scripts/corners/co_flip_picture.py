"""The 90 degrees at a corner of a foam, and what the vacuum's energy picks. Writes a_crossing_turns_a_corner_by_a_third.png from the stored runs of
co_angle.py, co_windings.py, co_flip.py and co_signs.py, and all_flip_costs_the_vacuum_least.png, its last part alone."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

from co_common import HERE, OUT, load
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT, look
from co_table import summed

JOULE = 1.054571817e-34 * 299792458 / (.383 * 3.5e-29) * .75      # a pair on a seam of the widest voxel, Kelvin's foam


def axis(fig, place, words, bottom):
    ax = fig.add_axes(place)
    ax.set_xlabel(bottom, color=INK), ax.set_ylabel(words, color=INK)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.tick_params(colors=SOFT), ax.grid(axis="y", color=PALE, lw=1), ax.set_axisbelow(True)
    return ax


def stored(pattern, other=False):
    return [x for f in sorted(OUT.glob(pattern)) if f.name.endswith("_other.json") == other for x in load(f.name)]


def levels(ax):
    """The ways to count as steps over the lowest one, for three nets. The closest rival alone where the others were not summed up to five seams."""
    exact = {(x["net"], x["price"]): x["level"][-1] for x in stored("signs_exact_*.json")}
    rows = []
    for net, name in (("kelvin", "endless foam\n(Kelvin's)"), ("ports", "endless net\nof four ports")):
        got = []
        for other in (False, True):
            pieces = stored(f"signs_pieces_{net}_p-p_5_*.json", other)
            if pieces:
                got.append(min(summed(pieces, "3" + square)[-1, 0] for square in ("+-" if net == "kelvin" else "+")) - exact[net, 3.])
        rows.append((name, got))
    base = min(x["exclude"] for x in stored("flip_gate_whole_.75_3_*.json"))
    rows.append(("smallest\nwhole foam", [min(x["level"] for x in stored(f"signs_ends_whole_{way}_*.json", other)) - base for other in (False, True) for way in ("p-p", "mmp", "pmm") if stored(f"signs_ends_whole_{way}_*.json", other)]))
    for k, (name, got) in enumerate(rows):
        for y in got:
            ax.plot([k - .3, k + .3], [y * JOULE] * 2, color=SOFT, lw=3, solid_capstyle="butt", zorder=3)
        ax.plot([k - .3, k + .3], [0, 0], color=BLUE, lw=6, solid_capstyle="butt", zorder=4)
        ax.text(k, min(got) * JOULE - 12, f"{min(got) * JOULE:.0f} J", ha="center", va="top")
    ax.text(1, 22, "all flip: never two in one place", ha="center", color=INK, fontweight="bold")
    ax.text(0, max(rows[0][1]) * JOULE + 14, "other ways\nto count", ha="center", color=SOFT)
    ax.set_xlim(-.45, 2.45), ax.set_ylim(-30, max(max(g) for _, g in rows) * JOULE * 1.08)
    ax.set_xticks(range(3), [n for n, _ in rows])
    ax.set_ylabel("vacuum's energy above its lowest, J\n(each corner and kind, widest voxel)", color=INK)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(RIM)
    ax.tick_params(colors=SOFT), ax.grid(axis="y", color=PALE, lw=1), ax.set_axisbelow(True)


def alone():
    """The steps by themselves, for a quick look."""
    plt.rcParams.update({"font.size": 12, "text.color": INK})
    fig = plt.figure(figsize=(8, 5.4), dpi=200)
    levels(fig.add_axes([.13, .13, .84, .72]))
    fig.text(.13, .93, "Flip one, all flip: the vacuum's cheapest way to count", fontsize=15, fontweight="bold", va="center")
    fig.savefig(HERE / "all_flip_costs_the_vacuum_least.png", facecolor="white")


def main():
    plt.rcParams.update({"font.size": 11, "text.color": INK})
    fig = plt.figure(figsize=(17, 5.6), dpi=200)
    head = lambda x, s: fig.text(x, .925, s, ha="center", va="center", fontsize=13, fontweight="bold")

    ax = fig.add_axes([.01, .13, .29, .72])             # the cube, its three axes, the four seams
    ax.set_aspect("equal"), ax.axis("off")
    C = np.array([(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    P = lambda v: look(v, 33, 20)
    for i in range(8):
        for j in range(i):
            if np.abs(C[i] - C[j]).sum() == 2:
                ax.plot(*P(C[[i, j]]).T, color=RIM, lw=1.1, zorder=1)
    for v in np.diag((1.75, 1.9, 1.6)):
        ax.plot(*P(np.array([-v, v])).T, color=ORANGE, lw=2.2, ls=(0, (5, 3)), zorder=2)
    seams = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
    for v in seams:
        ax.plot(*P(np.array([0 * v, v])).T, color=BLUE, lw=7, solid_capstyle="round", zorder=3)
    ax.add_patch(Circle((0, 0), .09, fc=INK, ec="white", lw=1.5, zorder=6))
    up, first = P(np.array([0, 0, 1.6]))[0], P(seams[0])[0]
    ax.text(up[0] - .12, up[1] - .06, "axis of a half turn", ha="right", va="center")
    ax.text(first[0] + .14, first[1] + .06, "seam", va="center")
    ax.set_xlim(-2.2, 2.2), ax.set_ylim(-1.75, 1.8)
    head(.155, "Four seams at a corner give\nthree axes at 90 degrees")
    fig.text(.155, .045, "Each seam crossed turns the corner by a third of a turn.\nIn by one seam and out by another adds up to half a turn.", ha="center", fontsize=10.5, color=SOFT)

    ax = axis(fig, [.385, .16, .255, .68], "vacuum's energy above its lowest, J\n(each corner and kind, widest voxel)", "turn of the corner for each seam crossed, in degrees")
    many = {x["angle"]: x["level"] for f in OUT.glob("windings_many_foam2_.75_3_*.json") for x in load(f.name)}
    one = {}
    for f in OUT.glob("angle_curve_whole_.75_3_-1_*.json"):
        for k, v in load(f.name)["rows"]:
            one[k] = min(v, one.get(k, 9.))
    for d, color in ((many, BLUE), (one, INK)):
        x = np.array(sorted(d))
        y = (np.array([d[k] for k in x]) - min(d.values())) * JOULE
        ax.plot(x, y, "-o", color=color, lw=2.2, ms=6, mec="white", mew=1, zorder=3)
    for x, side in ((0, "left"), (120, "right")):
        ax.axvline(x, color=ORANGE, lw=1.6, ls=(0, (5, 3)), zorder=1)
        ax.text(x + (4 if side == "left" else -4), 1960, "all loops close", ha=side)
    ax.set_xlim(-6, 186), ax.set_ylim(-140, 2100), ax.set_xticks(range(0, 181, 30))
    ax.text(50, 1420, "very many kinds\nof particle"), ax.text(5, 190, "one kind,\nsmallest foam")
    head(.51, "The vacuum's energy is lowest\nat a third of a turn")

    levels(fig.add_axes([.735, .16, .255, .68]))
    head(.86, "Of the ways to count that favor no\ndirection, \"all flip\" costs least")
    fig.savefig(HERE / "a_crossing_turns_a_corner_by_a_third.png", facecolor="white")


if __name__ == "__main__":
    main()
    alone()
