"""The picture what_the_coat_is_made_of.png (section 9HF). Left: where the coat's ripple would lie for each make of the coat, against how fine the voxels are. Right: the coat's own
trembling against its level, for averages of every size from one voxel to an electron. Read from out/growth.json, out/voxel.json and out/check.json; only the view is chosen here."""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.special import hyperu

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
G, X = J('growth.json')['scan for the picture'], J('voxel.json')
BLUE, ORANGE, AQUA, VIOLET, INK, SOFT, LINE = '#257de0', '#f47230', '#00b894', '#6a4ce2', '#191919', '#666666', '#d9d9d9'
HC, LEVEL = 1.973269804e-16, 246.21964
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 12.5, 'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans', 'mathtext.bf': 'Liberation Sans', 'mathtext.cal': 'Liberation Sans', 'mathtext.sf': 'Liberation Sans', 'mathtext.tt': 'Liberation Sans'})
fig = plt.figure(figsize=(13.6, 7.4), dpi=150, facecolor='white')
fig.text(.025, .955, "What is the vacuum's coat made of?", fontsize=19, fontweight='bold', color=INK, va='center')
fig.text(.025, .912, "The coat is what turns an electron's left half into its right half. It is in step everywhere, and it can ripple.", fontsize=13, color=SOFT, va='center')


def plain(ax):
    for s in ('top', 'right', 'left', 'bottom'):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, colors=SOFT, labelsize=12); ax.minorticks_off(); ax.set_axisbelow(True)


# left: the ripple of each make
ax = fig.add_axes([.055, .165, .47, .595]); plain(ax)
fig.text(.025, .845, "Its ripple tells pairs and stiff stuff from a plain wave", fontsize=14.5, fontweight='bold', color=INK, va='center')
fig.text(.025, .807, "Where the ripple would lie, in GeV, if the coat's stuff sits on voxels of a given spacing", fontsize=12.5, color=INK, va='center')
d = HC / np.array(G['scale, GeV'])
ax.set_xscale('log'); ax.set_xlim(1.4e-26, 1.2e-35); ax.set_ylim(95, 362)
ax.set_xticks([1e-27, 1e-29, 1e-31, 1e-33, 1e-35]); ax.set_xticklabels(['$10^{-27}$ m', '$10^{-29}$', '$10^{-31}$', '$10^{-33}$', '$10^{-35}$']); ax.set_yticks([100, 150, 200, 250, 300, 350]); ax.grid(axis='y', color=LINE, lw=.8)
ax.plot([d[0], d[-1]], [345.14] * 2, color=VIOLET, lw=2.4); ax.plot(d, G['pairs of top quarks'], color=VIOLET, lw=2.4)
ax.fill_between(d, G['from 2, two steps deep'], G['boundless, one step deep'], color=ORANGE, alpha=.35, lw=0); ax.plot(d, G['boundless, one step deep'], color=ORANGE, lw=2.4)
ax.fill_between(d, G['no self-push, top quark 171.5'], G['no self-push, strong push 0.1171'], color=BLUE, alpha=.22, lw=0); ax.plot(d, G['no self-push'], color=BLUE, lw=2.4)
ax.plot([1.4e-26, 1.2e-35], [125.13] * 2, color=INK, lw=1.6)
t = dict(color=INK, fontsize=12.5, ha='left', linespacing=1.25)
ax.text(9e-27, 349, "pairs of top quarks, as in a plain superconductor: twice the gap", va='bottom', **t)
ax.text(3e-29, 272, "the same pairs, with all known pushes counted", va='bottom', **t)
ax.text(3e-29, 199, "anything that pushes hard on itself: turning voxels,\npairs bound tight, one load to a voxel", va='bottom', **t)
ax.text(3e-29, 134, "a plain wave that does not push on itself", va='bottom', **t)
ax.text(3e-29, 119.5, "measured: 125.1", va='top', fontweight='bold', **t)
ax.axvline(5e-28, ymin=.0, ymax=.86, color=SOFT, lw=1, ls=(0, (2, 3)), zorder=0)
ax.text(4.1e-28, 316, "largest spacing that light allows", color=SOFT, fontsize=11.5, ha='left', va='bottom'); ax.text(1.5e-35, 101.5, "Planck length", color=SOFT, fontsize=11.5, ha='right', va='bottom')

# right: the level under the noise
bx = fig.add_axes([.61, .165, .37, .595]); plain(bx)
fig.text(.555, .845, "At one voxel its level is buried in its own noise", fontsize=14.5, fontweight='bold', color=INK, va='center')
fig.text(.555, .807, "The coat's level and its noise, averaged over a given width, in GeV", fontsize=12.5, color=INK, va='center')
C = J('check.json')
rms, cross = X['at 5e-28 m']['trembling, GeV'], C["width at which level and trembling are equal, with the ripple's weight, m"]
flat, OWN, E = HC / (4 * math.pi * rms), HC / 125.13, 3.86159e-13                          # an average narrower than the first lies inside one voxel; the ripple's own length; the electron's
def noise(R):
    x = np.maximum((np.asarray(R) / OWN) ** 2, 1e-300)
    return HC / (4 * math.pi * OWN) * np.sqrt(np.where(x < 1e-9, 1 / x, hyperu(2, 2, np.maximum(x, 1e-9))))         # far below the ripple's length its weight does not count
assert abs(noise(E) / (C["at the electron's own length"]['trembling, eV'][0] * 1e-9) - 1) < 1e-4 and abs(noise(flat) / rms - 1) < 1e-4
bx.set_xscale('log'); bx.set_yscale('log'); bx.set_xlim(8e-30, 3e-12); bx.set_ylim(2e-12, 1e13); bx.minorticks_off()
bx.set_xticks([1e-27, 1e-23, 1e-19, 1e-15]); bx.set_xticklabels(['$10^{-27}$ m', '$10^{-23}$', '$10^{-19}$', '$10^{-15}$']); bx.set_yticks([1e-9, 1e-3, 1e3, 1e9]); bx.set_yticklabels(['$10^{-9}$', '0.001', '1,000', '$10^9$']); bx.grid(axis='y', color=LINE, lw=.8)
R = np.logspace(math.log10(flat), math.log10(E), 300)
bx.plot([1.2e-29, flat], [rms, rms], color=ORANGE, lw=2.4); bx.plot(R, noise(R), color=ORANGE, lw=2.4); bx.plot([1.2e-29, E], [LEVEL] * 2, color=BLUE, lw=2.4)
dot = lambda x, y, c: bx.plot([x], [y], 'o', ms=9, color=c, mec='white', mew=1.6, zorder=5)
dot(flat, rms, ORANGE); dot(cross, LEVEL, INK); dot(E, LEVEL, BLUE); dot(E, noise(E), ORANGE)
r = dict(color=INK, fontsize=12.5, ha='right', linespacing=1.25)
bx.text(9e-28, 1.2e12, "one voxel by itself: the noise\nis 630 million times the level", va='center', **t)
bx.text(2.2e-20, 14, "equal at a width of\n$6\\times10^{-20}$ m, which is\n130 million voxels", va='top', **r)
bx.text(4e-13, 1.5e3, "over an electron's length\nthe level is a million million\ntimes the noise", va='bottom', bbox=dict(fc='white', ec='none', pad=1.5), **r)
bx.text(1.6e-29, 60, "its level, 246", va='top', **t); bx.text(8e-24, 3e7, "its noise", va='center', **t)
fig.text(.025, .062, "Left: worked from the measured strengths and how they are known to grow, if nothing unknown takes part in between. Bands: how far the inputs, or the way of working it, may move\na line. That a wave without a self-push rings near 126 has been known since before the ripple was found. It fits any medium with a plain wave, not voxels in particular.\nRight: voxels $5\\times10^{-28}$ m apart, an example. With four ports they have to be finer, and one voxel's noise is then larger still. Averages with soft edges, in space and in time.\nThe noise does not stop the turning: every voxel gives its mean share of it. Beyond the ripple's own length, $1.6\\times10^{-18}$ m, the noise falls off faster.", fontsize=11.5, color=SOFT, va='center', linespacing=1.4)
fig.savefig(os.path.join(HERE, 'what_the_coat_is_made_of.png'), dpi=150)
print(flat, rms, cross)
