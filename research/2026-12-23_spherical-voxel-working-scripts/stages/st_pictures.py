"""Three pictures for the result note.

the_row_keeps_isolating_on_voxels_as_they_fell.png    isolation, still and with noise, on bubbles and on four ports, 14 and 28 places
front_to_back_with_and_without_the_row.png            the motor view: forward over backward part of an electron, by its energy
what_the_rows_filled_levels_do_to_a_voxel.png         push of the filled levels against the hold of light's noise, by the number of places"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
INK, SOFT, GRID, BACK = "#191919", "#666666", "#e4e4e4", "#ffffff"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#b9b9b9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "figure.facecolor": BACK, "axes.facecolor": BACK})
D = lambda name: json.load(open(os.path.join(OUT, name + ".json")))


def bare_axes(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)


def keeps():
    d = D("noise")
    sets = {(s["kind"], s["n"]): s for s in d["sets"] if s["how"] == "area"}
    rows = [("Bubbles", ("foam", 125)), ("Four ports", ("ports", 27))]
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 6.4), dpi=150, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.975, top=0.74, bottom=0.13, wspace=0.08)
    for ax, (name, key) in zip(axes, rows):
        s = sets[key]
        for i, N in enumerate((14, 28)):
            still = d["still"][f"even {N}"]
            for j, (what, col) in enumerate((("light", BLUE), ("left half", ORANGE))):
                y = np.array(s[what][f"even {N}"]["all"])
                x = i * 3 + 1 + j * 0.8
                ax.plot(x + np.linspace(-0.22, 0.22, len(y)), np.sort(y), "o", ms=5, color=col, mec=BACK, mew=0.8, zorder=3)
            ax.plot([i * 3 + 0.55, i * 3 + 2.25], [still, still], color=INK, lw=1.6, zorder=2)
            ax.text(i * 3 + 0.45, still, "still", ha="right", va="center", color=SOFT)
        ax.axhline(110.6, color=GRAY, lw=1.4, ls=(0, (4, 3)), zorder=1)
        ax.set_xticks([1.4, 4.4], ["14 places,\none side of a port", "28 places,\nboth sides"])
        ax.set_xlim(-0.3, 5.6)
        ax.set_ylim(0, 170)
        ax.tick_params(axis="x", pad=8)
        ax.set_title(name, loc="left", fontsize=14, color=INK, pad=10)
        bare_axes(ax)
    axes[0].text(-0.2, 113, "110.6 dB, the electron's own", color=SOFT, fontsize=12)
    axes[0].set_ylabel("isolation of the two halves, dB")
    fig.text(0.07, 0.94, "The row keeps the electron's halves apart on voxels without a pattern", fontsize=18, weight="bold")
    fig.text(0.07, 0.885, "Each dot is one draw of the vacuum's noise on one net as it fell. The black line is the row without noise.", fontsize=13, color=SOFT)
    for x, col, t in ((0.07, BLUE, "light's noise, 1/137"), (0.30, ORANGE, "all known forces on the left half, 0.0213")):
        fig.text(x, 0.832, "●", color=col, fontsize=13)
        fig.text(x + 0.018, 0.832, t, fontsize=13, color=INK)
    fig.savefig(os.path.join(HERE, "the_row_keeps_isolating_on_voxels_as_they_fell.png"))


def motor():
    d = D("flight")["motor"]
    k = np.array(d["k"])
    fig, ax = plt.subplots(figsize=(11.5, 6.4), dpi=150)
    fig.subplots_adjust(left=0.08, right=0.8, top=0.8, bottom=0.13)
    use = k <= 1e16
    ax.plot(k[use], np.array(d["row"])[use], color=BLUE, lw=2.2)
    ax.plot(k[use], np.array(d["direct"])[use], color=ORANGE, lw=2.2)
    ax.set_xscale("log")
    ax.set_ylim(0, 230)
    ax.set_xlim(1e6, 1e16)
    ax.set_xticks([1e6, 1e9, 1e12, 1e15], ["1 MeV", "1 GeV", "1 TeV", "1 PeV"])
    ax.tick_params(axis="x", pad=10)
    ax.text(3e9, 62, "the same for both,\n6 dB for each doubling", color=SOFT, fontsize=12)
    bare_axes(ax)
    ax.axvline(2.3e15, color=GRAY, lw=1.4, ls=(0, (4, 3)), zorder=1)
    ax.text(2.0e15, 8, "2.3 PeV, the fastest\nelectrons seen", ha="right", color=SOFT, fontsize=12)
    for y, col in ((d["at_2300TeV"][1], BLUE), (d["at_2300TeV"][0], ORANGE)):
        ax.plot([2.3e15], [y], "o", ms=9, color=col, mec=BACK, mew=2, zorder=4)
    ax.text(1.3e16, float(np.interp(1e16, k, d["row"])), "with the row:\n199 dB at 2.3 PeV", color=INK, va="center")
    ax.text(1.3e16, float(np.interp(1e16, k, d["direct"])), "tied directly:\n163 dB at its best,\n139 dB at 2.3 PeV", color=INK, va="center")
    ax.set_xlabel("the electron's energy")
    ax.set_ylabel("forward over backward part, dB")
    fig.text(0.08, 0.94, "In flight a direct tie spoils the electron's one-way run. The row does not", fontsize=17, weight="bold")
    fig.text(0.08, 0.885, "Voxels at the four-port ceiling, 3.5e-29 m apart. The forward field is one half of the electron, the backward field the other.", fontsize=11.8, color=SOFT)
    fig.savefig(os.path.join(HERE, "front_to_back_with_and_without_the_row.png"))


def push():
    d = D("sea_spring")
    n = np.arange(0, 29)
    fig, ax = plt.subplots(figsize=(11.5, 6.4), dpi=150)
    fig.subplots_adjust(left=0.09, right=0.74, top=0.8, bottom=0.13)
    for key, col, name in (("gap", ORANGE, "tie by area over gap"), ("area", BLUE, "tie by area alone")):
        r = [q for q in d if q.startswith("54 bubbles, " + key) and abs(float(q.split()[-1]) - (0.703 if key == "gap" else 0.812)) < 0.002][0]
        one = -np.mean(d[r]["place"])
        ax.plot(n, 24 * one * n, color=col, lw=2.2)
        ax.text(28.6, 24 * one * 28, f"{name}:\n{one:.1f} a place", va="center", color=INK)
    ax.axhline(508, color=INK, lw=1.8)
    ax.text(28.6, 508, "hold by light and\nall waves like it: 508", va="center", color=INK)
    ax.axvline(28, color=GRAY, lw=1.4, ls=(0, (4, 3)), zorder=1)
    ax.set_xlim(0, 28.2)
    ax.set_xticks([0, 7, 14, 21, 28])
    ax.set_ylim(0, None)
    bare_axes(ax)
    ax.set_xlabel("places in each row (the trial has 28, both sides of a port together)")
    ax.set_ylabel("spring on one bubble, beats over s squared")
    fig.text(0.09, 0.94, "The row's filled levels push voxels out of place far harder than light holds them", fontsize=15.5, weight="bold")
    fig.text(0.09, 0.885, "24 kinds of particle, a row each, on a foam in good order. Colored: push outward. Black: hold.", fontsize=12.5, color=SOFT)
    fig.savefig(os.path.join(HERE, "what_the_rows_filled_levels_do_to_a_voxel.png"))


if __name__ == "__main__":
    import sys
    for name in sys.argv[1:] or ("keeps", "motor", "push"):
        dict(keeps=keeps, motor=motor, push=push)[name]()
