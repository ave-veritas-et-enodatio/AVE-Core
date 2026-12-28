"""How much room does a voxel's corner need? Four corners side by side (question 157w, put right after its check). Writes four_switches_are_room_enough.png.
The numbers under the corners are written in here; they come from co_seat.py, co_seat_box.py, co_switch.py and co_seat_check.py, in kJ at voxels of 1e-31 m, where one pair is 619 kJ.
Usage: co_seats_picture.py [folder to write to]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

from co_common import HERE
from co_picture import BLUE, INK, RIM, SOFT, corner

PANELS = [("One switch for everybody", [("any line's end", 1)], "No.", "Even at the best price an\nelectron keeps 400 kJ at rest,\nonce there are three kinds."),
          ("One for each kind", [("electron", 1), ("muon", 0), ("tau", 0)], "Not as it stands.", "Two electrons just keep apart,\nbut one alone stays heavy:\n200 to 1,000 kJ."),
          ("Two for each kind", [("electron: up,\nempty or down", -1), ("positron: up,\nempty or down", None)], "Maybe.", "Two electrons keep apart, and\none alone can weigh next to\nnothing. First sums, no proof."),
          ("Four for each kind", [("electron, spin up", 1), ("electron, spin down", 0), ("positron, spin up", 0), ("positron, spin down", 0)], "Yes.",
           "The vacuum settles on the flip\nrule by itself. That is its cheapest\nway, by 30 to 56 kJ a corner.")]


def switch(ax, x, y, on, size=.36):
    """on: 1 or 0 for a switch with two positions; -1 up, None empty, for one with three."""
    h, three = size / 2, on in (-1, None)
    ax.add_patch(FancyBboxPatch((x, y - h / 2), size, h, boxstyle=f"round,pad=0,rounding_size={h / 2}", facecolor=BLUE if on else RIM, edgecolor="none", zorder=5))
    if three:
        for at in (h / 2, size / 2, size - h / 2):
            ax.add_patch(Circle((x + at, y), h * .1, facecolor="white", edgecolor="none", zorder=6))
    ax.add_patch(Circle((x + (size / 2 if on is None else size - h / 2 if on == 1 else h / 2), y), h * .36, facecolor="white", edgecolor="none", zorder=6))


if __name__ == "__main__":
    where = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    W, H = 13.1, 5.2
    fig = plt.figure(figsize=(W, H), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(0, H), ax.set_aspect("equal"), ax.axis("off")
    ax.text(.45, H - .38, "How much room does a voxel's corner need to keep two electrons apart?", fontsize=13, fontweight="bold", color=INK, va="center")
    ax.text(.45, H - .72, "What could sit at a corner of the foam, where four voxels meet. An electron there throws one of the switches, and a switch that is thrown can't take another.", fontsize=9.6, color=SOFT, va="center")
    for k, (head, names, verdict, why) in enumerate(PANELS):
        x, gap = .45 + k * 3.15, .5 if len(names) == 2 else .34
        ax.text(x, H - 1.2, head, fontsize=12, fontweight="bold", color=INK, va="center")
        corner(ax, (x + .55, 2.8), .74, turn=20)
        ax.add_patch(Circle((x + .55, 2.8), .1, facecolor=INK, edgecolor="white", linewidth=1.2, zorder=7))
        for i, (name, on) in enumerate(names):
            y = 2.88 + ((len(names) - 1) / 2 - i) * gap
            switch(ax, x + 1.32, y, on, .36 if on in (0, 1) else .46)
            ax.text(x + (1.78 if on in (0, 1) else 1.88), y, name, fontsize=8.8, color=INK if on else SOFT, va="center", linespacing=1.25)
        ax.text(x, 1.74, verdict, fontsize=12, fontweight="bold", color=INK, va="center")
        ax.text(x, 1.53, why, fontsize=10, color=INK, va="top", linespacing=1.4)
        if k:
            ax.plot([x - .16, x - .16], [.76, H - 1.06], color=RIM, lw=.6, alpha=.6)
    ax.text(.45, .34, "Calculated, not measured: small nets and three foams. Voxels 1e-31 m apart. A real electron at rest has 8.2e-14 J. Where the switches come from is open. Put right on 28 December after a check by another Claude.", fontsize=8.4, color=SOFT, va="center")
    fig.savefig(where / "four_switches_are_room_enough.png", facecolor="white")
