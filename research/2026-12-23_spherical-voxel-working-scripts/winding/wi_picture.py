"""The picture: a flat cut through a foam of 48 voxels, before and after the flicker has pulled. Every voxel was free to choose how its plus and its minus level
wind (wi_free.py both foam 0, tie 1, level 4). The field of a cell shows its plus level, the disc in it its minus level. Writes the_noise_winds_every_voxel.png."""
import json, os, sys
import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from wi_net import HERE

SEED = 0
d = json.load(open(os.path.join(HERE, 'out', f'free_both_foam_{SEED}.json')))['for the picture']
sys.argv = ['wi_foam.py', str(SEED)]
from wi_foam import N, p

INK, SOFT, SURFACE = '#191919', '#666666', '#ffffff'
ways = LinearSegmentedColormap.from_list('ways', ['#1b64be', '#519ced', '#b6d5f8', '#efefef', '#f7bcbc', '#ec6a6b', '#c22f30'])
M, HEIGHT, WALL = 1100, .35, .0045                                      # dots a side, where the box is cut, half the thickness of a wall in sides of the box
im = np.array([(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)])
every = (p[None] + im[:, None]).reshape(-1, 3)
x = (np.arange(M) + .5) / M
dots = np.stack([*np.meshgrid(x, x), np.full((M, M), HEIGHT)], -1).reshape(-1, 3)
far, near = cKDTree(every).query(dots, k=3)
gap = np.min([(far[:, k] ** 2 - far[:, 0] ** 2) / 2 / np.linalg.norm(every[near[:, k]] - every[near[:, 0]], axis=1) for k in (1, 2)], 0).reshape(M, M)
cell = near[:, 0].reshape(M, M)
discs = []
for c in np.unique(cell):
    room = distance_transform_edt(np.pad(cell == c, 1))[1:-1, 1:-1]
    at = np.unravel_index(np.argmax(room), room.shape)
    if room[at] / M > .035:
        discs.append((c % N, x[at[1]], x[at[0]], .5 * room[at] / M))
shade = np.clip((gap - WALL) * M + .5, 0, 1)[..., None]                 # white walls with soft edges

TALL = 7.05
fig = plt.figure(figsize=(12, TALL), facecolor=SURFACE)
fig.text(.045, .95, 'Left to itself, the noise winds every voxel the same way, minus as the mirror image of plus', fontsize=15.5, color=INK, weight='bold', va='center')
fig.text(.045, .902, "A cut through a foam of 48 voxels. Each may wind its plus and its minus level as it likes. Only the vacuum's own noise pulls.", fontsize=12, color=SOFT, va='center')
for k, (when, head, line) in enumerate((('at the start', 'Start: every voxel by lot', 'No common way.'),
                                        ('at rest', 'At rest: one way all through', 'In all 48, plus one way and minus the other.'))):
    hand = np.array(d[when])
    ax = fig.add_axes([.045 + .4 * k, .185, .37, .37 * 12 / TALL])
    ax.imshow(ways(hand[cell % N, 0] / 2 + .5)[..., :3] * shade + 1 - shade, extent=(0, 1, 0, 1), origin='lower', interpolation='antialiased')
    for c, a, b, r in discs:
        ax.add_patch(plt.Circle((a, b), r + .006, color=SURFACE, lw=0))
        ax.add_patch(plt.Circle((a, b), r, color=ways(hand[c, 1] / 2 + .5), lw=0))
    ax.set(xlim=(0, 1), ylim=(0, 1), xticks=[], yticks=[])
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(.045 + .4 * k, .828, head, fontsize=13, color=INK, weight='bold', va='bottom')
    fig.text(.045 + .4 * k, .165, line, fontsize=12, color=INK, va='top')
# the key
left = .845
fig.text(left, .828, 'How to read it', fontsize=12, color=INK, weight='bold', va='bottom')
ax = fig.add_axes([left, .62, .11, .11 * 12 / TALL])
ax.add_patch(plt.Polygon([(.5 + .48 * np.cos(t), .5 + .48 * np.sin(t)) for t in np.radians(np.arange(30, 390, 60))], color=ways(.03), lw=0))
ax.add_patch(plt.Circle((.5, .5), .235, color=SURFACE, lw=0))
ax.add_patch(plt.Circle((.5, .5), .205, color=ways(.93), lw=0))
ax.set(xlim=(0, 1), ylim=(0, 1))
ax.axis('off')
fig.text(left, .6, 'field: its plus level\ndisc: its minus level', fontsize=11, color=SOFT, va='top', linespacing=1.4)
ax = fig.add_axes([left, .235, .022, .23])
ax.imshow(ways(np.linspace(0, 1, 256))[:, None, :3], extent=(0, 1, -1, 1), origin='lower', aspect='auto')
ax.axis('off')
for y, s in ((.465, 'fully one way'), (.35, 'not wound'), (.235, 'fully the other way')):
    fig.text(left + .03, y, s, fontsize=11, color=SOFT, va='center')
fig.text(.045, .06, 'On paper, not checked by anyone else. Put in: all ports of a voxel are alike, and waves take their half turn the same way round at every wall.\n'
         'If every port may choose for itself, the common way is mostly lost. On evenly stacked voxels nothing winds by itself. (Tie 1, level 4; the box repeats.)', fontsize=10, color=SOFT, va='center', linespacing=1.5)
fig.savefig(os.path.join(HERE, 'the_noise_winds_every_voxel.png'), dpi=160, facecolor=SURFACE)
