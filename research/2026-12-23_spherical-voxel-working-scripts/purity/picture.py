"""Picture of the step: what hides the offset also blends the halves."""
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, GRID, BLUE, ORANGE, GRAY = "#191919", "#5f5f5f", "#e4e4e4", "#257de0", "#d9571a", "#8c8c8c"
plt.rcParams.update({"font.family": "Inter", "font.size": 11.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False})
Z = {}
for n in ('D', 'K1', 'K2', 'G'):
    T = open(f'out/halves_{n}.txt').read()
    Z[n] = np.array([[float(a), float(b)] for a, b in re.findall(r'^\s+([\d.]+) depths.*?purity ([\d.]+)', T, re.M)])
m = Z['K1'][:, 0]; x = np.r_[.1, m, 24, 100, 1e3, 1e4]
curve = lambda z: np.r_[1 - (1 - z[0])*(.1/.25)**2, z, z[-1]*(12/np.array([24, 100, 1e3, 1e4]))**2]
C = np.array([curve(Z[n][:, 1]) for n in Z]); lo, hi = C.min(0), C.max(0)
xx = np.logspace(-1, 4, 400); f = lambda y: 10**np.interp(np.log10(xx), np.log10(x), np.log10(y))
fig, ax = plt.subplots(figsize=(11.4, 6.6)); fig.subplots_adjust(left=.085, right=.965, top=.86, bottom=.115)
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(.1, 1e4); ax.set_ylim(8e-7, 2.2)
near = xx <= 12
ax.fill_between(xx, f(lo), f(hi), color=BLUE, alpha=.22, lw=0); ax.plot(xx[near], f(np.sqrt(lo*hi))[near], color=BLUE, lw=2.2); ax.plot(xx[~near], f(np.sqrt(lo*hi))[~near], color=BLUE, lw=2.2, ls=(0, (5, 3)))
ax.axvspan(.1, .3, color=ORANGE, alpha=.13, lw=0); ax.axhspan(8e-7, 2.9e-6, color=ORANGE, alpha=.13, lw=0)
ax.text(.112, 3.2e-3, "The weak force\nneeds clean halves:\nvoxels under 0.2 to\n0.3 depths across", fontsize=11.5, va="center", linespacing=1.35)
ax.text(.42, 1.55e-6, "To hide 174 GeV down to the electron's weight, the share must be under 3 in a million", fontsize=11.5, va="center")
ax.annotate("one curve for both:\nthe share of the offset the electron feels\n= how clean its two halves are", xy=(4.2, f(np.sqrt(lo*hi))[np.argmin(abs(xx-4.2))]), xytext=(14, .33), fontsize=12, va="center", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
ax.text(150, 1.45e-2, "dashed: carried on by its\nlaw, one over the square", fontsize=10.5, color=SOFT, va="center", linespacing=1.3)
ax.set_xlabel("size of a voxel in depths (strength of the mix)"); ax.set_ylabel("share"); ax.grid(True, which="major", color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xticks([.1, 1, 10, 100, 1e3, 1e4], ["0.1", "1", "10", "100", "1,000", "10,000"]); ax.set_yticks([1, .1, .01, 1e-3, 1e-4, 1e-5, 1e-6], ["1", "0.1", "0.01", "0.001", "1e-4", "1e-5", "1e-6"]); ax.minorticks_off()
fig.text(.085, .945, "What hides an offset from the electron also blends its two halves", fontsize=16.5, fontweight="semibold", va="center")
fig.text(.085, .895, "Four orders of plus and minus voxels (blue band). The two orange regions lie a factor of 6,000 to 7,500 in strength apart.", fontsize=11, color=SOFT, va="center")
fig.savefig("out/purity.png", dpi=200); print({n: (np.sqrt(Z[n][-1, 1]*144/2.935e-6)).round() for n in Z})
