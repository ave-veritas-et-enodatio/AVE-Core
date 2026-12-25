"""The picture of the result note: an electron and a neutrino drawn up close; the charge found within a distance (Q754); what has been measured (the number added after, and Q758); what two ends make (Q759).
Blue is what an end of the coat brings, minus a half; orange is what a hole brings, plus a half. Figures from the saved outputs."""
import json, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyBboxPatch

INK, SOFT, PAPER, RULE, END, HOLE, PALE = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#2a78d6", "#eb6834", "#f1f3f6"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": RULE, "xtick.color": SOFT, "ytick.color": SOFT})
S, M, A, P = (json.load(open(n + ".json")) for n in ("sum", "measured", "after", "price"))
L = S["reach of the cloud, m"]; inside = lambda x: 1 - (1 + x) * np.exp(-x)
W, H = 12.8, 8.2
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, .968, "An electron’s charge, looked at closely", fontsize=17, weight="bold", va="top")
fig.text(.035, .922, "Its left half has half of it on the twisted end itself, and half in the vacuum’s coat around it.", fontsize=11.5, color=SOFT, va="top")

# ---- the two of them, drawn ----
a = fig.add_axes([.035, .640, .52, .255], facecolor=PAPER); a.set_xlim(0, .52 * W); a.set_ylim(0, .255 * H); a.axis("off")
y, x = np.mgrid[-1:1:300j, -1:1:300j]; d = np.hypot(x, y)
for cx, name, c, around, total in ((1.05, "Electron", END, "−½", "−1"), (4.30, "Neutrino", HOLE, "+½", "0")):
    shade = np.zeros((300, 300, 4)); shade[..., :3] = to_rgb(c); shade[..., 3] = np.where(d < 1, .62 * np.exp(-2.9 * d) * np.clip((1 - d) / .25, 0, 1), 0); cy = 1.04
    a.imshow(shade, extent=[cx - 1.02, cx + 1.02, .02, 2.06], zorder=1, interpolation="bilinear", aspect="auto")
    t = np.linspace(math.radians(232), math.radians(-28), 80); q = .19; a.plot(cx + q * np.cos(t), cy + q * np.sin(t), color=INK, lw=2.1, zorder=3, solid_capstyle="round")
    e = math.radians(-34); a.annotate("", (cx + q * math.cos(e - .5), cy + q * math.sin(e - .5)), (cx + q * math.cos(e + .06), cy + q * math.sin(e + .06)), arrowprops=dict(arrowstyle="-|>,head_width=.26,head_length=.46", color=INK, lw=0, shrinkA=0, shrinkB=0, mutation_scale=16), zorder=4)
    a.plot([cx], [cy], "o", ms=8.5, color=END, mec=PAPER, mew=1.2, zorder=5); tx = cx + 1.08
    a.text(tx, 1.64, name, fontsize=13, weight="bold", va="center"); a.text(tx, 1.28, "−½ on the point", fontsize=10.8, va="center"); a.text(tx, .99, around + " around it", fontsize=10.8, va="center"); a.text(tx, .68, total + " from afar", fontsize=10.8, va="center", weight="bold")

# ---- charge within a distance ----
b = fig.add_axes([.085, .070, .375, .455], facecolor=PAPER); r = np.geomspace(1e-20, 1e-15, 600); apart = 6e-19
fig.text(.035, .612, "Charge found within a distance", fontsize=13.5, weight="bold", va="top"); fig.text(.035, .574, "Left halves, as another electron’s right half finds them", fontsize=10.8, color=SOFT, va="top")
near = S["charge within a distance, units"]["as close as LEP2 came, hbar c / 207 GeV"]["m"]
b.plot([L, L], [-1.12, .84], color=RULE, lw=1.2, zorder=1); b.plot([near, near], [-1.12, .84], color=RULE, lw=1.2, ls=(0, (4, 3)), zorder=1)
for share, label, name in ((-.5, -.5, "electron  −1"), (-.5, .5, "neutrino  0"), (1 / 6, .5, "up quark  +⅔"), (1 / 6, -.5, "down quark  −⅓")):
    far = r >= apart; b.plot(r[far], share + label * inside(r[far] / L), color=END if label < 0 else HOLE, lw=2.3, zorder=3); b.text(1.18e-15, share + label, name, fontsize=11, va="center", clip_on=False)
for share in (-.5, 1 / 6): b.plot(r[r <= apart * 1.02], np.full((r <= apart * 1.02).sum(), share), color=INK, lw=2.6, zorder=4)
b.set_xscale("log"); b.set_xlim(1e-20, 1e-15); b.set_ylim(-1.12, 1.12); b.set_yticks([-1, -.5, 0, .5]); b.set_yticklabels(["−1", "−½", "0", "+½"], fontsize=10.5, color=INK)
b.set_xticks([1e-20, 1e-19, 1e-18, 1e-17, 1e-16, 1e-15]); b.set_xticklabels(["10⁻²⁰", "10⁻¹⁹", "10⁻¹⁸", "10⁻¹⁷", "10⁻¹⁶", "10⁻¹⁵ m"], fontsize=10); b.minorticks_off(); b.tick_params(length=0)
b.grid(axis="y", color=RULE, lw=.6, zorder=0); [b.spines[s].set_visible(False) for s in ("top", "right", "left")]
b.text(1.25e-20, .205, "up and down\nquark alike: +⅙", fontsize=10.3, va="bottom", linespacing=1.3); b.text(1.25e-20, -.460, "electron and\nneutrino alike: −½", fontsize=10.3, va="bottom", linespacing=1.3)
b.text(L * 1.05, .88, "reach of the cloud,\n2.5 × 10⁻¹⁸ m", fontsize=9.8, color=SOFT, va="bottom", linespacing=1.35); b.text(near * 1.05, .88, "as close as\nLEP2 looked", fontsize=9.8, color=SOFT, va="bottom", ha="right", linespacing=1.35)

# ---- what has been measured ----
fig.text(.615, .922, "Measured up close", fontsize=13.5, weight="bold", va="top"); fig.text(.615, .884, "How much of a whole charge is found", fontsize=10.8, color=SOFT, va="top")
c = fig.add_axes([.615, .565, .36, .29], facecolor=PAPER); c.set_xlim(-.10, 1.12); c.set_ylim(0, 10); c.axis("off")
one = A["the right half of one finds on the left half of another, or the other way round"]; nu = M["Q758"]["all experiments"]["on the neutrino's point, units: from the weights"]
for top, title, (v, e), k, other, say in ((9.6, "On a left half of an electron, muon or tau, by a right half (LEP2)", one["measured, of a unit"], one["by the count"], 1, "a whole charge,\nwithout the Z"), (4.9, "On a neutrino’s point, by an electron’s right half", nu, .5, 0, "an empty\nneutrino")):
    c.text(-.10, top, title, fontsize=10.2, va="center"); h = top - 2.55
    c.plot([0, 1], [h, h], color=RULE, lw=1, zorder=1); c.plot([k, k], [h - .75, h + .75], color=SOFT, lw=2.2, zorder=3, solid_capstyle="round"); c.plot([other], [h], "o", ms=8, mfc=PAPER, mec=SOFT, mew=1.4, zorder=4)
    c.errorbar([v], [h], xerr=[e], color=INK, lw=2.2, capsize=0, zorder=4); c.plot([v], [h], "o", ms=8.5, color=INK, mec=PAPER, mew=1.2, zorder=5)
    c.text(v + .055, h + .72, "%.2f ± %.2f" % (v, max(e, .01)), fontsize=10.8, weight="bold", va="center"); c.text(other + (.0 if other else .035), h + (.72 if other else .72), say.replace("\n", " " if not other else "\n"), fontsize=9.4, color=SOFT, ha="center" if other else "left", va="bottom" if other else "center", linespacing=1.25)
    [c.text(p, h - 1.12, s, fontsize=9.4, color=SOFT, ha="center", va="center") for p, s in ((0, "0"), (1, "1"))]
c.plot([-.085], [.25], "o", ms=7, color=INK); c.text(-.055, .25, "measured", fontsize=9.6, va="center"); c.plot([.19, .19], [-.05, .55], color=SOFT, lw=2.2, solid_capstyle="round"); c.text(.215, .25, "a point and a cloud, by the count", fontsize=9.6, va="center")
fig.text(.615, .556, "LEP2 makes its pairs in a flash. There the cloud takes a tenth off the half.\nA whole charge on a point and the Z’s push give the same 0.40.", fontsize=9.4, color=SOFT, va="top", linespacing=1.45)

# ---- what two ends make ----
fig.text(.615, .488, "What two ends make", fontsize=13.5, weight="bold", va="top"); fig.text(.615, .450, "One from the coat, and one with a twist (at rest) or without", fontsize=10.8, color=SOFT, va="top")
t = fig.add_axes([.615, .045, .36, .390], facecolor=PAPER); t.set_xlim(0, 10); t.set_ylim(0, 10); t.axis("off")
for x0, s in ((3.92, "with: matter"), (8.02, "without: force")): t.text(x0, 9.25, s, fontsize=10.8, weight="bold", ha="center", va="center")
heavy = lambda g: "{:,.0f}".format(round(g / .51099895e-3, -3))
cells = {(0, 0): ("electron  −1\ndown quark  −⅓", "can be light"), (1, 0): ("W  −1", heavy(80.3625) + " electrons heavy"), (0, 1): ("neutrino  0\nup quark  +⅔", "can be light"), (1, 1): ("Z  0\nHiggs particle  0", heavy(91.1879) + " and " + heavy(125.13))}
for (i, j), (name, say) in cells.items():
    x0, y0, w, h = 1.95 + 4.1 * i, 4.65 - 4.25 * j, 3.94, 4.0
    t.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=.16", fc=PALE, ec=RULE, lw=1, zorder=1))
    t.text(x0 + w / 2, y0 + 2.45, name, fontsize=11, weight="bold", ha="center", va="center", linespacing=1.45, zorder=3); t.text(x0 + w / 2, y0 + .68, say, fontsize=9.4, color=SOFT, ha="center", va="center", zorder=3)
for y0, s, c0 in ((6.65, "an end\n−½", END), (2.40, "a hole\n+½", HOLE)): t.text(1.72, y0, s, fontsize=10.8, weight="bold", ha="right", va="center", linespacing=1.4); t.plot([.12], [y0 + .0], "o", ms=8.5, color=c0, mec=PAPER, mew=1.2)
fig.savefig("half_and_half.png", facecolor=PAPER); print("saved")
