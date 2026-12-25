"""Draws light_needs_the_minus.png: what half a turn of phase round a ring costs with and without the minus, what plain ends do as an end gets cheaper, and how
strong a force would have to be to turn either result round. All from the saved outputs. Usage: mi_picture.py <folder>"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

INK, SOFT, FACE, BACK, RIM, BLUE, ORANGE = "#191919", "#666666", "#EEF1F6", "#D5DBE4", "#A9B3C1", "#257DE0", "#F47230"
folder = sys.argv[1]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
SIDES = ("cheap side", "dear side")


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    ax.minorticks_off()
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def ring(ax):
    """The cost of half a turn of phase against the length of the ring, for one grain of its cross-section."""
    r = read("ring_short_96_24")
    long = (6, 12, 18, 24)
    for side, style in zip(SIDES, ("-", (0, (4, 2)))):
        plain = [r[side][str(l)]["with the plain rule, mean field with the ends as at rest"] for l in long]
        minus = [abs(r[side][str(l)]["half a turn costs, with the minus"]) for l in long]
        ax.plot(long, plain, color=ORANGE, lw=2.2, ls=style, marker="o", ms=6, zorder=4)
        ax.plot(long, minus, color=BLUE, lw=2.2, ls=style, marker="o", ms=6, zorder=4)
        ax.text(24.7, minus[-1], side, color=INK, fontsize=9.5, va="center")
    ax.text(15, 1.1, "without the minus", color=INK, fontsize=10, va="bottom", ha="center")
    ax.text(12.6, 2e-6, "with the\nminus", color=INK, fontsize=10, va="top", ha="right", linespacing=1.25)
    ax.set_yscale("log")
    axes(ax, (4.6, 24.8), (1e-10, 12))
    ax.set_xticks(long)
    ax.set_yticks([10.0 ** -n for n in (0, 3, 6, 9)])
    ax.set_yticklabels(["1", "0.001", "1 millionth", "1 billionth"])
    ax.set_xlabel("length of the ring, in grains", color=SOFT, fontsize=9)


def filling(ax):
    """Ends to a grain in the plain medium's state of least energy, against what a plain end costs."""
    d = {k: v for k, v in read("instep").items() if isinstance(v, dict)}
    rows = sorted((v["cost"], v["ends to a grain"][0], v["kind"], k) for k, v in d.items())
    lo, hi = -15, 3
    assert all((k == "in step") == (lo < c < hi) for c, n, k, _ in rows)
    ax.add_patch(Rectangle((lo, 0), hi - lo, 1.32, facecolor=ORANGE, alpha=.16, edgecolor="none", zorder=0))
    ax.plot((-18, lo, hi, 6), (1, 1, 0, 0), color=RIM, lw=2, zorder=2)
    for c, n, k, name in rows:
        ax.plot(c, n, "o", ms=9 if name in SIDES else 4.5, color=ORANGE if name in SIDES else SOFT, mec="white", mew=1 if name in SIDES else 0, zorder=5 if name in SIDES else 3)
    ax.annotate("our two sides", (-4.0, .40), (-1.6, .66), color=INK, fontsize=10, ha="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    ax.text((lo + hi) / 2, 1.27, "in step: light stops", color=INK, fontsize=10, ha="center", va="top", fontweight="bold")
    ax.text(-16.6, 1.27, "full", color=SOFT, fontsize=10, ha="center", va="top")
    ax.text(4.6, 1.27, "empty", color=SOFT, fontsize=10, ha="center", va="top")
    axes(ax, (-18, 6), (0, 1.32))
    ax.set_xticks((-15, -10, -5, 0, 3))
    ax.set_xticklabels(("−15", "−10", "−5", "0", "3"))
    ax.set_yticks((0, .5, 1))
    ax.set_yticklabels(("0", "½", "1"))
    ax.set_ylabel("ends to a grain", color=SOFT, fontsize=9, labelpad=2)
    ax.set_xlabel("what one end costs, without the minus", color=SOFT, fontsize=9)


def forces(ax):
    """The strength at one step that would turn each result round, against light's own."""
    push, pull = read("push"), read("pull_24")
    own = push[SIDES[0]]["light's own push at one step"]
    rows = [("light's own force at one step", [own], INK), ("push that frees light without the minus,\nneighbors only", [list(push[s]["gives way at"].values())[0] for s in SIDES], ORANGE),
            ("the same, if it falls as\none over distance", [push[s]["by hand, if the push falls as one over distance"] for s in SIDES], ORANGE),
            ("pull on one grain that stops light\nwith the minus", [pull[s]["pairs at rest"]["least pull between like ends of opposite spin"] for s in SIDES], BLUE)]
    for i, (words, at, color) in enumerate(rows):
        y = -i
        ax.plot((.0035, 30), (y, y), color=FACE, lw=1.2, zorder=1)
        ax.plot(at, [y] * len(at), "o", ms=9, color=color, mec="white", mew=1, zorder=4)
        text = "1/137" if i == 0 else " and ".join("%.1f" % v for v in at)
        if i:
            ax.text(min(at) / 1.45, y, text, color=INK, fontsize=10, va="center", ha="right", fontweight="bold")
        else:
            ax.text(at[0] * 1.5, y, text, color=INK, fontsize=10, va="center", ha="left", fontweight="bold")
        ax.text(.0037, y + .2, words.replace("\n", " "), color=SOFT, fontsize=9.2, va="bottom", ha="left")
    ax.set_xscale("log")
    axes(ax, (.0035, 30), (-3.5, .62))
    ax.spines["left"].set_visible(False)
    ax.set_yticks(())
    ax.set_xticks((.01, .1, 1, 10))
    ax.set_xticklabels(("0.01", "0.1", "1", "10"))
    ax.set_xlabel("strength, in ħ × top speed / grain", color=SOFT, fontsize=9)


shows = [(ring, "Without the minus the medium holds on\nto its phase, as a superconductor does", "Cost of half a turn of phase round a ring, for one grain of\nits cross-section. Light is free only where this dies off."),
         (filling, "Without it, ends that come up by\nthemselves run in step", "At most one end to a grain. Outside the shaded range light is\nfree, but no end comes up (right) or none can move (left)."),
         (forces, "Light's own force is far too weak\nto turn either result round", "Two dots in a row are the two sides of the surface.\nThrough light, ends of one kind push each other.")]
fig = plt.figure(figsize=(12.9, 5.0), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .338 * n
    room = (left + (.062 if n == 0 else .035 if n == 1 else .012), .245, (.205 if n == 0 else .262 if n == 1 else .292), .555)
    draw(fig.add_axes(room))
    fig.text(left, .975, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .095, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(folder, "light_needs_the_minus.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
