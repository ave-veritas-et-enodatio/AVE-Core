"""The picture hidden_or_never_made.png (section 9HC): the lowest level at the seam against the grip of the supply, one round of the weak push with the label on the voxel
and with the label spread, and the three ways that are left. Levels are read from out/seam_8_*.json, out/spread_12.json and ../grip/out/twist_12.json; nothing is calculated here."""
import collections, json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda *p: json.load(open(os.path.join(HERE, *p)))
RIGHT, LEFT, INK, SOFT, LINE, FILL = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9', '#f1f1f1'
RAMP = {'step': '#3b2591', '0.9': '#6a4ce2', '0.2': '#a08df0'}
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 11.5})
fig = plt.figure(figsize=(14.4, 8.1), dpi=150, facecolor='white')
bg = fig.add_axes([0, 0, 1, 1]); bg.set_xlim(0, 14.4); bg.set_ylim(0, 8.1); bg.axis('off')
bg.text(.45, 7.68, 'What hides the electron\u2019s twins? Not the supply that gives it its weight. A spread label makes none only while the push is smooth', fontsize=15.2, fontweight='bold', color=INK, va='center')

# 1. the seam
bg.text(.45, 7.13, '1.  Hiding them with the supply, one quaternion a voxel', fontsize=13, fontweight='bold', color=INK, va='center')
bg.text(.45, 6.82, 'The twins sit at the seam where the label ends, as heavy as its lowest level.\nOut of step that level stays at nought, however strong the grip.', fontsize=11.2, color=SOFT, va='top', linespacing=1.4)
ax = fig.add_axes([.065, .475, .355, .295])
for kind in ('step', '0.9', '0.2'):
    by = collections.OrderedDict()
    for r in J('out', f'seam_8_{kind}.json')['rows'] + (J('out', 'seam_8_0.json')['rows'] if kind == '0.2' else []):
        by.setdefault(r['grip'], []).append(abs(r['levels'][0]))
    x = np.array(list(by)); lo, hi, md = (np.array([f(v) for v in by.values()]) for f in (min, max, np.median))
    if kind != 'step':
        ax.fill_between(x, lo, hi, color=RAMP[kind], alpha=.22, lw=0, zorder=2)
    ax.plot(x, md, color=RAMP[kind], lw=2.2, zorder=3, solid_capstyle='round')
    ax.plot(x, md, 'o', ms=6.5, color=RAMP[kind], mec='white', mew=1.2, zorder=4)
ax.set_xscale('log', base=2); ax.set_xticks([.25, .5, 1, 2, 4, 8], ['\u00bc', '\u00bd', '1', '2', '4', '8']); ax.minorticks_off()
ax.set_xlim(.23, 8.8); ax.set_ylim(-.03, 1.09); ax.set_yticks([0, .25, .5, .75, 1])
ax.set_xlabel('grip of the supply, in hops', color=SOFT); ax.set_ylabel('lowest level at the seam, in hops', color=SOFT)
for y in (0, .25, .5, .75, 1):
    ax.axhline(y, color=LINE, lw=.7, zorder=1)
for x, y, kind, t in ((2.05, .97, 'step', 'supply in step'), (1.12, .285, '0.9', 'neighbors agree by 0.9'), (1.12, .085, '0.2', 'by 0.2, or not at all')):
    ax.plot([x], [y], 's', ms=8, color=RAMP[kind], zorder=5); ax.text(x * 1.11, y, t, color=INK, fontsize=11.5, va='center')

# 2. the round
bg.text(6.75, 7.13, '2.  Not making them: one full round of the weak push', fontsize=13, fontweight='bold', color=INK, va='center')
bg.text(6.75, 6.82, 'Two left-handed waves go down in both. With the label on the voxel two twins come up.\nSpread, none does in a push as smooth as this. Rough turns spoil that. (Net of 12 voxels a side.)', fontsize=11.2, color=SOFT, va='top', linespacing=1.4)
T, D = J('..', 'grip', 'out', 'twist_12.json'), J('out', 'spread_12.json')
def frame(ax, top, bot, lam, title):
    ax.fill_between(lam, top, .56, color=FILL, lw=0); ax.fill_between(lam, -.56, bot, color=FILL, lw=0)
    ax.text(.5, .49, 'all other waves', ha='center', va='center', color=SOFT, fontsize=10.5); ax.text(.5, -.49, 'all other waves', ha='center', va='center', color=SOFT, fontsize=10.5)
    ax.axhline(0, color=LINE, lw=1, zorder=1)
    ax.set_xlim(0, 1); ax.set_ylim(-.56, .56); ax.set_xticks([0, .5, 1], ['at rest', 'half way', 'once round'])
    ax.get_xticklabels()[0].set_ha('left'); ax.get_xticklabels()[2].set_ha('right')
    ax.set_title(title, fontsize=11.8, color=INK, fontweight='bold', pad=6)
def draw(ax, lam, y, col):
    ax.plot(lam, y, color=col, lw=2.2, zorder=3, solid_capstyle='round'); ax.plot(lam[1:-1], y[1:-1], 'o', ms=6.5, color=col, mec='white', mew=1.2, zorder=4)
a1, a2 = fig.add_axes([.505, .475, .215, .275]), fig.add_axes([.765, .475, .215, .275])
lam = np.array(T['lam']); rows = T['kinds']['other way about']; rest = abs(rows[0][0][0])
near = [sorted(r, key=lambda q: abs(q[0]))[:4] for r in rows]
hand = {}
for name, s in (('left', -1), ('right', 1)):
    v = [np.mean([e for e, h in r if h * s > .5]) if 0 < l < 1 and l != .5 else (0. if l == .5 else None) for l, r in zip(lam, near)]
    f = np.sign(v[1]); v[0], v[-1] = f * rest, -f * rest
    hand[name] = np.array(v)
assert hand['left'][0] > 0 > hand['right'][0]
top = np.array([min(abs(e) for e, h in r if abs(e) > max(abs(q[0]) for q in n) + 1e-6) if 0 < l < 1 else rest for l, r, n in zip(lam, rows, near)])
frame(a1, top, -top, lam, 'label on the voxel')
draw(a1, lam, hand['left'], LEFT); draw(a1, lam, hand['right'], RIGHT)
lam = np.array(D['lam']); cross, top, bot = [], [], []
for i, (l, r) in enumerate(zip(lam, D['spread'])):
    e = sorted((x[0] for x in r[0]), key=abs)
    if 0 < i < len(lam) - 1:                                   # the pair on its way: always nearest the middle, two levels that coincide, both left-handed
        c = e[:2]
        assert abs(c[0] - c[1]) < 1e-6 and all(x[1] < -.5 for x in r[0] if abs(x[0] - c[0]) < 1e-6)
        cross.append(c[0]); e = [x for x in e if abs(x - c[0]) > 1e-6]
    else:
        cross.append(min(x for x in e if x > 0) if i == 0 else max(x for x in e if x < 0))
    top.append(min(x for x in e if x > 0)); bot.append(max(x for x in e if x < 0))
frame(a2, top, bot, lam, 'label spread')
a2.plot(lam[:-1], cross[:-1], color=LEFT, lw=2.2, zorder=3, solid_capstyle='round'); a2.plot(lam[1:-1], cross[1:-1], 'o', ms=6.5, color=LEFT, mec='white', mew=1.2, zorder=4)   # at the end the pair is lost among the others
a1.set_yticks([-.4, -.2, 0, .2, .4]); a2.set_yticks([-.4, -.2, 0, .2, .4], [''] * 5)
a1.set_ylabel('energy of a wave, in hops', color=SOFT)
for a, x, y, col, t in ((a1, .3, .33, LEFT, 'left-handed'), (a1, .28, -.33, RIGHT, 'right-handed twin'), (a2, .3, .33, LEFT, 'left-handed')):
    a.plot([x], [y], 's', ms=8, color=col); a.text(x + .045, y, t, color=INK, fontsize=11.5, va='center')
for a in (ax, a1, a2):
    a.tick_params(colors=SOFT, length=0)
    for k in a.spines:
        a.spines[k].set_visible(False)

# 3. the ways that are left
y0 = 2.98
bg.text(.45, y0, '3.  Three ways are left, and all of them ask for partners beside electron and neutrino: in nature, three strands of quarks', fontsize=13, fontweight='bold', color=INK, va='center')
X = [.45, 4.85, 9.35]
for x, h in zip(X, ('way', 'what becomes of the twins', 'where it stands')):
    bg.text(x, y0 - .36, h, fontsize=11, color=SOFT, va='center')
bg.plot([.45, 13.95], [y0 - .54] * 2, color=LINE, lw=1)
R = [('Hide them: one wave of each of four strands\nends in one voxel', 'They are bound at the voxel\u2019s level', 'Open. Tried since 1986. Nobody has shown it\nin three dimensions'),
     ('Keep the push away from them, on the far side\nof a coat', 'They stay weightless, and the weak push\ndoes not reach them', 'Published in November 2026, tested with the push\nheld still. The inside of the coat has to answer at once'),
     ('Do not make them: a label read off several voxels\nand not off one, and kept exactly', 'There are none, as long as something\nkeeps the label', 'Published in January 2026 for pushes of light\u2019s kind.\nOne step in three dimensions is a conjecture')]
for i, r in enumerate(R):
    y = y0 - .86 - .6 * i
    if i == 2:
        bg.fill_between([.33, 14.07], y - .285, y + .285, color=FILL, lw=0)
    for j, (x, c) in enumerate(zip(X, r)):
        bg.text(x, y, c, fontsize=11.6, color=INK, va='center', linespacing=1.3, fontweight='bold' if j == 0 else 'normal')
bg.text(.45, .34, 'Panels 1 and 2 are worked on cubic nets, with the quaternions standing still. Panel 3 is published work, read and not repeated here. The band in panel 1: three draws. Wording corrected on 2026-12-25.', fontsize=10.3, color=SOFT, va='center')
fig.savefig(os.path.join(HERE, 'hidden_or_never_made.png'))
