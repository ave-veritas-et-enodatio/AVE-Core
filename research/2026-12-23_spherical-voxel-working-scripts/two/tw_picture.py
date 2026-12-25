"""The picture two_electrons_at_once.png (section 9HH). Left: six measured pairs against the most that lists of answers allow. Middle: how far a pair is linked that light lifts out of the net's vacuum.
Right: how far two ways round a ring agree, which is whether the voxels keep a mark of an electron that has passed. Read from out/*.json; only the view is chosen here."""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, 'out', n + '.json')))
A, L, S, F, G = J('arrow'), J('light'), J('seats'), J('joint'), J('lanes')
BLUE, ORANGE, INK, SOFT, LINE = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 12.5, 'axes.unicode_minus': False})
fig = plt.figure(figsize=(13.6, 7.3), dpi=150, facecolor='white')
fig.text(.025, .955, "Two electrons at once", fontsize=19, fontweight='bold', color=INK, va='center')
fig.text(.025, .911, "Two that were together can answer as one, however far apart they are read. The vacuum keeps no list of their answers, and no mark of which way they went.", fontsize=13, color=SOFT, va='center')
t = dict(color=INK, fontsize=12.5, linespacing=1.28)


def plain(ax):
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
    ax.tick_params(length=0, colors=SOFT, labelsize=12); ax.minorticks_off(); ax.set_axisbelow(True)


def head(x, title, below):
    fig.text(x, .842, title, fontsize=14.5, fontweight='bold', color=INK, va='center')
    fig.text(x, .787, below, fontsize=12.5, color=INK, va='center', linespacing=1.28)


# left: six tests
ax = fig.add_axes([.205, .185, .215, .525]); plain(ax)
head(.025, "Better than any list allows", "How well two answer together, in six tests. If each carried a list\nof its answers, they could not pass 2")
rows = [("electron spins in diamond", "electron spins, 1.3 km apart"), ("superconducting circuits", "coils, junctions and\ncapacitors, 30 m apart"), ("light, by satellite", "light, 1,200 km apart"),
        ("two electrons in silicon", "two electrons, 60 nm apart"), ("vibrating silicon beams", "two vibrating silicon beams"), ("light, in the laboratory", "light, in one laboratory")]
ax.set_xlim(1.9, 2.95); ax.set_ylim(-.6, 5.75); ax.set_yticks([]); ax.set_xticks([2, 2.4, 2.8]); ax.set_xticklabels(['2', '2.4', '2.8'])
for x in (2, 2 * math.sqrt(2)): ax.plot([x, x], [-.6, 5.45], color=SOFT, lw=1.2, zorder=1)
for i, (key, name) in enumerate(rows):
    r, y = A['tests'][key], 5 - i
    ax.plot([r['S'] - r['error'], r['S'] + r['error']], [y, y], color=BLUE, lw=2, zorder=2, solid_capstyle='butt')
    ax.plot([r['S']], [y], 'o', ms=9, color=BLUE if r['out of reach'] else 'white', mec='white' if r['out of reach'] else BLUE, mew=1.6 if r['out of reach'] else 2, zorder=3)
    ax.text(1.86, y, name, va='center', ha='right', **t)
ax.text(2, 5.52, "lists", va='bottom', ha='center', color=SOFT, fontsize=11.5); ax.text(2 * math.sqrt(2), 5.52, "quantum rule", va='bottom', ha='center', color=SOFT, fontsize=11.5)
fig.text(.025, .118, "Full dots: read before light could cross from one to the other.\nOpen dots: they could have reached each other.", fontsize=11.5, color=SOFT, ha='left', va='center', linespacing=1.28)

# middle: pairs that light lifts out of the vacuum
bx = fig.add_axes([.5, .185, .19, .525]); plain(bx)
head(.47, "Light makes linked pairs", "How far linked, from 0 to 1, against\nhow fast the two fly apart")
W, P = L['light that swings'], L['light that turns round, long waves']
table = [r for r in P['table'] if r['angle'] == 90]; v = np.linspace(0, .985, 200)
bx.set_xlim(0, 1); bx.set_ylim(0, 1.12); bx.set_xticks([0, .5, 1]); bx.set_xticklabels(['0', '0.5', '1']); bx.set_yticks([0, .5, 1]); bx.set_yticklabels(['0', '0.5', '1']); bx.grid(axis='y', color=LINE, lw=.8)
assert abs(W['least linked'] - 1) < 1e-12 and max(abs(r['how far linked'] - r['speed'] ** 2 / (2 - r['speed'] ** 2)) for r in table) < 1e-3
bx.plot([0, 1], [1, 1], color=BLUE, lw=2.4, zorder=3); bx.plot(v, v ** 2 / (2 - v ** 2), color=ORANGE, lw=2.4, zorder=3)
bx.text(.02, 1.03, "light that swings: fully, always", va='bottom', ha='left', **t)
bx.text(.05, .52, "light that turns\nround: the faster,\nthe more", va='center', ha='left', bbox=dict(fc='white', ec='none', pad=1.2), **t)
fig.text(.5 + .19 / 2, .118, "speed over light's, at right\nangles to the light", fontsize=11.5, color=SOFT, ha='center', va='center', linespacing=1.28)

# right: the mark an electron leaves
cx = fig.add_axes([.735, .185, .235, .525]); plain(cx)
head(.735, "The vacuum keeps no mark", "How far two ways round a ring agree. At 0\none could read which way an electron went")
bars = [(S['block of 16 voxels']['all sit alike'], "voxels that all sit alike"), (G['average over all rings'], "voxels that each sit their own way, at best"), (F['least agreement of two ways round'], "the state that all voxels share")]
cx.set_xlim(0, 1.06); cx.set_ylim(-.45, 2.85); cx.set_yticks([]); cx.set_xticks([0, .5, 1]); cx.set_xticklabels(['0', '0.5', '1']); cx.grid(axis='x', color=LINE, lw=.8)
for i, (value, name) in enumerate(bars):
    y = 2 - i
    cx.barh([y], [value], height=.32, color=BLUE if i == 2 else ORANGE, zorder=3)
    cx.text(.012, y + .25, name, va='bottom', ha='left', bbox=dict(fc='white', ec='none', pad=1.2), **t)
    cx.text(value + .02, y, ("%.2f" % value) if i < 2 else "", va='center', ha='left', fontweight='bold', bbox=dict(fc='white', ec='none', pad=1.2), **t)
cx.text(.98, 0, "1", va='center', ha='right', color='white', fontsize=12.5, fontweight='bold', zorder=4)

fig.text(.025, .045, "Left: published measurements, with one standard error. Middle and right: worked on paper for the four-port net of section 9CH. Light here is a push that is alike everywhere;\none flash by itself cannot lift a pair in an empty vacuum.", fontsize=11.5, color=SOFT, va='center', linespacing=1.28)
fig.savefig(os.path.join(HERE, 'two_electrons_at_once.png'), dpi=150)
print([round(b[0], 4) for b in bars], len(table))
