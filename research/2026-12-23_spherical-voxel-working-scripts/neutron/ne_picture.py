"""The picture of the result note: an electron as a fourth piece inside a proton, with what is measured against it, and an electron that takes one of the three places.
Orange is the electron's end, blue the end that it puts out. Usage: ne_picture.py [folder for the picture]"""
import json, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1] if len(sys.argv) > 1 else HERE
sums = json.load(open(os.path.join(HERE, "sums.json")))
INK, SOFT, PAPER, RULE, ELECTRON, OUT, PLAIN, GOOD, BAD = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#eb6834", "#257de0", "#dfe4ec", "#0a7d4f", "#c0392b"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
W, H = 12.8, 8.3
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, .968, "Is a neutron a proton with an electron in the middle?", fontsize=17, weight="bold", va="top")
fig.text(.035, .922, "On paper, no. But an electron can go in: it takes one of the three places, and what was there leaves as a neutrino.", fontsize=11.5, color=SOFT, va="top")
fig.add_artist(plt.Line2D([.425, .425], [.05, .865], color=RULE, lw=1))

# ---- left: a fourth piece ----
fig.text(.035, .868, "The electron as a fourth piece", fontsize=13.5, weight="bold", va="top")
a = fig.add_axes([.035, .475, .36, .36], facecolor=PAPER); a.set_aspect("equal"); a.axis("off")
half = .36 * W / (.36 * H); a.set_xlim(-half, half); a.set_ylim(-1, 1)


def end(ax, x, y, text, fill, ink="white", r=.17, size=12.5):
    ax.add_patch(Circle((x, y), r, facecolor=fill, edgecolor=PAPER, lw=2, zorder=4))
    ax.text(x, y - .005, text, fontsize=size, weight="bold", color=ink, ha="center", va="center", zorder=5)


a.add_patch(Circle((0, 0), .93, facecolor="#f1f3f7", edgecolor=RULE, lw=1.4))
for x, y, t in ((0, .62, "2/3"), (-.54, -.31, "2/3"), (.54, -.31, "−1/3")):
    end(a, x, y, t, PLAIN, INK, .19)
end(a, 0, 0, "−1", ELECTRON, r=.19)
rows = (("✓", GOOD, "Charge", "0, as it should be."),
        ("✗", BAD, "Spin", "Two halves make none or one. A neutron\nhas a half."),
        ("✗", BAD, "Weight", "Held in there, the electron has %.0f MeV.\nA neutron is only %.2f MeV over the two." % (sums["box"]["energy"], sums["weight"]["neutron over proton and electron"])),
        ("✗", BAD, "Layout", "Minus in the middle. Measured, the minus\nis farther out on the average."),
        ("✗", BAD, "Count", "Fast electrons count the charges inside.\nThey find no whole one."))
y = .420
for mark, color, head, text in rows:
    first, *more = text.split("\n")
    fig.text(.036, y, mark, fontsize=13, color=color, weight="bold", va="baseline")
    fig.text(.060, y, head, fontsize=10.5, weight="bold", va="baseline")
    for k, line in enumerate([first] + more):
        fig.text(.122, y - .0245 * k, line, fontsize=10.5, va="baseline")
    y -= .055 + .0245 * len(more)

# ---- right: it takes a place ----
left, wide = .455, .52
fig.text(left, .868, "The electron takes one of the three places", fontsize=13.5, weight="bold", va="top")
b = fig.add_axes([left, .235, wide, .60], facecolor=PAPER); b.axis("off")
X, Y = 10.0, 10.0 * .60 * H / (wide * W)
b.set_xlim(0, X); b.set_ylim(0, Y); b.set_aspect("equal")
columns = (2.45, 4.05, 5.65, 8.35)
names = ("strand 1", "strand 2", "strand 3", "fourth strand")
high, low = Y - 2.15, 1.75
for x, name in zip(columns, names):
    b.plot([x, x], [.95, Y - 1.05], color=RULE, lw=1.4, zorder=1)
    b.text(x, Y - .62, name, fontsize=10.5, color=SOFT, ha="center", va="center")
before = (("2/3", OUT, "white"), ("2/3", PLAIN, INK), ("−1/3", PLAIN, INK), ("−1", ELECTRON, "white"))
after = (("−1/3", ELECTRON, "white"), ("2/3", PLAIN, INK), ("−1/3", PLAIN, INK), ("0", OUT, "white"))
for level, ends in ((high, before), (low, after)):
    for x, (t, fill, ink) in zip(columns, ends):
        end(b, x, level, t, fill, ink, .50, 13)
b.text(0, high, "before", fontsize=11, color=SOFT, va="center"); b.text(0, low, "after", fontsize=11, color=SOFT, va="center")
for x0, x1, color, bend in ((columns[3], columns[0], ELECTRON, -.10), (columns[0], columns[3], OUT, .10)):
    b.add_patch(FancyArrowPatch((x0, high), (x1, low), connectionstyle="arc3,rad=%.2f" % bend, arrowstyle="-|>,head_width=5,head_length=9", color=color, lw=2.6, shrinkA=30, shrinkB=32, zorder=3))
for x, t in ((columns[1], "a proton"), (columns[3], "an electron")):
    b.text(x, high + .80, t, fontsize=11, weight="bold", ha="center", va="center", zorder=6, bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
for x, t in ((columns[1], "a neutron"), (columns[3], "a neutrino")):
    b.text(x, low - .82, t, fontsize=11, weight="bold", ha="center", va="center", zorder=6, bbox=dict(facecolor=PAPER, edgecolor="none", pad=1.5))
fig.text(left, .222, "Charge, spin and the count of charges come out right this way. The ends carry no\nnames, so one may as well say that the electron and a quark swapped labels.\nThat is known physics.\n\n"
         "When a neutron falls apart, the electron is new. A short line opens on the fourth\nstrand, with the electron at one end and an antineutrino at the other. They share\nthe energy.", fontsize=10.5, va="top", linespacing=1.45)
fig.savefig(os.path.join(folder, "three_places.png"), facecolor=PAPER)
