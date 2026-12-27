"""One picture for question 157t (section 9MH). six_line_ends_two_can_be_light.png: levels of six kinds of line end on Kelvin's foam without end, against the wave, along one of its fourfold axes,
at the price at which each is as light as it can be. Ends that keep apart make their pairs along the seam, ends that share make them without a direction (co_sorts.py).
Usage: co_sorts_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from co_common import HERE
from co_picture import BLUE, INK, ORANGE, RIM, SOFT
from co_sorts import link, parts, ways
from co_uneven import skewed

SPEED = .5939325                                               # long waves of the electron's kind, a pair times a distance of neighboring voxels (Q2801)
WAVES = np.linspace(0, 2.2, 45)                                 # over one distance of neighboring voxels: from no wave at all to one of 6.4 seams
SAYS = {(0, .5): (True, "one speed, no trace:", "the electron's kind"), (0, 1.): (False, "one state in three stands still,", "and new voxels show"),
        (0, 1.5): (False, "two speeds,", "three to one"), (1, .5): (False, "new voxels show", ""),
        (1, 1.): (True, "one speed, no trace: the W's kind,", "but its price is far touchier"), (1, 1.5): (False, "new voxels show", "")}


def levels(S, share):
    net, (step, pair, price), length = skewed(0, "area")
    out, d = [], round(2 * S) + 1
    for k in WAVES:
        wave = np.array([k, 0, 0])
        A, D = (x.toarray() for x in parts(net, (step, pair, price), length, S, wave))
        if share:
            D = link(net, pair, pair, np.exp(1j * ways(net, length) @ wave), np.eye(d)).toarray()
            A = A + 2 * pair.sum() / net.n * np.eye(len(A))
            w = np.linalg.eigvals(np.block([[A, D], [-D.conj().T, -A]]))
        else:
            w = np.linalg.eigvalsh(np.block([[A, D], [D.conj().T, -A]]))
        out.append(np.sort(abs(w.real))[::2][:d])               # each comes twice, for an end and for its opposite
    out = np.array(out)
    return out * SPEED / (out[2].max() / WAVES[2])              # each kind's pull is set so that its fastest state keeps pace with light


def mark(ax, x, y, good):
    if good:
        ax.plot([x - .012, x - .003, x + .014], [y, y - .011, y + .014], color=BLUE, lw=3, solid_capstyle="round", solid_joinstyle="round", transform=ax.figure.transFigure, clip_on=False)
    else:
        for s in (1, -1):
            ax.plot([x - .010, x + .010], [y - s * .012, y + s * .012], color=ORANGE, lw=3, solid_capstyle="round", transform=ax.figure.transFigure, clip_on=False)


def draw(folder):
    fig = plt.figure(figsize=(9.6, 7.5), dpi=200)
    fig.text(.03, .952, "Six kinds of line end. Only two can be light, run at one speed\nand let new voxels in unnoticed", fontsize=15.5, fontweight="bold", color=INK, va="center", linespacing=1.3)
    for j, name in enumerate(("half a unit of turning", "one unit", "one and a half")):
        fig.text(.17 + .28 * j + .115, .866, name, fontsize=12, fontweight="bold", color=INK, ha="center")
    for i, (name, under) in enumerate((("keep apart", "two alike never\nat one corner"), ("share", "any number\nat one corner"))):
        top = .84 - .395 * i
        fig.text(.03, top - .10, name, fontsize=12, fontweight="bold", color=INK, va="center")
        fig.text(.03, top - .152, under, fontsize=9.5, color=SOFT, va="center", linespacing=1.3)
        for j, S in enumerate((.5, 1., 1.5)):
            good, one, two = SAYS[i, S]
            x = .17 + .28 * j
            ax = fig.add_axes([x, top - .25, .235, .25])
            y = levels(S, bool(i))
            for n in range(y.shape[1] - 1, -1, -1):
                slow = i == 0 and y[-1, n] < .8 * y[-1].max()
                ax.plot(WAVES, y[:, n], color=ORANGE if slow else BLUE if good else RIM, lw=2.6, zorder=3 if slow else 4, solid_capstyle="round")
            ax.set_xlim(0, WAVES[-1]), ax.set_ylim(0, 1.45)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
            for side in ("left", "bottom"):
                ax.spines[side].set_color(RIM)
            ax.set_xticks([]), ax.set_yticks([0, 1], ["0", "1 pair" if j == 0 else "1"], fontsize=8.5, color=SOFT)
            ax.tick_params(length=0)
            ax.text(.03, .99, "energy", fontsize=8.5, color=SOFT, va="top", transform=ax.transAxes)
            ax.text(1, -.03, "shorter waves", fontsize=8.5, color=SOFT, ha="right", va="top", transform=ax.transAxes)
            mark(ax, x + .012, top - .309, good)
            fig.text(x + .034, top - .309, one + ("\n" + two if two else ""), fontsize=9.5, color=INK, va="center", linespacing=1.3)
    fig.text(.03, .036, "Levels worked out on Kelvin's foam, each kind's pull set so that its fastest state keeps pace with light. One pair is 1,769 J at a voxel distance of\n"
             "3.5e-29 m, an electron weighs 5e-17 of that. An end with no turning at all can be light only if it shares.", fontsize=8.5, color=SOFT, va="center", linespacing=1.35)
    fig.savefig(Path(folder) / "six_line_ends_two_can_be_light.png", facecolor="white")


if __name__ == "__main__":
    draw(sys.argv[1] if len(sys.argv) > 1 else HERE)
