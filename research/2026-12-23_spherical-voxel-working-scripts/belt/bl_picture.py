"""The picture of the result: how the ways round cancel on squares and on foam, and what each case leaves of a light electron.

Middle: the five ways round one wall of foam 4, with the turns that the filled levels chose. Writes ways_round.png."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import bl_common as bl

INK, SOFT, REST = "#191919", "#666666", "#9aa7b4"
ONE, TWO = "#f47230", "#257de0"


def ways_round(net, phase):
    """For each wall the crossings that lead round it, one number for each seam on its rim."""
    f = 2 * np.pi * net.turns(phase)
    out = [[] for _ in net.hop]
    L = net.loops
    for r in range(L.shape[0]):
        w, sg = L.indices[L.indptr[r]:L.indptr[r + 1]], L.data[L.indptr[r]:L.indptr[r + 1]]
        for a in range(3):
            out[w[a]].append(net.hop[w].prod() / net.hop[w[a]] * np.exp(1j * sg[a] * f[r]))
    return [np.array(z) for z in out]


def arrow(ax, a, b, color, lw=2.6):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.55", color=color, lw=lw, shrinkA=0, shrinkB=0, joinstyle="miter"))


def example():
    """The ways round one five-sided wall: the middle one, by what is left over, of all in the six foams whose five ways are alike in size."""
    pool = []
    for seed, n in ((1, 48), (2, 56), (3, 64), (4, 72), (5, 80), (6, 96)):
        ways = ways_round(bl.foam(n, seed), np.load(bl.HERE / "out" / ("random_%d.npz" % seed))["x"])
        pool += [z / np.abs(z).sum() for z in ways if len(z) == 5 and np.abs(z).min() > 0.35 * np.abs(z).max()]
    pool.sort(key=lambda z: abs(z.sum()))
    z = pool[len(pool) // 2]
    print("%d walls with five sides alike in size; on the middle one the ways round leave %.2f of what they would unturned" % (len(pool), abs(z.sum())))
    z = z[np.argsort(np.angle(z))]
    return z * np.exp(-1j * np.angle(z[0]))


def panel(fig, x, wide, span):
    """Axes in equal steps both ways, `span` wide, centred on nought."""
    ax = fig.add_axes([x, 0.36, wide, 0.42])
    high = span * (0.42 * fig.get_figheight()) / (wide * fig.get_figwidth())
    ax.set_xlim(-span / 2, span / 2), ax.set_ylim(-high / 2, high / 2)
    ax.axis("off")
    return ax


def main():
    z = example()
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
    fig = plt.figure(figsize=(13.2, 6.6), dpi=130, facecolor="white")
    fig.text(0.02, 0.94, "Filled levels want all ways round to cancel: half a turn on squares, no special turn on foam", fontsize=15.5, weight="bold")
    heads = [("Squares, one plain state a voxel", "two ways round from corner to corner"),
             ("Foam, one plain state a voxel", "about five ways round every wall, any turn allowed"),
             ("A unit with two states", "each wall turns it by half a turn")]
    ends = [("Two light electrons, exactly alike.", "Light's noise does not part them, and atoms\nhave no room for a second one."),
            ("No light electron.", "Every carrier weighs more than a hop.\nLeft and right turns average out."),
            ("One light electron, also on foam,", "if its two halves are tied at each contact too.\nIts two states, the half unit, are put in.")]
    for c, ((a, b), (d, e)) in enumerate(zip(heads, ends)):
        x = 0.02 + c * 0.333
        fig.text(x, 0.855, a, fontsize=13, weight="bold")
        fig.text(x, 0.812, b, fontsize=11, color=SOFT)
        fig.text(x, 0.165, d, fontsize=12.5, weight="bold")
        fig.text(x, 0.068, e, fontsize=11, color=INK, linespacing=1.45)
        if c:
            fig.add_artist(plt.Line2D([x - 0.014] * 2, [0.06, 0.88], color="#dddddd", lw=1))

    def note(x, text):
        fig.text(x, 0.345, text, ha="center", va="top", fontsize=10.8, color=SOFT, linespacing=1.45)

    corners = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], float)
    ax = panel(fig, 0.015, 0.155, 3.0)
    arrow(ax, (-.78, -1), (.76, -1), ONE), arrow(ax, (1, -.78), (1, .76), ONE)
    arrow(ax, (-1, -.78), (-1, .76), TWO), arrow(ax, (-.78, 1), (.76, 1), TWO)
    ax.plot(*corners.T, "o", ms=17, color=REST, zorder=5)
    note(0.0925, "the two ways")
    ax = panel(fig, 0.175, 0.13, 2.4)
    arrow(ax, (-.12, -1), (-.12, 1), ONE), arrow(ax, (.12, 1), (.12, -1), TWO)
    note(0.24, "half a turn apart:\nthe sum is nothing")

    ax = panel(fig, 0.345, 0.155, 2.7)
    p = np.array([[np.cos(t), np.sin(t)] for t in np.pi / 2 + 2 * np.pi * np.arange(5) / 5])
    ax.fill(*p.T, color="#eef1f4", zorder=1)
    ax.plot(*np.vstack([p, p[:1]]).T, color=REST, lw=2.5, zorder=2)
    ax.plot(*((p + np.roll(p, -1, 0)) / 2).T, "o", ms=13, color=ONE, zorder=3)
    ax.text(0, -.02, "wall", ha="center", va="center", fontsize=11, color=SOFT)
    note(0.4225, "a way round over\neach of its seams")
    ax = panel(fig, 0.505, 0.14, 0.62)
    path = np.r_[0, np.cumsum(z)]
    path = path - (path.real.max() + path.real.min()) / 2 - 1j * (path.imag.max() + path.imag.min()) / 2
    for a, b in zip(path[:-1], path[1:]):
        arrow(ax, (a.real, a.imag), (b.real, b.imag), ONE, 2.4)
    note(0.575, "end to end they close as\nfar as they can, like the\nphases of a balanced supply")

    ax = panel(fig, 0.69, 0.29, 5.6)
    arrow(ax, (-.78, -1), (.76, -1), TWO), arrow(ax, (1, -.78), (1, .76), TWO)
    arrow(ax, (.78, 1), (-.76, 1), TWO), arrow(ax, (-1, .78), (-1, -.76), TWO)
    ax.plot(*corners.T, "o", ms=17, color=REST, zorder=5)
    for at, ha, name in (((0, -1.36), "center", "half a turn about x"), ((1.32, 0), "left", "about y"), ((0, 1.36), "center", "about x"), ((-1.32, 0), "right", "about y")):
        ax.text(*at, name, ha=ha, va="center", fontsize=11)
    note(0.835, "once round: a minus sign, from the facings alone\nround a seam of three: a quarter turn, left for one\nstate and right for the other, so no hand is left over")
    fig.savefig(bl.HERE / "ways_round.png")


if __name__ == "__main__":
    main()
