"""The picture two_halves_at_a_voxel.png: the electron's two weightless halves at one voxel with four ports.
The shares are read from out/ports.json (lines Q805); nothing is calculated here. A drawing, not to scale: the upper and the lower pair of
ports lie in two planes at right angles, and are laid flat. Its words were corrected on 2026-12-25 after an independent check: the shares are those along
an axis that parts the ports two and two."""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

P = json.load(open('out/ports.json'))['Q805_shares']
BLUE, ORANGE, INK, SOFT, LINE = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans'})

fig = plt.figure(figsize=(12.6, 6.75), dpi=150, facecolor='white')
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 12.6); ax.set_ylim(0.55, 7.3); ax.axis('off')
R, L = 0.62, 1.75                                              # voxel's radius, length of a drawn contact


def arrow(a, b, w, col, z):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=f'-|>,head_length={4 + 1.1 * w},head_width={2.4 + 0.75 * w}', lw=w, color=col, shrinkA=0, shrinkB=0,
                                 mutation_scale=1, zorder=z, joinstyle='miter', capstyle='butt'))


def voxel(cx, cy, d, col, up):
    main, less = 100 * d['in_by_pair_it_comes_from'] / 2, 100 * d['in_by_other_pair'] / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            n = np.array([sx * 0.79, sy * 0.613]); t = np.array([-n[1], n[0]]) * sx * sy
            c = np.array([cx, cy])
            for off in (0.0,):                                    # the contact itself, a faint tube
                ax.plot(*np.array([c + n * R, c + n * (R + L)]).T, color='#efefef', lw=38, solid_capstyle='butt', zorder=1)
            inward_main = (sy < 0) == up                           # the pair on the side the wave comes from
            a_in, a_out = (main, less) if inward_main else (less, main)
            s = 0.13
            pin = [c + n * (R + L - 0.12) + t * s, c + n * (R + 0.16) + t * s]
            pout = [c + n * (R + 0.10) - t * s, c + n * (R + L - 0.18) - t * s]
            arrow(*pin, a_in / 4.4, col, 3); arrow(*pout, a_out / 4.4, col, 3)
            big, where = (a_in, pin) if inward_main else (a_out, pout)
            small, wheres = (a_out, pout) if inward_main else (a_in, pin)
            side = 1 if inward_main else -1
            m = c + n * (R + 0.56 * L)
            ax.text(*(m + t * side * 0.52), f'{big:.0f}', ha='center', va='center', fontsize=15, color=INK, fontweight='bold', zorder=5)
            ax.text(*(m - t * side * 0.44), f'{small:.0f}', ha='center', va='center', fontsize=12, color=SOFT, zorder=5)
    ax.add_patch(Circle((cx, cy), R, facecolor='white', edgecolor=INK, lw=1.6, zorder=6))
    ax.annotate('', (cx, cy + 0.36), (cx, cy - 0.20), arrowprops=dict(arrowstyle='-|>', lw=1.8, color=INK), zorder=7)
    ax.text(cx, cy - 0.40, 'spin', ha='center', va='center', fontsize=11, color=INK, zorder=7)


ax.text(0.45, 6.94, 'An electron at one voxel: two weightless waves with the same spin, running opposite ways', fontsize=17.5, fontweight='bold', color=INK, va='center')
ax.text(0.45, 6.43, 'Drawn along an axis that parts the ports two and two. Each wave then comes in mostly by two ports and leaves mostly by the other two.\n'
        'Numbers: per cent of that wave\'s power at each port.', fontsize=12.5, color=SOFT, va='center', linespacing=1.35)
yc = 3.55
voxel(2.95, yc, P['right_running_up'], BLUE, True)
voxel(9.65, yc, P['left_running_down'], ORANGE, False)
for x, col, a, b in ((2.95, BLUE, 'Right-handed half', 'runs up, along its spin'), (9.65, ORANGE, 'Left-handed half', 'runs down, against its spin')):
    ax.plot([x - 1.42], [5.95], marker='s', ms=10, color=col)
    ax.text(x - 1.2, 5.95, a, fontsize=14.5, fontweight='bold', color=INK, va='center')
    ax.text(x - 1.2, 5.63, b, fontsize=12, color=SOFT, va='center')
# the turning
for y, a, b in ((3.86, 5.35, 7.25), (3.24, 7.25, 5.35)):
    ax.annotate('', (b, y), (a, y), arrowprops=dict(arrowstyle='-|>,head_length=0.7,head_width=0.32', lw=2.2, color=INK))
ax.text(6.3, 4.66, 'A small miss at the\nports turns each\ninto the other', ha='center', va='center', fontsize=12.5, color=INK, linespacing=1.35)
ax.text(6.3, 2.46, 'How often it does,\nabout $\\mathregular{10^{20}}$ times\na second, is the\nelectron\'s weight', ha='center', va='center', fontsize=12.5, color=INK, linespacing=1.35)
ax.plot([0.45, 12.15], [1.52, 1.52], color=LINE, lw=1)
ax.text(0.45, 1.06, 'What comes in is 100 per cent, and so is what goes out. In other directions the shares differ: along a port itself, three ports bring in a third each.\n'
        'Worked on paper for a voxel with four alike ports and a two-part wave at each. A drawing, not to scale: the two pairs of ports lie in planes at right angles.\n'
        'What does the turning is not shown, because it is not known here.',
        fontsize=10.5, color=SOFT, va='center', linespacing=1.5)
fig.savefig('two_halves_at_a_voxel.png')
print({k: (round(100 * P[k]['in_by_pair_it_comes_from'], 1), round(100 * P[k]['in_by_other_pair'], 1)) for k in ('right_running_up', 'left_running_down')})
