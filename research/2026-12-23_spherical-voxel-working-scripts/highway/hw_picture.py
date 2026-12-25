"""One picture for the note: left, speed is a product and ohms a ratio; right, how far apart each idea leaves the two top speeds, against what is measured."""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

HERE = os.path.dirname(os.path.abspath(__file__)); R = lambda n: json.load(open(os.path.join(HERE, "out", n)))
ohms, strips, shared, fine, loads = R("ohms.json"), R("strips.json"), R("push_shared.json"), R("push_fine.json"), R("loads_shared_56_16.json")["shared"]
BLUE, ORANGE, AQUA, INK, INK2, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2})
W, H = 15.2, 7.0; fig = plt.figure(figsize=(W, H), dpi=110); fig.patch.set_facecolor("white")
a, b = fig.add_axes([.055, .105, .355, .735]), fig.add_axes([.635, .105, .35, .735])
c = 2.99792458e8

# ---------- left ----------
x0, x1, y0, y1 = .08, 400., .06, 200.
C = np.array([x0, x1])
def speed(v, lab, at, bold=False):
    a.plot(C, 1 / (v * v * C * 1e-12) * 1e6, color=INK2 if bold else "#c9c9c9", lw=1.6 if bold else 1, zorder=1)
    a.text(at, 1 / (v * v * at * 1e-12) * 1e6, lab, color=INK2, fontsize=10, rotation=-SL, ha="center", va="center", rotation_mode="anchor", bbox=dict(fc="white", ec="none", pad=1.5), zorder=2)
def ohm(z, lab, at):
    a.plot(C, z * z * C * 1e-12 * 1e6, color="#c9c9c9", lw=1, zorder=1)
    a.text(at, z * z * at * 1e-12 * 1e6, lab, color=INK2, fontsize=10, rotation=SL, ha="center", va="center", rotation_mode="anchor", bbox=dict(fc="white", ec="none", pad=1.5), zorder=2)
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(x0, x1); a.set_ylim(y0, y1)
SL = np.degrees(np.arctan((.735 * H / np.log10(y1 / y0)) / (.355 * W / np.log10(x1 / x0))))
r = [x for x in strips["rows"] if x["gap"] == .5 and x["grid"] == .01][0]["one filling, 4.3 all round"]
speed(c, "light's speed", 1.35, True); speed(r["even"]["speed over c"] * c, "speed in circuit board", 6.)
ohm(ohms["Z0"], "377 ohm", 110.); ohm(ohms["electron's own line"]["ohm"], "12,906 ohm", .62); ohm(50., "50 ohm", 42.)
pt = lambda x, y, col: a.plot([x], [y], "o", ms=11, color=col, mec="white", mew=2, zorder=5)
L, E = ohms["light's line"], ohms["electron's own line"]
pt(L["C, pF/m"], L["L, uH/m"], BLUE); a.annotate("light", (L["C, pF/m"], L["L, uH/m"]), (-13, 0), textcoords="offset points", fontsize=12, weight="bold", ha="right", va="center")
pt(E["C, pF/m"], E["L, uH/m"], ORANGE); a.annotate("the electron's\nown wave", (E["C, pF/m"], E["L, uH/m"]), (.14, 4.2), textcoords="data", fontsize=12, weight="bold", va="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=1, shrinkB=9))
for k in ("even", "odd"):
    z, v = r[k]["ohm of one strip"], r[k]["speed over c"] * c; pt(1 / (z * v) * 1e12, z / v * 1e6, AQUA)
z, v = r["even"]["ohm of one strip"], r["even"]["speed over c"] * c
a.annotate("two strips buried\nin one circuit board:\none speed,\n%.0f and %.0f ohm" % (r["even"]["ohm of one strip"], r["odd"]["ohm of one strip"]), (1 / (z * v) * 1e12, z / v * 1e6), (395., 2.35), textcoords="data", fontsize=11, ha="right", va="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=1, shrinkB=9, relpos=(.62, 0)))
a.set_xlabel("capacitance, pF per meter"); a.set_ylabel("inductance, µH per meter")
a.xaxis.set_major_locator(FixedLocator([.1, 1, 10, 100])); a.xaxis.set_major_formatter(FixedFormatter(["0.1", "1", "10", "100"])); a.yaxis.set_major_locator(FixedLocator([.1, 1, 10, 100])); a.yaxis.set_major_formatter(FixedFormatter(["0.1", "1", "10", "100"])); a.xaxis.set_minor_locator(NullLocator()); a.yaxis.set_minor_locator(NullLocator())
for s in ("top", "right"): a.spines[s].set_visible(False)
for s in ("left", "bottom"): a.spines[s].set_color("#bdbdbd")
a.set_title("Same speed is not the same ohms", loc="left", fontsize=14, weight="bold", pad=26)
a.text(0, 1.022, "Speed is set by L times C, ohms by L over C.", transform=a.transAxes, fontsize=11, color=INK2)

# ---------- right ----------
m = "m = 0.025"; three = [abs(v["speed off light's"]) for k, v in shared[m].items()]; f = abs(list(fine[m].values())[0]["speed off light's"])
rip = [abs(loads["light made of nothing else, spacing %s m" % s]["light's speed over the electron's free one, less 1"]) for s in ("5e-28", "3.5e-29", "1.616e-35")]
rows = [("One highway, electron's own\nfield counted: its three parts", three, INK), ("The same, with a light line\non every half step", [f], INK), ("Light as a ripple of the\nelectrons' own sea", [max(rip)], INK)]
b.set_xscale("log"); b.set_xlim(1e-21, 1e-1); b.set_ylim(-.75, 3.35)
for i, (lab, xs, col) in enumerate(rows):
    y = 2.5 - i * 1.0
    b.plot([1e-21, 1e-1], [y, y], color=GRID, lw=1, zorder=0)
    b.plot(xs, [y] * len(xs), "o", ms=11, color=col, mec="white", mew=2, zorder=5)
    b.text(-.03, y, lab, transform=b.get_yaxis_transform(), ha="right", va="center", fontsize=11.5)
b.text(min(three) * .5, 2.5, "0.03, 0.06 and 0.13 per cent", ha="right", va="center", fontsize=11, bbox=dict(fc="white", ec="none", pad=2)); b.text(f * .42, 1.5, "0.93 per cent", ha="right", va="center", fontsize=11, bbox=dict(fc="white", ec="none", pad=2)); b.text(max(rip) * .42, .5, "0.5 to 0.7 per cent", ha="right", va="center", fontsize=11, bbox=dict(fc="white", ec="none", pad=2))
b.plot([2.45e-20] * 2, [-.75, 3.05], color=INK2, lw=1.5, ls=(0, (6, 4)), zorder=2); b.text(2.45e-20 * 1.6, -.28, "measured: at most 2.5 parts in 10$^{20}$\nif the electron is the faster one,\n40 in 10$^{20}$ if light is", fontsize=11, va="center", ha="left", bbox=dict(fc="white", ec="none", pad=2))
b.yaxis.set_major_locator(NullLocator()); b.xaxis.set_major_locator(FixedLocator([1e-20, 1e-15, 1e-10, 1e-5, 1e-2])); b.xaxis.set_major_formatter(FixedFormatter(["10$^{-20}$", "10$^{-15}$", "10$^{-10}$", "10$^{-5}$", "1 per cent"])); b.xaxis.set_minor_locator(NullLocator())
for s in ("top", "right", "left"): b.spines[s].set_visible(False)
b.spines["bottom"].set_color("#bdbdbd"); b.set_xlabel("difference left between the electron's top speed and light's")
b.set_title("Each idea ties the two speeds to a per cent or less, not to 20 digits", loc="left", fontsize=14, weight="bold", pad=26, x=-.5)
b.text(-.5, 1.022, "First order of the push at 1/137, on nets with six ports, for slow waves.", transform=b.transAxes, fontsize=11, color=INK2)
fig.savefig(os.path.join(HERE, "one_highway_two_halves_377_ohm.png"), facecolor="white")
