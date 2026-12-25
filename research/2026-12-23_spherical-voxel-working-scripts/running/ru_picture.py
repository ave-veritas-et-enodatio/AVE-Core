"""Draws the_electrons_grip_from_a_voxel_out_to_us.png from out/known.json and out/room.json: left, the electron's grip on the coat by level, for the known
forces, the trial and an unknown push; right, what each known force does to it on the way.
Usage: ru_picture.py <out>      (needs matplotlib)"""
import json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ru_known import AT, COAT, START, carry

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, GRAY = "#191919", "#666666", "#e7e7e7", "#f1f1ee", "#257de0", "#f47230", "#9a9a9a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
known = json.load(open(os.path.join(HERE, "out", "known.json")))
room = json.load(open(os.path.join(HERE, "out", "room.json")))["3.5e-29 m"]
way = known["3.5e-29 m"]
voxel, loss = way["level, GeV"], known["asked for, dB"]
dB = 20 / math.log(10)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 5.9), dpi=200, gridspec_kw={"width_ratios": [2.35, 1]})
box = {"facecolor": "white", "edgecolor": "none", "pad": 1.5}

# left: the grip by level
levels = np.geomspace(voxel, START, 200)
back = carry(list(AT.values()) + [2.8e-6], START, voxel, dense_output=True).sol
real = np.array([dB * math.log(back(math.log(e))[6] / 2.8e-6) for e in levels]) - loss
grip = way["full grip at the voxel"]["1.0"]["grip at 173 GeV"]
down = carry(list(AT.values()) + [grip], START, voxel, dense_output=True).sol
full = np.array([dB * math.log(down(math.log(e))[6]) for e in levels])
ax.axvspan(2.6e4, 60, color=FILL, lw=0, zorder=0)
ax.text(1.55e3, -50, "Here such a push\nwould most likely\nhave been seen", color=SOFT, fontsize=8.8, ha="center", va="center", linespacing=1.35)
for end, style in ((2.2e6, "-"), (COAT, (0, (4, 3)))):
    ax.plot([voxel, end], [0, -loss], color=GRAY, lw=1.6, ls=style, zorder=3, solid_capstyle="round")
ax.plot([voxel, room["four-wave contacts"]["both halves"]["binds at, GeV"]], [0, -loss], color=GRAY, lw=1.6, zorder=3, solid_capstyle="round")
ax.plot([voxel, voxel], [0, -loss], color=ORANGE, lw=3.2, zorder=5, solid_capstyle="round")
ax.plot(levels, full, color=BLUE, lw=2.6, zorder=5, solid_capstyle="round")
ax.plot(levels, real, color=INK, lw=2.6, zorder=6, solid_capstyle="round")
ax.text(1.2e8, 5.5, "Known forces, started with a full grip: an electron of %.0f GeV" % way["full grip at the voxel"]["1.0"]["GeV"], color=INK, fontsize=9.6, ha="center", va="center")
ax.text(1.2e8, -loss - 7.5, "The real electron, followed back with the known forces: the same to 3 per cent", color=INK, fontsize=9.6, ha="center", va="center")
ax.text(voxel * 2.2, -50, "The trial:\nsix waves at\nthe voxel take\nit all off\nat once", color=INK, fontsize=9.2, ha="right", va="center", linespacing=1.35, bbox=box, zorder=4)
ax.text(8.5e10, -93, "a contact of\nfour waves:\n80 dB a decade", color=SOFT, fontsize=8.6, ha="center", va="center", linespacing=1.3, bbox=box, zorder=7)
ax.text(4.2e7, -80, "an unknown push,\nto 2,200 TeV:\n%.0f dB a decade" % room["by lower end"]["2.2e+06 GeV"]["dB a decade"], color=SOFT, fontsize=8.6, ha="center", va="center", linespacing=1.3, bbox=box, zorder=7)
ax.text(1.1e7, -30, "the same, all the way:\n%.1f dB a decade" % room["by lower end"]["174.1 GeV"]["dB a decade"], color=SOFT, fontsize=8.6, ha="center", va="center", linespacing=1.3, bbox=box, zorder=7)
ax.set_xscale("log")
ax.set_xlim(6e15, 90)
ax.set_ylim(-126, 13)
ax.set_xticks([voxel, 1e10, 1e7, 1e4], ["a voxel's\n6×10$^{12}$", "10$^{10}$", "10$^{7}$", "10$^{4}$"])
ax.minorticks_off()
ax.set_yticks([0, -20, -40, -60, -80, -100], ["0 dB", "−20", "−40", "−60", "−80", "−100"])
ax.set_xlabel("level in GeV, from a voxel (left) out to longer and longer waves (right)", color=SOFT, fontsize=9)
ax.set_title("The electron's grip on the vacuum's coat, level by level", color=INK, fontsize=10.6, loc="left", pad=8)

# right: what each known force does
rows = [("weak force", -way["made by"]["weak force"]), ("rest of\nthe charge", -way["made by"]["rest of the charge"]), ("top quark\non the coat", -way["made by"]["top quark on the coat"]), ("all together", -way["grip at the voxel over grip at 173 GeV, nepers"])]
for i, (name, x) in enumerate(rows):
    y = len(rows) - 1 - i
    bx.barh(y, 100 * (math.exp(x) - 1), height=.46, color=INK if name == "all together" else BLUE, zorder=3)
    v = 100 * (math.exp(x) - 1)
    bx.text(v + (1 if v > 0 else -1), y, ("+" if v > 0 else "−") + "%.*f %%" % (0 if abs(v) > 2 else 1, abs(v)), color=INK, fontsize=9.6, ha="left" if v > 0 else "right", va="center", zorder=4)
    bx.text(-49, y, name, color=INK, fontsize=9.2, ha="left", va="center", linespacing=1.3)
bx.plot([0, 0], [-.45, 3.75], color="#bdbdbd", lw=1, zorder=2)
bx.set_xlim(-50, 24)
bx.set_ylim(-1.35, 4.1)
bx.set_yticks([])
bx.set_xticks([])
bx.text(-49, -.95, "Asked for: 99.9997 % lighter.", color=INK, fontsize=9.6, fontweight="bold", va="center")
bx.text(-1.5, 3.93, "lighter", color=SOFT, fontsize=8.8, ha="right", va="center")
bx.text(1.5, 3.93, "heavier", color=SOFT, fontsize=8.8, ha="left", va="center")
bx.set_title("What each does on the way out", color=INK, fontsize=10.6, loc="left", pad=8)

ax.grid(axis="y", color=GRID, lw=1, zorder=1)
for a in (ax, bx):
    a.set_axisbelow(True)
    a.tick_params(length=0, colors=SOFT)
    for side in ("top", "right", "left", "bottom"):
        a.spines[side].set_visible(False)
fig.text(.04, .955, "Known renormalization leaves the electron as light as it was at the voxel", color=INK, fontsize=13.4, fontweight="bold", va="center")
fig.text(.04, .912, "Voxels $3.5\\times10^{-29}$ m apart, the most that four ports allow. Grip: the electron's weight over the coat's 174 GeV, 111 dB under full. Gray: what is not known.", color=SOFT, fontsize=9, va="center")
fig.subplots_adjust(left=.06, right=.985, top=.825, bottom=.125, wspace=.05)
fig.savefig(sys.argv[1])
