"""Two pictures from out/*.json.
what_comes_back.png            what each kind of edge sends back; the same against the drift; light and a sideways shake under swaps
three_ways_a_line_can_end.png  open, short, matched, and what in the walk leads to which (drawn, not worked)
Usage: python eg_figures.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                        # noqa: E402
import numpy as np                                                     # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle              # noqa: E402

from eg_common import HERE, LIMIT, load, math                          # noqa: E402

INK, SOFT, GRID, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.edgecolor": GRID, "axes.linewidth": 1})


def bare(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.minorticks_off()


def head(ax, title, sub, x=0.0, y=1.16):
    ax.text(x, y, title, transform=ax.transAxes, fontsize=11.3, fontweight="bold")
    ax.text(x, y - 0.115, sub, transform=ax.transAxes, color=SOFT, fontsize=9, linespacing=1.35)


def pct(ax, axis="x", lo=1e-4):
    marks = [v for v in (1e-6, 1e-4, 1e-2, 1) if v >= lo]
    names = {1e-6: "0.0001 %", 1e-4: "0.01 %", 1e-2: "1 %", 1: "all"}
    getattr(ax, f"set_{axis}ticks")(marks)
    getattr(ax, f"set_{axis}ticklabels")([names[v] for v in marks])


def results():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(16.4, 5.9), dpi=200, gridspec_kw=dict(width_ratios=[1.0, 0.92, 0.86]))
    fig.subplots_adjust(left=0.235, right=0.988, top=0.80, bottom=0.115, wspace=0.23)

    # ---- a: each kind of edge
    keep = [r["back"] for r in load("rest_keeping.json") if r["swaps_a_beat"] == 1.0]
    heat = [r["back"] for r in load("rest_heat.json") if r["y1"] >= 1e3]
    dead = [r["back"] for r in load("rest_dead.json") if r["n"] == 3 and r["yb"] == 10 and r["rest"] in (0.278, 0.373)]
    one = next(r["back"] for r in load("rest_dropping.json") if r["w"] == 1.0)
    slab = load("rest_slab.json")
    even = [next(r["back"] for r in slab if r.get("last") == 2000), slab[-1]["sudden_edge"]]
    blob = [r["count_back"] for r in load("run_blob.json") if r["m"] <= 0.8 and r["per"] == 48]
    fade = [r["back"] for r in load("run_fade.json") if r["kind"] == "alike"]
    top = max(fade)
    kinds = [("standing still", None, None),
             ("bonds gone, nothing behind", [1, 1], BLUE),
             ("run together into one blob", [1, 1], BLUE),
             ("light's line dead, 3 voxels of it", dead, BLUE),
             ("bonds swap and drop lines, driven by heat", heat, BLUE),
             ("bonds swap and drop lines, swaps set in gently", [one, one], BLUE),
             ("bonds swap and hand lines on, once a beat", keep, BLUE),
             ("shared beat lost, whole vacuum behind", even, BLUE),
             ("vacuum running in", None, None),
             ("run together into one blob, outside the edge", blob, ORANGE),
             ("walls and seams go together, at half light's speed", [top, top], ORANGE)]
    lo = 1e-6
    n = len(kinds)
    for i, (name, v, col) in enumerate(kinds):
        y = n - 1 - i
        if v is None:
            a.text(-0.02, y, name, transform=a.get_yaxis_transform(), ha="right", va="center", fontsize=9.5, fontweight="bold")
            continue
        a.text(-0.02, y, name, transform=a.get_yaxis_transform(), ha="right", va="center", fontsize=9.3)
        x0, x1 = max(min(v), lo), max(max(v), lo)
        if max(v) < lo:
            a.annotate("", (lo * 0.9, y), (lo * 9, y), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.2))
            a.text(lo * 12, y, f"under 1 in {10 ** math.floor(-math.log10(top)):.0e}".replace("e+0", "e").replace("1e9", "a billion"), va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=0.8))
            continue
        a.plot([x0, x1], [y, y], color=col, lw=5, solid_capstyle="round")
        a.plot([x0, x1], [y, y], "o", color=col, ms=8)
        say = lambda x: "all" if x > 0.995 else (f"{100 * x:.0f}" if x >= 0.03 else f"{100 * x:.1f}")
        text = say(x1) if say(x0) == say(x1) else f"{say(x0)} to {say(x1)}"
        text = text.replace("96 to all", "96 to 100") + ("" if text == "all" else " %")
        left = x1 > 0.3                                               # no room to the right of these
        a.text(x0 / 1.7 if left else x1 * 1.9, y, text, ha="right" if left else "left", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=0.8))
    a.axvline(LIMIT, color=INK, lw=1.2, ls=(0, (4, 3)))
    a.text(LIMIT / 1.15, n - 0.55, "most that the missing\nechoes allow, 0.35 %", ha="right", va="top", fontsize=8.8, color=INK, linespacing=1.3)
    a.set_xscale("log")
    a.set_xlim(lo * 0.8, 1.9)
    a.set_ylim(-0.7, n - 0.2)
    a.set_yticks([])
    bare(a)
    pct(a, "x", 1e-6)
    a.grid(axis="x", color=GRID, lw=1)
    a.text(0, -0.115, "share of the wave's power that comes back", transform=a.transAxes, color=SOFT, fontsize=9)
    head(a, "What each kind of edge sends back", "A ring-down's wave, one swing of which is some ten times as long as the way\nthat is left to the edge", x=-0.93, y=1.17)

    # ---- b: against the drift
    cut = [r for r in load("run_cut.json") if r["yb"] == 20 and r["per"] == 48 and abs(r["mu"] - 0.632) < 1e-9]
    bl = [r for r in load("run_blob.json") if r["yb"] == 20 and r["per"] == 48]
    slow = [r for r in load("run_slow.json") if r["yb"] == 10 and r["w"] == 4]
    b.plot([r["m"] for r in cut], [r["back"] for r in cut], "-o", color=BLUE, lw=2, ms=5)
    b.plot([r["m"] for r in bl], [max(r["count_back"], 1e-9) for r in bl], "-o", color=ORANGE, lw=2, ms=5)
    b.plot([r["ye"] / 10 for r in slow], [max(r["back"], 1e-9) for r in slow], "-o", color=AQUA, lw=2, ms=5)
    b.axhline(LIMIT, color=INK, lw=1.2, ls=(0, (4, 3)))
    b.set_yscale("log")
    b.set_xlim(0, 1.3)
    b.set_ylim(1e-6, 2)
    bare(b)
    pct(b, "y", 1e-6)
    b.grid(axis="y", color=GRID, lw=1)
    b.set_xticks([0, 0.25, 0.5, 0.75, 1, 1.25])
    b.set_xlabel("how fast the vacuum runs in where the bonds go,\nin light's own speed there")
    b.text(0.93, 0.3, "run together\ninto one blob", fontsize=9, color=INK, va="center", ha="right")
    b.text(0.42, 0.045, "bonds go,\nvoxels keep\ntheir pace", fontsize=9, color=INK, va="center", ha="right")
    b.text(0.2, 1.1e-5, "walls and seams\ngo together,\nwithin four voxels", fontsize=9, color=INK, va="center")
    head(b, "Running in is what makes it black", "The same loss of bonds, the faster the vacuum runs in", y=1.17)

    # ---- c: light and the shake
    rows = load("swaps_4_6_8.json") + load("swaps_12_16.json")
    good, rough = [r for r in rows if r["swaps_before"] == 0], [r for r in rows if r["swaps_before"] > 0]
    wave = lambda r: 2 * math.pi / r["ks"]
    c.plot([wave(r) for r in good], [r["shake"] for r in good], "-o", color=ORANGE, lw=2, ms=6)
    c.plot([wave(r) for r in good], [r["light"] for r in good], "-o", color=BLUE, lw=2, ms=6)
    c.plot([wave(r) for r in rough], [r["light"] for r in rough], "o", color=BLUE, ms=6, mfc="white", mew=1.8)
    x = np.array([14, 46])
    c.plot(x, good[2]["light"] * (wave(good[2]) / x) ** 2 * 0.55, color=SOFT, lw=1.2, ls=(0, (1, 2)))
    c.text(14.5, 0.2, "a quarter, for twice\nthe length", fontsize=8.8, color=SOFT, ha="center")
    c.set_xscale("log")
    c.set_yscale("log")
    c.set_xlim(8.4, 50)
    c.set_ylim(0.08, 6)
    bare(c)
    c.set_xticks([10, 20, 40])
    c.set_xticklabels(["10", "20", "40"])
    c.set_yticks([0.1, 0.3, 1, 3])
    c.set_yticklabels(["0.1", "0.3", "1", "3"])
    c.grid(axis="y", color=GRID, lw=1)
    c.set_xlabel("wavelength, in voxels")
    c.text(31, 1.85, "a sideways shake", fontsize=9, ha="center")
    c.text(30.5, 0.42, "light", fontsize=9, ha="left")
    c.text(19.6, 2.95, "light, on a net\nalready swapped", fontsize=9, ha="left", va="center")
    head(c, "Light is no sideways shake", "What one swap for each voxel takes from a wave,\n1 = all of it, if they simply added up", y=1.17)
    fig.savefig(HERE / "what_comes_back.png")
    plt.close(fig)


def field_lines(ax, q, wall, image, box, count=16):
    """Lines of a charge at q in front of an even edge at x = wall. image: +1 where no line crosses, -1 where the edge is one
    level, 0 where lines go straight in. Worked in three dimensions, drawn in the plane through the charge."""
    q, other = np.array(q), np.array([2 * wall - q[0], q[1]])
    pull = lambda p, at: (p - at) / np.linalg.norm(p - at) ** 3
    clip = Rectangle((box[0], box[1]), box[2] - box[0], box[3] - box[1], transform=ax.transData)
    for ang in (np.arange(count) + 0.5) * 2 * np.pi / count:
        p = q + 0.12 * np.array([np.cos(ang), np.sin(ang)])
        path = [p]
        for _ in range(4000):
            e = pull(p, q) + image * pull(p, other)
            p = p + 0.02 * e / np.linalg.norm(e)
            path.append(p)
            if not (box[0] - 1 < p[0] < box[2] + 1 and box[1] - 1 < p[1] < box[3] + 1) or (image and p[0] >= wall - 1e-3):
                break
        path = np.array(path)
        ax.plot(path[:, 0], path[:, 1], color=AQUA, lw=1.6)[0].set_clip_path(clip)
        inside = np.flatnonzero((path[:, 0] > box[0]) & (path[:, 0] < box[2]) & (path[:, 1] > box[1]) & (path[:, 1] < box[3]))
        m = inside[int(len(inside) * 0.55)]
        ax.add_patch(FancyArrowPatch(path[m - 3], path[m + 3], arrowstyle="-|>", mutation_scale=9, color=AQUA, lw=0))
    ax.plot(*q, "o", color=INK, ms=9, zorder=6)


def ends():
    """A line of 377 ohms that ends in three ways."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 6.2), dpi=200)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.845, bottom=0.01, wspace=0.09)
    names = [("Open", "No field line crosses.\nThe wave comes back upright."),
             ("Short", "The edge is all at one level, and lines end on it.\nThe wave comes back upside down."),
             ("Matched, 377 ohms", "Lines go in and stay counted.\nNothing comes back.")]
    who = [["the bonds are gone", "light's line has gone dead", "a vacuum at rest, at its last voxel"],
           ["voxels lock in step, as in a superconductor", "voxels run together into one blob"],
           ["the vacuum runs in"]]
    for i, ax in enumerate(axes):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")
        ax.text(0.2, 11.0, names[i][0], fontsize=13, fontweight="bold")
        ax.text(0.2, 10.75, names[i][1], fontsize=9.8, color=SOFT, va="top", linespacing=1.4)
        ax.add_patch(Rectangle((6.6, 2.75), 3.2, 6.35, color="#f3f3f3", lw=0))
        ax.text(3.3, 8.78, "outside", fontsize=9, color=SOFT, ha="center")
        ax.text(8.2, 8.78, "the edge and inward", fontsize=9, color=SOFT, ha="center")
        for y in (8.35, 7.35):
            ax.plot([0.3, 6.6], [y, y], color=INK, lw=2)
        if i == 0:
            for y in (8.35, 7.35):
                ax.plot(6.6, y, "o", color="white", mec=INK, mew=1.8, ms=7, zorder=5)
        elif i == 1:
            ax.plot([6.6, 7.3, 7.3, 6.6], [8.35, 8.35, 7.35, 7.35], color=INK, lw=2)
        else:
            ax.plot([6.6, 7.6, 7.6], [8.35, 8.35, 8.15], color=INK, lw=2)
            ax.plot([6.6, 7.6, 7.6], [7.35, 7.35, 7.55], color=INK, lw=2)
            ax.add_patch(Rectangle((7.35, 7.55), 0.5, 0.6, fill=False, ec=INK, lw=2))
            ax.text(8.0, 7.85, "377 ohms", fontsize=9.5, va="center")
        t = np.linspace(0, 2 * np.pi, 80)
        ax.plot(0.7 + t / 2.6, 7.85 + 0.32 * np.sin(t), color=BLUE, lw=2.2)
        ax.add_patch(FancyArrowPatch((0.75, 6.98), (3.05, 6.98), arrowstyle="-|>", mutation_scale=13, color=BLUE, lw=2))
        if i < 2:
            s = 1 if i == 0 else -1
            ax.plot(3.7 + t / 2.6, 7.85 - s * 0.32 * np.sin(t), color=ORANGE, lw=2.2)
            ax.add_patch(FancyArrowPatch((6.05, 6.98), (3.75, 6.98), arrowstyle="-|>", mutation_scale=13, color=ORANGE, lw=2))
        field_lines(ax, (4.6, 4.75), 6.6, (1, -1, 0)[i], (0.3, 2.8, 9.75, 6.65))
        ax.text(2.0, 3.0, "a charge and its lines", fontsize=8.8, ha="center", va="center", color=INK, bbox=dict(fc="white", ec="none", pad=1.5))
        ax.plot([6.6, 6.6], [2.75, 9.1], color=INK, lw=1.2, ls=(0, (4, 3)))
        ax.text(0.2, 2.1, "What leads to it here", fontsize=9.8, fontweight="bold", va="top")
        for k, w in enumerate(who[i]):
            ax.text(0.3, 1.52 - 0.5 * k, "•  " + w, fontsize=9.8, va="top")
    fig.savefig(HERE / "three_ways_a_line_can_end.png")
    plt.close(fig)


if __name__ == "__main__":
    results()
    ends()
