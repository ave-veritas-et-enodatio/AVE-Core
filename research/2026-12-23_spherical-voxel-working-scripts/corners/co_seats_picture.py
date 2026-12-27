"""How much room does a voxel's corner need? Three corners side by side (question 157w). Writes four_switches_are_room_enough.png.
The numbers under the corners are written in here; they come from co_seat.py, co_seat_box.py and co_switch.py, in kJ at voxels of 1e-31 m, where one pair is 619 kJ.
Usage: co_seats_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

from co_common import HERE
from co_picture import BLUE, INK, RIM, SOFT, corner

PANELS = [("One switch for everybody", ["any line's end"], [1], "No.", "Even at the best price an\nelectron keeps 400 kJ at rest,\nonce there are three kinds."),
          ("One for each kind", ["electron", "muon", "tau"], [1, 0, 0], "No.", "Two electrons just keep apart,\nbut one alone stays heavy:\n400 to 1,100 kJ."),
          ("Four for each kind", ["electron, spin up", "electron, spin down", "positron, spin up", "positron, spin down"], [1, 0, 0, 0], "Yes.",
           "The vacuum settles on the flip\nrule by itself. That is its cheapest\nway, by 20 to 55 kJ a corner.")]


def switch(ax, x, y, on, size=.36):
    h = size / 2
    ax.add_patch(FancyBboxPatch((x, y - h / 2), size, h, boxstyle=f"round,pad=0,rounding_size={h / 2}", facecolor=BLUE if on else RIM, edgecolor="none", zorder=5))
    ax.add_patch(Circle((x + (size - h / 2 if on else h / 2), y), h * .36, facecolor="white", edgecolor="none", zorder=6))


if __name__ == "__main__":
    where = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    W, H = 10.4, 5.2
    fig = plt.figure(figsize=(W, H), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(0, H), ax.set_aspect("equal"), ax.axis("off")
    ax.text(.45, H - .38, "Four plain on/off switches at a voxel's corner are room enough to keep two electrons apart", fontsize=13, fontweight="bold", color=INK, va="center")
    ax.text(.45, H - .72, "What could sit at a corner of the foam, where four voxels meet. An electron there switches one of them on, and a switch that is on can't take another.", fontsize=9.6, color=SOFT, va="center")
    for k, (head, names, state, verdict, why) in enumerate(PANELS):
        x = .45 + k * 3.3
        ax.text(x, H - 1.2, head, fontsize=12, fontweight="bold", color=INK, va="center")
        corner(ax, (x + .55, 2.8), .74, turn=20)
        ax.add_patch(Circle((x + .55, 2.8), .1, facecolor=INK, edgecolor="white", linewidth=1.2, zorder=7))
        top = 2.88 + (len(names) - 1) * .17
        for i, (name, on) in enumerate(zip(names, state)):
            y = top - i * .34
            switch(ax, x + 1.32, y, on)
            ax.text(x + 1.78, y, name, fontsize=8.8, color=INK if on else SOFT, va="center")
        ax.text(x, 1.74, verdict, fontsize=12, fontweight="bold", color=INK, va="center")
        ax.text(x, 1.53, why, fontsize=10, color=INK, va="top", linespacing=1.4)
        if k:
            ax.plot([x - .2, x - .2], [.76, H - 1.06], color=RIM, lw=.6, alpha=.6)
    ax.text(.45, .34, "Calculated, not measured: small nets and three foams. Voxels 1e-31 m apart. A real electron at rest has 8.2e-14 J. Where the switches come from is open.", fontsize=8.4, color=SOFT, va="center")
    fig.savefig(where / "four_switches_are_room_enough.png", facecolor="white")
