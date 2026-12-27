"""The two pictures of this step, from the outputs of the other scripts.
view.png     how much polarization a hot patch keeps if a magnet does not slow light, by the angle from which we look
depth.png    how far 1/137 could still be off at the ground of a neutron star
usage: ns_picture.py"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                                # noqa: E402
import numpy as np                                                                                             # noqa: E402

import ns_polar as nl                                                                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
get = lambda name: json.load(open(os.path.join(OUT, name)))
INK, SOFT, GRID, BASE, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0", "#f47230"
WIDTHS = ((3, "#84b9f3", "patch of 3 degrees"), (6, "#338ced", "6 degrees"), (17, "#1b64be", "17 degrees"), (180, "#0e3d7e", "the whole star"))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=7)
    for s in ax.spines.values():
        s.set_visible(False)


def view():
    t = np.concatenate([np.linspace(0.05, 4, 40), np.linspace(4.5, 90, 115)])
    fig, ax = plt.subplots(figsize=(11.6, 6.6), dpi=170)
    fig.subplots_adjust(left=.095, right=.835, top=.835, bottom=.165)
    for y in (0, .2, .4, .6, .8, 1):
        ax.axhline(y, color=BASE if y == 0 else GRID, lw=1.4 if y == 0 else 1, zorder=1)
    for lo, hi, text in ((4.1, 10.9, "where the radio pulses put us"), (51, 90, "where the x-ray pulse puts us")):                    # one turn at the best values, ns_teams.py
        ax.axvspan(lo, hi, color=SOFT, alpha=.13, lw=0, zorder=0)
        ax.text(lo + .7, 1.115, text, color=INK, fontsize=11, ha="left", va="center")
    ax.plot(t, [nl.kept(nl.patch(0, 0, 17, 800), a, 100) for a in t], color=ORANGE, lw=2.4, zorder=4)
    ends = [(1.0, 1.035, "with the slowing")]
    for w, c, text in WIDTHS:
        y = [nl.kept(nl.patch(0, 0, w, 6000 if w > 90 else 1500), a) for a in t]
        ax.plot(t, y, color=c, lw=2.6, zorder=3)
        ends.append((y[-1], {3: .97, 6: .91, 17: .85, 180: y[-1]}[w], text))
    for y, at, text in ends:
        ax.text(91.8, at, text, color=INK, fontsize=11, va="center", clip_on=False)
        ax.plot([90.2, 91.4], [y, at], color=BASE, lw=1, clip_on=False, zorder=2)
    ax.plot([0, 90], [.59, .59], color=INK, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.text(89, .553, "59 per cent measured: at least this much was kept", color=INK, fontsize=10.6, ha="right", va="center")
    ax.set_xlim(0, 90)
    ax.set_ylim(-.02, 1.17)
    ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax.set_xticklabels(["0\u00b0", "15\u00b0", "30\u00b0", "45\u00b0", "60\u00b0", "75\u00b0", "90\u00b0"])
    ax.set_yticks([0, .2, .4, .6, .8, 1])
    ax.set_yticklabels(["0", "20%", "40%", "60%", "80%", "100%"])
    bare(ax)
    ax.set_xlabel("Angle between our line of sight and the magnet's axis", color=SOFT, labelpad=10)
    ax.set_ylabel("Polarization that is kept on the way", color=SOFT, labelpad=8)
    fig.text(.022, .935, "Whether this light needs a magnet that slows it hangs on where we look from", color=INK, fontsize=15.6, fontweight="bold")
    fig.text(.022, .88, "Magnetar 1E 1547.0\u22125408. Blue: x-rays from a hot patch on its pole if the magnet does not slow light. Orange: if it does.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Paper sum: 1.4 Suns, 12 km, light bent, fully polarized at the start. Gray: one turn at the best values. The x-rays themselves suggest a patch of 5 to 6 degrees.",
             color=SOFT, fontsize=9.2)
    plt.savefig(os.path.join(OUT, "view.png"), facecolor="white")
    plt.close()


def depth():
    fall, flash = get("fall.json"), get("flash.json")
    c, s = fall["carried"], fall["star_ground"]
    read = max(map(abs, flash["hydrogen 0.7 (GS 1826-24)"]["limits"]["1.5"]))
    rows = [("Helium flashes on its ground", read, "3 in 100", ORANGE), ("Iron light near black holes, rough", .03, "3 in 100", ORANGE),
            ("... in step with the offset", c["1"]["with_galaxy"], "6 in 10 trillion, by two metals in a satellite", BLUE), ("... as its square", c["2"]["with_galaxy"], "3 in 100 million, by the same", BLUE),
            ("... as its cube", s["3"][1], "1 in 1,000, by a falling neutron star", BLUE), ("... as its fourth power or steeper", s["4"][1], "1 in 1,000, by the same", BLUE)]
    y = [6.4, 5.4, 3.4, 2.4, 1.4, .4]
    fig, ax = plt.subplots(figsize=(11.6, 6.2), dpi=170)
    fig.subplots_adjust(left=.335, right=.97, top=.82, bottom=.165)
    for x in range(-13, 1, 2):
        ax.axvline(10.0 ** x, color=GRID, lw=1, zorder=1)
    for (name, v, text, col), h in zip(rows, y):
        ax.plot([v], [h], "o", ms=12, color=col, mec="white", mew=2, zorder=3)
        left = v > 1e-6
        ax.text(v * (0.35 if left else 2.9), h, text, color=INK, fontsize=11, va="center", ha="right" if left else "left")
    ax.set_xscale("log")
    ax.set_xlim(1e-13, 1.5)
    ax.set_ylim(-.2, 7.5)
    ax.set_xticks([10.0 ** x for x in range(-13, 1, 2)])
    up = str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")
    ax.set_xticklabels(["10" + str(x).translate(up) for x in range(-13, 1, 2)])
    ax.minorticks_off()
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows], color=INK, fontsize=11.3)
    bare(ax)
    for h, text in ((7.15, "Read on the spot"), (4.15, "Carried over from falling things, if it changed ...")):
        ax.text(-.485, h, text, color=SOFT, fontsize=11.3, va="center", ha="left", transform=ax.get_yaxis_transform(), clip_on=False)
    ax.set_xlabel("Largest share by which 1/137 could still be off there", color=SOFT, labelpad=10)
    fig.text(.022, .935, "On a neutron star 1/137 is the same as at home, as far as it can be read", color=INK, fontsize=16, fontweight="bold")
    fig.text(.022, .88, "At its ground everything runs slow by a fifth. Our gravity rule asks for no change at all.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Offset 0.17 (1.4 Suns, 12 km). Falling neutron star: known to a factor of 3, since a neutron's electric share is.", color=SOFT, fontsize=9.4)
    plt.savefig(os.path.join(OUT, "depth.png"), facecolor="white")
    plt.close()


if __name__ == "__main__":
    view()
    depth()
