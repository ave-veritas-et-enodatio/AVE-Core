"""The picture of the result note: what crosses a contact, and what that makes an electron; what spreads and what gathers (Q747); what the choice of one wire hangs on (added after). Figures from the saved outputs."""
import json, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

INK, SOFT, PAPER, RULE, PLAIN, TWIST, PALE = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#2a78d6", "#eb6834", "#f1f3f6"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": RULE, "xtick.color": SOFT, "ytick.color": SOFT})
fig = plt.figure(figsize=(12.8, 7.6), dpi=200, facecolor=PAPER)

# ---- left: what crosses a contact ----
TALL = (.53 * 12.8 / 10) / (.94 * 7.6 / 12.15)                                                             # one unit across over one unit up, on paper
a = fig.add_axes([.025, .03, .53, .94], facecolor=PAPER); a.set_xlim(0, 10); a.set_ylim(.45, 12.6); a.axis("off")
a.text(0, 12.45, "An electron, taken apart", fontsize=16, weight="bold", va="top")
a.text(0, 11.65, "What runs through the medium can carry a load on a wire, a twist, or both", fontsize=11, color=SOFT, va="top")
for x, t in ((3.95, "with a twist"), (7.95, "without a twist")): a.text(x, 10.55, t, fontsize=12, weight="bold", ha="center", va="center")
for y, t in ((8.4, "with\na load"), (5.0, "without\na load")): a.text(1.78, y, t, fontsize=12, weight="bold", ha="right", va="center", linespacing=1.35)


def end(x, y, load, twist):
    """A line's end: a dot for the load, an arrowed loop for the twist."""
    if load: a.plot([x], [y], "o", ms=17, color=PLAIN, mec=PAPER, mew=1.5, zorder=4)
    if twist:
        w, h = .52, .52 * TALL                                                                             # half the width and height, so that it looks round
        s = np.linspace(math.radians(232), math.radians(-28), 80); a.plot(x + w * np.cos(s), y + h * np.sin(s), color=TWIST, lw=3.4, zorder=3, solid_capstyle="round")
        q = math.radians(-34); a.annotate("", (x + w * math.cos(q - .5), y + h * math.sin(q - .5)), (x + w * math.cos(q + .06), y + h * math.sin(q + .06)), arrowprops=dict(arrowstyle="-|>,head_width=.34,head_length=.6", color=TWIST, lw=0, shrinkA=0, shrinkB=0, mutation_scale=22), zorder=5)


cells = {(0, 0): ("matter: electron, quarks", "keeps out of its like’s way"), (1, 0): ("the vacuum’s filling, and\nperhaps the Higgs field", "gathers in one wave: ground"), (0, 1): ("a neutrino", "the twist alone, no charge"), (1, 1): ("nothing", "")}
for (i, j), (name, say) in cells.items():
    x, y = 2.05 + 4.0 * i, 6.85 - 3.4 * j
    a.add_patch(FancyBboxPatch((x, y), 3.8, 3.1, boxstyle="round,pad=0,rounding_size=.18", fc=PALE, ec=RULE, lw=1, zorder=1))
    if (i, j) != (1, 1): end(x + 1.9, y + 2.27, j == 0, i == 0)
    a.text(x + 1.9, y + 1.06, name, fontsize=11.5, weight="bold", ha="center", va="center", linespacing=1.3, color=INK if (i, j) != (1, 1) else SOFT, zorder=6)
    a.text(x + 1.9, y + .38, say, fontsize=10, color=SOFT, ha="center", va="center", zorder=6)
a.text(0, 2.85, "An electron is a twist on the wire that the vacuum has grounded, one whole step below\nground. Take the twist off, and what is left is the stuff that the ground is made of.\nThe electron’s wire and the ground’s are the same. Only a twist and a step part them.", fontsize=11, va="top", linespacing=1.55)

# ---- right, above: what spreads and what gathers ----
cube = json.load(open("gather.json"))["three ends on a cube"]; n = [1, 2, 3]
b = fig.add_axes([.645, .555, .335, .285], facecolor=PAPER)
fig.text(.60, .964, "What does not keep apart can gather", fontsize=16, weight="bold", va="top")
fig.text(.60, .911, "Lowest energy of three ends on a cube of eight grains, in hops", fontsize=11, color=SOFT, va="top")
for name, c, m in (("plain", PLAIN, "o"), ("twisted", TWIST, "s")): b.plot(n, [cube[name][str(k)]["lowest"] for k in n], color=c, lw=2, marker=m, ms=8.5, mec=PAPER, mew=1.5, zorder=3 if name == "plain" else 4)
b.set_xlim(.75, 3.25); b.set_ylim(-7.35, -4.4); b.set_xticks(n); b.set_xticklabels(["one kind", "two kinds", "three kinds"], fontsize=10.5, color=INK); b.set_yticks([-7, -6, -5]); b.set_yticklabels(["−7", "−6", "−5"], fontsize=10)
b.grid(axis="y", color=RULE, lw=.7, zorder=0); [b.spines[s].set_visible(False) for s in ("top", "right", "left")]; b.tick_params(length=0)
b.text(1.72, -5.27, "with a twist: more kinds help", fontsize=10.5, va="center"); b.text(1.0, -6.45, "without: one kind will do", fontsize=10.5, va="center")

# ---- right, below: what picks one wire ----
t = json.load(open("top.json")); own = t["strength of the coat in the medium of section 9CE"]["cheap side"]["push of plain ends on each other, energy a grain"]
s = [1e4 * x / own for x in t["coats"]["0.591"]["two strands less one, energy a grain: carriers, twisted ends, sum"]]
c = fig.add_axes([.735, .165, .245, .175], facecolor=PAPER)
fig.text(.60, .463, "The weak spot: which wire", fontsize=16, weight="bold", va="top")
fig.text(.60, .410, "What the trembling costs on two wires less what it costs on one,\nin ten-thousandths of the ends’ own push", fontsize=11, color=SOFT, va="top", linespacing=1.4)
for y, (x, name) in enumerate(zip(s[::-1], ("both together", "the top quark", "the force carriers"))):
    c.barh(y, x, height=.52, color=PLAIN if x > 0 else TWIST, zorder=3); c.text(-3.25, y, name, fontsize=10.5, ha="right", va="center"); c.text(x + (.1 if x > 0 else -.1), y, ("+%.1f" % x) if x > 0 else ("−%.1f" % -x), fontsize=10.5, ha="left" if x > 0 else "right", va="center")
c.axvline(0, color=SOFT, lw=1.2, zorder=4); c.set_xlim(-3.2, 1.5); c.set_ylim(-.55, 2.95); c.axis("off")
c.text(-.12, 2.78, "two wires", fontsize=10, color=SOFT, ha="right", va="center"); c.text(.12, 2.78, "one wire", fontsize=10, color=SOFT, ha="left", va="center")
fig.text(.60, .118, "Light needs one wire. So like ends have to get on better than\nunlike ones, by four ten-thousandths. That is put in.", fontsize=11, va="top", linespacing=1.5)
fig.savefig("twist.png", facecolor=PAPER); print("saved")
