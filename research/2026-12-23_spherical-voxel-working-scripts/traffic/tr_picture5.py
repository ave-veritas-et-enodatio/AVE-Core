"""Draws loop_of_loads.png: how few waves can hold light's line up and stay light on it, and the count that 1/137 asks for.
Usage: tr_picture5.py <out>      (needs matplotlib)

Left: the main case, from out/loop_table_ports_1.json and out/loop_edge_ports_1.json by the loop of tr_loop.py, with a noise that stands still.
Right: out/loop_least.json, even rows with their steps through the ports. The green band is the window of 15 per cent that the test note fixed."""
import json, os, sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                              # noqa: E402
import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_loop as T                                          # noqa: E402

INK, SOFT, GRID = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE, GREEN, PALE = "#257de0", "#f47230", "#3b7d3b", "#dcebdc"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
label = dict(color=INK, fontsize=9.6, linespacing=1.3)
thin = dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=3)
least = json.load(open(os.path.join(HERE, "out", "loop_least.json")))
QUIET, STILL, MOVING = "1/137 asks for, quiet waves", "closed, still", "closed, moving"


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=6)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, lw=1)


fig = plt.figure(figsize=(12.6, 6.3), dpi=170)
a, b = fig.add_axes([.055, .115, .445, .665]), fig.add_axes([.585, .115, .395, .665])

# the main case
main, loop = least["ports_1"], T.Between("ports", 1.)
need, asked, away = main[STILL]["all"], main[QUIET], main[STILL]["runs away below"]
N = np.concatenate([np.linspace(away + .002, away + .3, 40), np.linspace(away + .32, 17, 120)])
felt = [T.settle(n, loop) for n in N]
a.axvspan(.85 * asked, 1.15 * asked, color=PALE, lw=0, zorder=0)
a.axvline(asked, color=GREEN, lw=1.6, zorder=1)
a.axvspan(7.6, away, color="#f0f0ee", lw=0, zorder=0)
a.plot(N, [r[0]["Q"] for r in felt], color=BLUE, lw=2, zorder=4, solid_capstyle="round")
wide = np.linspace(7.6, 17, 60)
a.plot(wide, np.polyval(loop.bears, 1 / wide), color=ORANGE, lw=2, zorder=3)
at = float(np.polyval(loop.bears, 1 / need))
a.plot(need, at, "o", ms=9, color=INK, mec="white", mew=1.4, zorder=6)
a.set_xlim(7.6, 17)
a.set_ylim(0, 3.6)
a.set_xticks([8, 10, 12, 14, 16])
bare(a)
a.annotate("least count: %.1f" % need, (need, at), (11.0, 3.2), ha="left", va="center", arrowprops=thin, **label)
a.text(16.9, np.polyval(loop.bears, 1 / 16.) + .09, "its light half bears", ha="right", va="bottom", **label)
i = int(np.argmin(abs(N - 15.2)))
a.text(16.9, felt[i][0]["Q"] - .17, "a left quark feels", ha="right", va="top", **label)
a.text((7.6 + away) / 2, .35, "the line\nruns away", ha="center", va="center", **label)
a.text(asked + .12, .12, "1/137 asks\nfor %.1f" % asked, ha="left", va="bottom", color=GREEN, fontsize=9.6, linespacing=1.3)
a.set_xlabel("waves of each kind on each side of a port", color=SOFT, fontsize=9.4)

# other strengths of a step
S, ticks = (.5, .7, .75, 1., 1.5, 2.), (.5, .75, 1., 1.5, 2.)
ask, few = np.array([least["ports_%g" % s][QUIET] for s in S]), np.array([least["ports_%g" % s][STILL]["all"] for s in S])
fast = np.array([least["ports_%g" % s][MOVING]["all"] for s in S])
most = np.array([max(least["ports_%g" % s][STILL]["all, with color's noise larger by"].values()) for s in S])
b.fill_between(S, .85 * ask, 1.15 * ask, color=PALE, lw=0, zorder=0)
b.plot(S, ask, color=GREEN, lw=2, zorder=3, marker="o", ms=6, mec="white", mew=1.2, markevery=[0, 2, 3, 4, 5])
b.fill_between(S, few, most, color=BLUE, alpha=.1, lw=0, zorder=2)
b.plot(S, most, color=BLUE, lw=1.4, ls=(0, (4, 3)), zorder=3)
b.fill_between(S, np.minimum(few, fast), few, color=BLUE, alpha=.22, lw=0, zorder=2)
b.plot(S, few, color=BLUE, lw=2, zorder=4, marker="o", ms=8, mec="white", mew=1.2, markevery=[0, 2, 3, 4, 5])
b.plot(1, need, "o", ms=9, color=INK, mec="white", mew=1.4, zorder=6)
b.set_xlim(.42, 2.08)
b.set_ylim(6, 20)
b.set_xticks(ticks, ["0.5", "0.75", "1", "1.5", "2"])
b.set_yticks([6, 8, 10, 12, 14, 16, 18, 20])
bare(b)
b.text(2.0, ask[-1] + .35, "1/137 asks for, within 15 per cent", ha="right", va="bottom", color=GREEN, fontsize=9.6)
b.text(2.0, fast[-1] - .25, "the loop needs at least", ha="right", va="top", **label)
b.annotate("the same with color's own pull\nin full, put in by hand", (.62, np.interp(.62, S, most)), (.72, 18.9), ha="left", va="center", arrowprops=thin, **label)
b.annotate("main case", (1, need), (.93, 8.9), ha="right", va="center", arrowprops=thin, **label)
b.set_xlabel("strength of a step along the row of waves, in hops", color=SOFT, fontsize=9.4)

fig.text(.02, .95, "Light's loads can hold its line up by themselves with %.0f or %.0f waves at a port. 1/137 asks for %.1f" % (np.floor(min(need, main[MOVING]["all"])), np.ceil(need), asked), color=INK, fontsize=14, fontweight="bold", va="center")
fig.text(.02, .865, "The main case: jitter of the flux through a ring, in square radians, once the loop\nhas settled. No measured strength goes in. A least count in the green was to be a hit.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.55, .865, "Other strengths of a step, waves on each side of a port. The two counts always\nmeet somewhere, and then at one strength only. So a match picks nothing.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.savefig(sys.argv[1])
