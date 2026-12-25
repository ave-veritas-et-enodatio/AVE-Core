"""The picture how_each_weight_answers.png (section 9HE): by how many per cent a weight changes when the vacuum's coat grows by one per cent, as measured and as it would be if the
coat also held the electron's two halves apart. Read from out/walls.json and out/paper.json; only the view is chosen here."""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
W, P = J('walls.json'), J('paper.json')
BLUE, ORANGE, AQUA, VIOLET, INK, SOFT, LINE, FILL = '#257de0', '#f47230', '#00b894', '#6a4ce2', '#191919', '#666666', '#d9d9d9', '#f1f1f1'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 13})
KIND = {'electron': 5.1099895e-4, 'muon': .1056584, 'tau': 1.77693, 'bottom': 4.183, 'top': 172.57}
fig = plt.figure(figsize=(11.2, 7.6), dpi=150, facecolor='white')
ax = fig.add_axes([.075, .165, .895, .655])
fig.text(.03, .955, "When the vacuum's coat ripples, the weights ripple along. How strongly?", fontsize=19, fontweight='bold', color=INK, va='center')
fig.text(.03, .905, "The coat is what turns a particle's left half into its right half. Its ripple is the Higgs particle.", fontsize=13.5, color=SOFT, va='center')
fig.text(.03, .867, "Per cent change of a weight for one per cent more coat", fontsize=13.5, color=INK, va='center')

ax.set_xscale('log'); ax.set_xlim(2.0e-4, 480); ax.set_ylim(-15.5, 15.5)
for s in ('top', 'right', 'left', 'bottom'):
    ax.spines[s].set_visible(False)
ax.set_yticks([-10, -5, 0, 5, 10]); ax.tick_params(axis='y', length=0, colors=SOFT, labelsize=13)
ax.grid(axis='y', color=LINE, lw=.8); ax.set_axisbelow(True)
NAME = {'electron': 'electron', 'muon': 'muon', 'tau': 'tau', 'bottom': 'bottom\nquark', 'top': 'top\nquark'}
ax.set_xticks([]); ax.minorticks_off()
for k in NAME:
    ax.text(KIND[k] * (.86 if k == 'tau' else 1.1 if k == 'bottom' else 1), -16.1, NAME[k], ha='center', va='top', fontsize=14, color=INK, linespacing=1.15)

# the electron's column: nothing measured
ax.axvspan(3.0e-4, 1.12e-3, color=FILL, zorder=0, lw=0)
ax.text(3.3e-4, 11.6, "not\nmeasured:\n−240 to\n+240", ha='left', va='top', fontsize=12.5, color=INK, linespacing=1.3)

ax.plot([3.0e-4, 300], [1, 1], color=BLUE, lw=3, zorder=2, solid_capstyle='round')
kinds = ['electron', 'muon', 'tau', 'bottom']
for name, col in (('layer', ORANGE), ('depths', VIOLET), ('sides', AQUA)):
    x = [KIND[k] for k in kinds] + [174.1]
    y = [W['kinds'][k][name]['gain if the coat makes it'] for k in kinds] + [1.]
    ax.plot(x, y, color=col, lw=2, zorder=2)
    ax.plot(x[:-1], y[:-1], 'o', ms=9, mfc='white', mec=col, mew=2.2, zorder=3)
for k, g in P['gains'].items():
    ax.errorbar([KIND[k]], [g['gain']], yerr=[g['with all links free']], fmt='o', ms=10.5, color=INK, ecolor=INK, elinewidth=2, capsize=0, mec='white', mew=1.6, zorder=6)
    if k != 'top':                                           # a rate gives the size only; for the top quark the other sign is ruled out against the W's
        ax.plot([KIND[k]], [-g['gain']], 'o', ms=10.5, mfc='#a3a3a3', mec='white', mew=1.6, zorder=6)

ax.text(1.35e-3, 1.75, "measured, and also what follows if the coat only turns the halves", color=INK, fontsize=13, fontweight='bold', ha='left', va='bottom', zorder=5)
ax.text(.0125, -2.35, "the same size the other way,\nwhich the rates do not rule out", color=INK, fontsize=12.5, ha='center', va='center', linespacing=1.3)
ax.text(.0165, 12.2, "if the coat also set how steeply the store\nchanges from one side to the other", color=INK, fontsize=12.5, ha='left', va='center', linespacing=1.3)
ax.text(.0012, -7.0, "if the coat also\nset how fast a wave\ndies out in the layer", color=INK, fontsize=12.5, ha='left', va='center', linespacing=1.3, bbox=dict(fc='white', ec='none', pad=1.), zorder=1)
ax.text(.85, -12.9, "if the coat also set how far the stores\nof the two halves differ (two depths)", color=INK, fontsize=12.5, ha='left', va='center', linespacing=1.3)
fig.text(.03, .038, "Black: measured, as a size and taken as upward. The uncertainty is 12 per cent, 25 for the muon, and mostly smaller than the dot.\nRings: worked on this branch's three pictures of what holds the halves apart.", fontsize=12, color=SOFT, va='center', linespacing=1.4)
fig.savefig(os.path.join(HERE, 'how_each_weight_answers.png'), dpi=150)
