"""The picture of the result note: three ropes of three strands closed into rings, the star of 120 degrees, and a load on one phase split into its parts.
Orange is the electron; blue, green and yellow are the three phases. The ropes are drawn from tp_ropes.py, whose links tp_check.py has worked out. Usage: tp_picture.py [folder for the picture]"""
import math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tp_ropes import strand                                                                        # noqa: E402

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, SOFT, PAPER, RULE, ELECTRON = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#eb6834"
PHASES = ("#257de0", "#00b894", "#f2a600")
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
W, H = 12.8, 9.9
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, .974, "Is a proton three electrons threaded together, or one folded up?", fontsize=17, weight="bold", va="top")
fig.text(.035, .936, "On paper, nearly: three of the electron’s own kind, one on each phase, and not three whole electrons. The 120° points nowhere in space.", fontsize=11.5, color=SOFT, va="top")


def rope(box, kind, steps, colors):
    """Seen from above. Bits are drawn from the lowest to the highest, each with a pale rim, so that what lies on top covers what lies below."""
    a = fig.add_axes(box, facecolor=PAPER); a.set_xlim(-1.42, 1.42); a.set_ylim(-1.42, 1.42); a.set_aspect("equal"); a.axis("off")
    bits = []
    for which, color in enumerate(colors):
        x, y, z = strand(kind, steps, which, 540)
        n = len(x)
        for i in range(0, n, 4):
            rim, core = np.arange(i, i + 5) % n, np.arange(i - 2, i + 7) % n
            bits.append((z[(i + 2) % n], np.column_stack([x[rim], y[rim]]), np.column_stack([x[core], y[core]]), color))
    for order, (_, rim, core, color) in enumerate(sorted(bits, key=lambda b: b[0])):
        a.add_collection(LineCollection([rim], colors=PAPER, linewidths=9.5, zorder=order, capstyle="butt"))
        a.add_collection(LineCollection([core], colors=color, linewidths=4.6, zorder=order, capstyle="butt"))
    return a


TOP, SIZE, WIDE = .600, .285, .285 * H / W
cells = (.035, .36, .685)
said = (
    ("Your window shade", "plaited", 1, (ELECTRON,), "One electron laid in three: one third of a plait.\nIt can become three loops and never two, and\nkeeps its half unit of spin. But nothing found\nholds it shut: without a strap it springs open."),
    ("AVE-Core’s proton", "plaited", 3, PHASES, "The same plait, three thirds: three loops.\nNo two of them are linked, and yet none\ncomes free."),
    ("Your three threaded electrons", "twisted", 3, PHASES, "A rope with one whole turn: each loop goes\nthrough both others. Charge +1 like a proton,\nbut never 0, so there is no neutron."),
)
for x, (head, kind, steps, colors, text) in zip(cells, said):
    rope([x + .005, TOP, WIDE, SIZE], kind, steps, colors)
    fig.text(x, .898, head, fontsize=13.5, weight="bold", va="top")
    fig.text(x, TOP - .003, text, fontsize=10.5, va="top", linespacing=1.45)
fig.add_artist(plt.Line2D([.035, .965], [.492, .492], color=RULE, lw=1))

# ---- the star ----
fig.text(.035, .474, "Which way 120° goes", fontsize=13.5, weight="bold", va="top")
s = fig.add_axes([.035, .135, .30, .30], facecolor=PAPER); s.set_xlim(-1.9, 1.9); s.set_ylim(-1.15, 1.15 * 2 - .75); s.set_aspect("equal"); s.axis("off")
for k, (color, name) in enumerate(zip(PHASES, "abc")):
    t = math.radians(90 - 120 * k)
    tip = np.array([math.cos(t), math.sin(t)])
    s.add_patch(FancyArrowPatch(.14 * tip, 1.05 * tip, arrowstyle="-|>,head_width=5,head_length=9", color=color, lw=3.2, shrinkA=0, shrinkB=0, zorder=3))
    if k:
        s.text(*(1.22 * tip), "phase " + name, fontsize=10.5, ha="center", va="top")
    else:
        s.text(.16, .98, "quark on phase a", fontsize=10.5, ha="left", va="center")
turn = np.radians(np.linspace(82, -22, 40))
s.plot(.42 * np.cos(turn), .42 * np.sin(turn), color=SOFT, lw=1.2, zorder=1)
s.text(.50, .30, "120°", fontsize=10.5, color=SOFT, va="center")
s.plot([0], [0], "o", ms=13, color=ELECTRON, mec=PAPER, mew=2, zorder=5)
s.annotate("electron: its own\narrow points at you", (-.07, .02), (-1.88, .58), fontsize=10.5, va="center", linespacing=1.25, arrowprops=dict(arrowstyle="-", color=RULE, lw=1.2, shrinkA=2, shrinkB=6))
fig.text(.035, .118, "These are the strands’ directions and none in\nspace. Along each arrow the other two take away\nwhat the first one has: 2/3 − 1/3 − 1/3 = 0.\nSo they screen each other fully.", fontsize=10.5, va="top", linespacing=1.45)

# ---- a load on one phase ----
left, across = .385, .58
fig.text(left, .474, "A quark is a load on one phase", fontsize=13.5, weight="bold", va="top")
b = fig.add_axes([left, .125, across, .322], facecolor=PAPER); UNIT = 10.0
b.set_xlim(0, UNIT); b.set_ylim(0, UNIT * .322 * H / (across * W)); b.axis("off")
top = b.get_ylim()[1]
columns = ((1.45, "the load"), (4.35, "in step:\nwhat light reads"), (7.45, "turning:\nwhat the strong push reads"))
for x, head in columns:
    b.text(x - .05, top - .02, head, fontsize=10.5, color=SOFT, va="top", linespacing=1.3)
rows = (("one\nquark", (1, 0, 0)), ("one on\neach phase", (1, 1, 1)))
FULL = .92                                                                                         # height of one whole unit
for (name, load), base in zip(rows, (top - 2.02, top - 3.98)):
    b.text(0, base + .40, name, fontsize=10.5, va="center", linespacing=1.25)
    step = sum(load) / 3
    for x, part in zip((c[0] for c in columns), (load, (step,) * 3, tuple(v - step for v in load))):
        b.plot([x - .05, x + 1.80], [base, base], color=RULE, lw=1, zorder=1)
        for k, v in enumerate(part):
            low = base if v > 0 else base + v * FULL
            if abs(v) > 1e-9:
                b.add_patch(Rectangle((x + .60 * k + .06, low), .44, abs(v) * FULL, color=PHASES[k], lw=0, zorder=2))
            label = {1: "1", 0: "0"}.get(round(v, 6), ("−" if v < 0 else "") + "%d/3" % round(abs(3 * v)))
            b.text(x + .60 * k + .28, (base + v * FULL + .06) if v >= 0 else (base + v * FULL - .07), label, fontsize=10, ha="center", va="bottom" if v >= 0 else "top")
            b.text(x + .60 * k + .28, base - (.07 if v >= 0 else -.07), "abc"[k], fontsize=9.5, color=SOFT, ha="center", va="top" if v >= 0 else "bottom")
    for x, mark in ((columns[1][0] - .55, "="), (columns[2][0] - .62, "+")):
        b.text(x, base + .40, mark, fontsize=14, color=SOFT, ha="center", va="center")
fig.text(left, .118, "Light reads a third of the one, and one whole charge of the three. The electron, on the\nneutral, brings that one back. A down quark is such a load with its sign turned over, −1/3.\nAn up quark has one whole charge more, 2/3. So two ups and a down make a proton, +1,\nand two downs and an up a neutron, 0.", fontsize=10.5, va="top", linespacing=1.45)
fig.savefig(os.path.join(folder, "two_pictures.png"), facecolor=PAPER)
