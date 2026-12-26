"""Two electrons that trade places by way of an empty corner, and how far a corner has to click for it to count a minus. Writes
two_electrons_trade_places_and_never_meet.png from the stored runs of co_loose.py (questions 157g and 157h)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from co_common import HERE, OUT, load
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT

ENDS = {1: np.array([-.87, -.5]), 2: np.array([.87, -.5]), 3: np.array([0., 1.])}
PASSES = [("A", 1, 3, {"B": 2}, "1   A steps past\nto the free seam", "half a turn"),
          ("B", 2, 1, {"A": 3}, "2   B goes to\nwhere A was", "another half,\nabout another axis"),
          ("A", 3, 2, {"B": 1}, "3   A goes to\nwhere B was", "and a third half:\none full turn in all")]
HUE = {"A": BLUE, "B": ORANGE}


def step(ax, k):
    who, start, end, rest, words, turn = PASSES[k]
    for v in ENDS.values():
        ax.plot([0, v[0]], [0, v[1]], color=RIM, lw=5, solid_capstyle="round", zorder=1)
    ax.plot([0, -.12], [0, -.62], color=PALE, lw=5, solid_capstyle="round", zorder=0)
    a, b = ENDS[start], ENDS[end]
    side = np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a)
    if side @ (a + b) < 0:
        side = -side
    p = [a * .72 + side * .13, side * .3, b * .72 + side * .13]
    ax.add_patch(FancyArrowPatch(path=matplotlib.path.Path(p, [1, 3, 3]), arrowstyle="-|>", mutation_scale=16, color=HUE[who], lw=2.2, zorder=5))
    for name, c in {who: start, **rest}.items():
        ax.add_patch(Circle(ENDS[c], .19, color=HUE[name], zorder=6)), ax.text(*ENDS[c], name, color="white", ha="center", va="center", fontweight="bold", zorder=7)
    ax.add_patch(Circle(ENDS[end], .19, fill=False, ec=HUE[who], lw=1.6, ls=(0, (3, 2)), zorder=6))
    ax.add_patch(Circle((0, 0), .12, fc="white", ec=INK, lw=1.8, zorder=8))
    ax.text(0, 0, "½", ha="center", va="center", fontsize=10, zorder=9)
    ax.set_xlim(-1.25, 1.25), ax.set_ylim(-.95, 1.3), ax.set_aspect("equal"), ax.axis("off")
    ax.set_title(words, fontsize=11.5, color=INK, pad=2)
    ax.text(0, -1.0, turn, ha="center", va="top", fontsize=11, color=SOFT)


def rows():
    """Both whole foams, all runs with two electrons more: angle -> all walls, ways round and runs."""
    out = {}
    for f in sorted([*OUT.glob("loose_kept_whole_2_*.json"), *OUT.glob("loose_kept_prism_2_*.json")]):
        for r in load(f.name)["rows"]:
            out.setdefault(r["angle"], []).extend(t[4] for t in r["trades"])
    return out


def main():
    plt.rcParams.update({"font.size": 11.5, "text.color": INK, "axes.labelcolor": INK})
    fig = plt.figure(figsize=(8, 9.4), dpi=200)
    fig.text(.5, .972, "Two electrons can trade places and never meet", ha="center", va="center", fontsize=17, fontweight="bold")
    for k in range(3):
        step(fig.add_axes([.02 + .325 * k, .655, .31, .235]), k)
    fig.text(.5, .555, "½ is half a unit of turning that sits at the corner. Each pass turns it.\nHalf a unit is home only after two full turns, so the trade leaves a minus.", ha="center", va="center", fontsize=12)

    ax = fig.add_axes([.12, .075, .84, .4])
    x = np.linspace(0, 180, 361)
    g = (1 + 2 * np.cos(np.radians(x))) / 3
    ax.axvspan(90, 150, color=PALE, lw=0, zorder=0)
    ax.axhline(0, color=RIM, lw=1.2, zorder=1)
    ax.plot(x, 1 - 2 * (1 - g) ** 2 * (1 + 2 * g), color=INK, lw=2, zorder=3)
    for a, v in rows().items():
        ax.plot([a, a], [min(v), max(v)], color=BLUE, lw=2, zorder=4, solid_capstyle="round"), ax.plot(a, np.mean(v), "o", color=BLUE, ms=8, mec="white", mew=1.4, zorder=5)
    ax.text(33, .72, "one corner,\nby hand", ha="right", va="top")
    ax.plot([13, 13], [-.42, -.62], color=BLUE, lw=2, solid_capstyle="round"), ax.plot(13, -.52, "o", color=BLUE, ms=8, mec="white", mew=1.4)
    ax.text(18, -.52, "two small foams, by numbers:\nmean and range of all walls", ha="left", va="center")
    ax.text(120, .93, "90 to 150 degrees:\nevery wall counts a minus", ha="center", va="top")
    ax.text(120, -1.045, "a third of a turn: exact", ha="center", va="top", color=SOFT, fontsize=10.5)
    ax.set_xlim(0, 180), ax.set_ylim(-1.18, 1.08)
    ax.set_xticks(range(0, 181, 30)), ax.set_yticks([-1, 0, 1], ["keep apart  -1", "0", "share  1"], rotation=90, va="center")
    ax.set_xlabel("how far each seam that is crossed turns the corner, degrees")
    ax.set_title("How exact does the click have to be? Thirty degrees off will do", fontsize=13.5, fontweight="bold", loc="center", pad=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.tick_params(colors=SOFT)
    fig.savefig(HERE / "two_electrons_trade_places_and_never_meet.png", facecolor="white")


if __name__ == "__main__":
    main()
