"""Draws the three pictures of the step on making a pair: the four stages, the map of which two photons do it, and the line that moves under strong light.
Usage: pr_map.py <folder with line_held.json> <folder for the pictures>"""
import sys, os, json, math, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pr_numbers import chance, MC2
INK, SOFT, GRID, BLUE, PALE = "#191919", "#666666", "#e4e4e4", "#257de0", "#cce3fd"
RAMP = LinearSegmentedColormap.from_list("blue", ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced", "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})
def bare(ax):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
def heads(f, a, b, x=.1, y=.93, z=.88): f.text(x, y, a, fontsize=15, weight="bold"); f.text(x, z, b, fontsize=11, color=SOFT)
def dot(ax, x, y, c=INK, **k): ax.plot([x], [y], "o", ms=k.pop("ms", 9), color=c, mec=k.pop("mec", "white"), mew=2, clip_on=False, zorder=6, **k)
def wavy(ax, x0, y0, x1, y1, n=5, w=.10):
    """A photon: a wavy line with a head."""
    t = np.linspace(0, .86, 300); d = np.array([x1 - x0, y1 - y0], float); L = math.hypot(*d); u = d / L; s = np.array([-u[1], u[0]]); y = w * np.sin(2 * math.pi * n * t / .86); ax.plot(x0 + d[0] * t + s[0] * y, y0 + d[1] * t + s[1] * y, color=INK, lw=1.6, zorder=5); ax.annotate("", (x1, y1), (x0 + .84 * d[0], y0 + .84 * d[1]), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6, shrinkA=0, shrinkB=0, mutation_scale=14), zorder=5)
def stages(path):
    f, axs = plt.subplots(1, 4, figsize=(11, 6.3), dpi=150, sharey=True); f.subplots_adjust(left=.135, right=.985, top=.76, bottom=.255, wspace=.09)
    T = ("1  Before", "2  First photon", "3  Second photon", "4  After"); S = ("The sea is full: one wave\nin every out-of-step place.\nThe mismatch is already\nthere. It is the bend of\nthe surface.", "It lifts one wave to the\nmiddle. Nothing can run\nthere, so the wave sloshes\nin place: 4 × 10⁻¹³ m wide,\nfor about 10⁻²¹ s.", "It has to come in that time,\nmeeting the first and best\nhead on. It lifts the wave\nthe rest of the way.", "The wave in step is the\nelectron. The empty place\nis the positron. Energy left\nover drives them apart.")
    for i, ax in enumerate(axs):
        ax.set_xlim(0, 4); ax.set_ylim(-1.62, 1.62); ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]; ax.axhspan(-1, 1, color="#f4f4f4", zorder=0); ax.axhspan(-1.62, -1, color=PALE, zorder=0); ax.plot([0, 4], [1, 1], color=SOFT, lw=1.5, zorder=1); ax.plot([0, 4], [-1, -1], color=SOFT, lw=1.5, zorder=1)
        for x in (.6, 1.3, 2., 2.7, 3.4):
            for y in (-1.17, -1.42):
                if x == 2. and y == -1.17 and i > 0: ax.plot([x], [y], "o", ms=10, mfc="white", mec=BLUE, mew=1.6, zorder=6)
                else: ax.plot([x], [y], "o", ms=10, color=BLUE, mec="white", mew=1, zorder=5)
        if i == 1: ax.annotate("", (2, -.14), (2, -1.03), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2, shrinkA=2, shrinkB=0, mutation_scale=14)); ax.plot([2], [0], "o", ms=11, color=BLUE, mec="white", mew=1, zorder=6); ax.plot([1.35, 2.65], [0, 0], color=BLUE, lw=1.4, dashes=(2, 2), zorder=4); wavy(ax, .1, -.62, 1.75, -.55)
        if i == 2: ax.annotate("", (2, 1.0), (2, .1), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2, shrinkA=2, shrinkB=0, mutation_scale=14)); ax.plot([2], [1.17], "o", ms=11, color=BLUE, mec="white", mew=1, zorder=6); ax.plot([2], [0], "o", ms=11, mfc="white", mec=BLUE, mew=1.2, ls="none", zorder=6); wavy(ax, 3.9, .5, 2.25, .55)
        if i == 3: ax.plot([2.55], [1.17], "o", ms=11, color=BLUE, mec="white", mew=1, zorder=6); ax.annotate("", (3.5, 1.17), (2.72, 1.17), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, mutation_scale=12)); ax.text(2.42, 1.17, "electron", ha="right", va="center", fontsize=10); ax.annotate("", (.95, -.80), (1.85, -.80), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, mutation_scale=12)); ax.text(1.98, -.80, "positron", ha="left", va="center", fontsize=10); ax.plot([2, 2], [-.92, -1.06], color=SOFT, lw=1)
        ax.set_title(T[i], fontsize=12, weight="bold", loc="left", pad=8); ax.text(0, -1.74, S[i], ha="left", va="top", fontsize=10, color=INK, linespacing=1.35)
    a = axs[0]
    for y, s in ((1, "In step\n+511 keV\nshunt tank\nrings"), (0, "Nothing\nruns here"), (-1, "Out of step\n−511 keV\nseries tank\nrings")): a.text(-.18, y, s, ha="right", va="center", fontsize=9.5, color=SOFT, linespacing=1.3, clip_on=False)
    heads(f, "How an electron and a positron are made, step by step", "The electron's wave at one place on the surface. Up is more energy. Photons are the wavy arrows, 511 keV each.", .02, .935, .885); f.savefig(path); plt.close(f)
def pairs(path):
    f, ax = plt.subplots(figsize=(9, 6.6), dpi=160); f.subplots_adjust(left=.105, right=.9, top=.83, bottom=.125); th = np.linspace(4, 180, 353); E = np.geomspace(.2, 10, 520); Z = np.array([[chance(e * 1e6 / MC2 * math.sin(math.radians(t) / 2)) for t in th] for e in E]) * 1e30; Z = np.ma.masked_less_equal(Z, 0)
    im = ax.pcolormesh(th, E, Z, cmap=RAMP, vmin=0, vmax=17.2, shading="gouraud", rasterized=True); ax.set_yscale("log"); ax.set_xlim(0, 180); ax.set_ylim(.2, 10); edge = MC2 / 1e6 / np.sin(np.radians(th) / 2); ax.plot(th, edge, color=SOFT, lw=1.5, dashes=(4, 2.7)); bare(ax)
    ax.set_xticks([0, 45, 90, 135, 180], ["0°\nsame way", "45°", "90°\ncrossing", "135°", "180°\nhead on"]); ax.set_yticks([.2, .5, 1, 2, 5, 10], ["0.2", "0.5", "1", "2", "5", "10"]); ax.minorticks_off(); ax.set_ylabel("Energy of each photon, MeV\n(if they differ: square root of one times the other)"); ax.set_xlabel("Angle between the two photons' directions")
    ax.text(8, .31, "Too little energy\nfor a pair", fontsize=12, va="center", linespacing=1.4); ax.text(76, .565, "Dashed: the least that works,\n0.511 MeV each head on", color=SOFT, fontsize=10, ha="right", va="center", linespacing=1.35)
    say = lambda s, p, q, c="white", ha="right", va="center": ax.annotate(s, p, q, color=c, fontsize=10, ha=ha, va=va, linespacing=1.35, arrowprops=dict(arrowstyle="-", color=c if c == "white" else SOFT, lw=1, shrinkB=6, shrinkA=2), zorder=7)
    say("Best: 0.72 MeV each", (180, .717), (146, .79)); dot(ax, 180, .717, "white", mec=BLUE, ms=8)
    say("Gamma rays of far galaxies (1 TeV)\non starlight (1 eV): measured", (180, 1.), (168, 1.36)); dot(ax, 180, 1.)
    g = 29.2e9; one, five = (math.sqrt(g * 2.353 * n) / 1e6 for n in (1, 5)); say("Gamma ray (29 GeV) and one\ngreen laser photon: too little", (163, one), (140, one * 1.02), INK); dot(ax, 163, one); say("The same with five at once:\npairs measured", (163, five), (140, .395), INK); dot(ax, 163, five)
    c = f.colorbar(im, ax=ax, pad=.035, fraction=.035); c.outline.set_visible(False); c.ax.tick_params(length=0); c.set_ticks([0, 5, 10, 15]); c.ax.set_title("Chance\n10⁻³⁰ m²", fontsize=9, color=SOFT, loc="left", pad=8)
    heads(f, "Which two photons make an electron and a positron", "The chance when they meet, by their energies and the angle between them", .105, .94, .892); f.savefig(path); plt.close(f)
def held(d, path):
    f, ax = plt.subplots(figsize=(9, 5), dpi=160); f.subplots_adjust(left=.1, right=.95, top=.8, bottom=.15); x, y = np.array(d["lights at"]), 100 * np.array(d["most turned over"]); ax.plot(x, y, color=BLUE, lw=2, solid_capstyle="round"); bare(ax); ax.set_ylim(0, 108); ax.set_xlim(x[0], x[-1]); ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True)
    ax.set_yticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"]); ax.set_xlabel("Frequency of each light, over the electron's rest frequency"); ax.set_xticks([.99, .995, 1, 1.005, 1.01, 1.015, 1.02]); ax.axvline(1, color=SOFT, lw=1.5, dashes=(4, 2.7)); h = 100 * d["held at the rest rate"]; t = 100 * d["there"]
    for a, b, s, xy, ha in ((1, h, "Light held at the faint-light\nfrequency: %.0f%% at most" % h, (.9985, 40), "right"), (d["best rate"], t, "Light moved up with\nthe line: %.0f%%" % t, (1.0085, 88), "left")): ax.annotate(s, (a, b), xy, ha=ha, va="center", fontsize=11, linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=6)); dot(ax, a, b, BLUE)
    heads(f, "Strong light moves the line that makes a pair", "Most of a filled wave ever turned into an electron, for two lights head on of strength 0.1", .1, .93, .875); f.savefig(path); plt.close(f)
if __name__ == "__main__": F, O = sys.argv[1:3]; stages(os.path.join(O, "how_a_pair_is_made.png")); pairs(os.path.join(O, "map_which_photons_make_a_pair.png")); held(json.load(open(os.path.join(F, "line_held.json"))), os.path.join(O, "line_moves_under_strong_light.png"))
