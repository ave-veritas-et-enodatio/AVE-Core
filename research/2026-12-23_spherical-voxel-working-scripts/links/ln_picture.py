"""The picture one_link_one_electron.png (section 9HD): a flux tube as a one-way lane for each half, two tubes linked once and drawn together, the smallest lines with a hand on the
four-port net, and what lines can take from an electron. Read from out/lane.json, out/trade_12_6_linked.json, out/trade_12_6_beside.json and out/count.json; only the views are chosen here.
Its words were corrected on 2026-12-25 after an independent check: a link counts only if its flux went through while the tubes were wide."""
import json, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
RIGHT, LEFT, INK, SOFT, LINE, FILL = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9', '#f1f1f1'
TUBE, TUBE2 = '#5b3fd0', '#a08df0'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 11.5})
fig = plt.figure(figsize=(14.4, 8.7), dpi=150, facecolor='white')
bg = fig.add_axes([0, 0, 1, 1]); bg.set_xlim(0, 14.4); bg.set_ylim(0, 8.7); bg.axis('off')
head = lambda x, y, t: bg.text(x, y, t, fontsize=13, fontweight='bold', color=INK, va='center')
soft = lambda x, y, t, **k: bg.text(x, y, t, **{**dict(fontsize=11.2, color=SOFT, va='top', linespacing=1.4), **k})


def strands(ax, curves, cols, lw, gap=5, knots=0):
    """Closed curves (n, 3), seen along -z, with the lower one broken at every crossing."""
    seg = [(c, i, p, q) for c, P in enumerate(curves) for i, (p, q) in enumerate(zip(P, np.roll(P, -1, 0)))]
    for c, i, p, q in seg:
        ax.plot([p[0], q[0]], [p[1], q[1]], color=cols[c], lw=lw, solid_capstyle='round', zorder=2)
    for a in range(len(seg)):
        for b in range(a):
            (c, i, p, q), (d, j, r, s) = seg[a], seg[b]
            if c == d and (i - j) % len(curves[c]) in (0, 1, len(curves[c]) - 1):
                continue
            M = np.array([q[:2] - p[:2], r[:2] - s[:2]]).T
            if abs(np.linalg.det(M)) < 1e-9:
                continue
            t, u = np.linalg.solve(M, r[:2] - p[:2])
            if 0 <= t < 1 and 0 <= u < 1:
                e, k, x = (c, i, t) if p[2] + t * (q[2] - p[2]) > r[2] + u * (s[2] - r[2]) else (d, j, u)
                P, n = curves[e], len(curves[e])
                fine = np.concatenate([np.linspace(P[m % n], P[(m + 1) % n], 40, endpoint=False) for m in range(k - 3, k + 4)])
                mid = 3 * 40 + int(x * 40)
                L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(fine[:, :2], axis=0), axis=1))])
                w = abs(L - L[mid]) < REACH[0]
                ax.plot(*fine[w][:, :2].T, color='white', lw=lw + gap, solid_capstyle='butt', zorder=3)
                w = abs(L - L[mid]) < REACH[0] * 1.35
                ax.plot(*fine[w][:, :2].T, color=cols[e], lw=lw, solid_capstyle='butt', zorder=4)
    if knots:
        for c, P in enumerate(curves):
            ax.plot(P[:, 0], P[:, 1], 'o', ms=knots, color='white', mec=cols[c], mew=1.6, zorder=5)
    ax.set_aspect('equal'); ax.axis('off')


def view(curves, seed):
    """Turn the curves so that no joint is seen close to another piece."""
    rng, best = np.random.default_rng(seed), (-1, None)
    for _ in range(1500):
        R = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        R[:, 0] *= np.sign(np.linalg.det(R))                   # a turn and no mirror
        far = 9.
        for c, P in enumerate(curves):
            for d, Q in enumerate(curves):
                p, a = P @ R, Q @ R
                b = np.roll(a, -1, 0)
                ab = (b - a)[:, :2]
                t = np.clip(((p[:, None, :2] - a[None, :, :2]) * ab).sum(-1) / np.maximum((ab**2).sum(-1), 1e-9), 0, 1)
                D = np.linalg.norm(p[:, None, :2] - a[None, :, :2] - t[..., None] * ab, axis=-1)
                if c == d:
                    i = np.arange(len(P)); D[i, i] = 9; D[i, i - 1] = 9
                far = min(far, D.min())
        if far > best[0]:
            best = (far, R)
    return [P @ best[1] for P in curves]


bg.text(.45, 8.27, 'Link two flux tubes while they are still wide, and one electron keeps a changed hand when they are gone', fontsize=15.2, fontweight='bold', color=INK, va='center')
XL = (.45, 5.15, 9.95)


def bare(ax):
    ax.tick_params(colors=SOFT, length=0)
    for k in ax.spines:
        ax.spines[k].set_visible(False)


# 1. the lane
head(XL[0], 7.72, '1.  A flux tube gives each half a one-way lane')
soft(XL[0], 7.47, 'One whole fluxoid, lowest wave of each hand: left along\nthe flux, right against it. All other waves run both ways.')
bg.add_patch(matplotlib.patches.FancyBboxPatch((.95, 5.98), 3.1, .62, boxstyle='round,pad=0,rounding_size=.31', fc='#e4defa', ec='none'))
for x0, x1, y, col, t in ((1.35, 2.05, 6.42, LEFT, 'left half'), (2.05, 1.35, 6.16, RIGHT, 'right half')):
    bg.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='-|>', color=col, lw=2.4, mutation_scale=15, shrinkA=0, shrinkB=0))
    bg.text(2.25, y, t, fontsize=11.2, color=INK, va='center')
bg.annotate('', (4.05, 5.78), (.95, 5.78), arrowprops=dict(arrowstyle='-|>', color=TUBE, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0))
bg.text(2.5, 5.62, 'flux', fontsize=10.8, color=SOFT, ha='center', va='center')
T = J('lane.json')['tube']
k, E = np.array(T['k']), T['right']
lane = np.array([min((e for e in r if e * q <= 0), key=abs) for q, r in zip(k, E)])
rest = np.array([min(abs(e) for e in r if e != l) for l, r in zip(lane, E)])
a1 = fig.add_axes([1.02 / 14.4, 3.2 / 8.7, 3.2 / 14.4, 2.1 / 8.7])
a1.fill_between(k, rest, .74, color=FILL, lw=0); a1.fill_between(k, -.74, -rest, color=FILL, lw=0)
a1.text(0, .55, 'all other waves', ha='center', va='center', color=SOFT, fontsize=10.5); a1.text(0, -.55, 'all other waves', ha='center', va='center', color=SOFT, fontsize=10.5)
a1.axhline(0, color=LINE, lw=1, zorder=1)
for sg, col in ((-1, LEFT), (1, RIGHT)):
    a1.plot(k, sg * lane, color=col, lw=2.2, zorder=3, solid_capstyle='round'); a1.plot(k[::2], sg * lane[::2], 'o', ms=6.5, color=col, mec='white', mew=1.2, zorder=4)
a1.set_xlim(-.62, .62); a1.set_ylim(-.74, .74); a1.set_xticks([-.5, 0, .5], ['\u22120.5', '0', '0.5']); a1.set_yticks([-.5, 0, .5], ['\u22120.5', '0', '0.5'])
a1.set_ylabel('energy of a wave, in hops', color=SOFT); bare(a1)
bg.text(1.02 + 1.6, 2.72, 'wave number along the tube, per voxel', color=SOFT, ha='center', va='center')

# 2. the trade
head(XL[1], 7.72, '2.  Link two tubes, then draw them thin')
soft(XL[1], 7.47, 'Each holds one whole fluxoid. Through single rings of the\nnet no electron sees them. Draw one thin first, while the\nother is still wide, and nothing stays.')
a = np.linspace(0, 2 * np.pi, 96, endpoint=False)
R1 = np.stack([np.cos(a), .4 * np.sin(a), np.sin(a)], 1)
R2 = np.stack([1.0 + .72 * np.cos(a) + .2 * np.sin(a), .9 * np.sin(a), -np.cos(a)], 1)
REACH = [.3]


def rings(ax, lw):
    """Ring 2 comes up through ring 1: over its front edge, under its back edge."""
    full = lambda P, w, col, z: ax.plot(*np.concatenate([P, P[:2]])[:, :2].T, color=col, lw=w, zorder=z, solid_capstyle='butt', solid_joinstyle='round')
    full(R2, lw, TUBE2, 2)
    back, front = np.arange(0, 49), np.arange(48, 97) % 96     # ring 1: back edge (y > 0) and front edge
    ax.plot(*R1[back][:, :2].T, color='white', lw=lw + 4, zorder=3, solid_capstyle='butt'); ax.plot(*R1[np.arange(-1, 50)][:, :2].T, color=TUBE, lw=lw, zorder=4, solid_capstyle='butt')
    ax.plot(*R1[front][:, :2].T, color=TUBE, lw=lw, zorder=2.5, solid_capstyle='butt')
    near = np.where((R2[:, 0] < 1.0) & (R2[:, 1] < .12))[0]
    ax.plot(*R2[near][:, :2].T, color='white', lw=lw + 4, zorder=5, solid_capstyle='butt'); ax.plot(*R2[near][:, :2].T, color=TUBE2, lw=lw, zorder=6, solid_capstyle='butt')
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.45, 2.2); ax.set_ylim(-1.3, 1.3)


for x, lw, t in ((5.55, 13, 'wide'), (6.95, 5, 'thinner'), (8.2, 1.5, 'through single rings')):
    rings(fig.add_axes([x / 14.4, 5.68 / 8.7, 1.4 / 14.4, 1.0 / 8.7]), lw)
    bg.text(x + .72, 5.56, t, fontsize=10.8, color=SOFT, ha='center', va='center')
D, B = J('trade_12_6_linked.json')['rows'], J('trade_12_6_beside.json')['rows']
a2 = fig.add_axes([5.72 / 14.4, 3.2 / 8.7, 3.6 / 14.4, 2.1 / 8.7])
for y in (0, .5, 1):
    a2.axhline(y, color=LINE, lw=.7, zorder=1)
for rows, col in ((B, TUBE2), (D, TUBE)):
    x, y = [r['flux'] for r in rows], [r['slow'] / 2 for r in rows]
    a2.plot(x, y, color=col, lw=2.2, zorder=3, solid_capstyle='round'); a2.plot(x, y, 'o', ms=6.5, color=col, mec='white', mew=1.2, zorder=4)
for x, y, col, t in ((.34, .72, TUBE, 'linked once'), (.6, .14, TUBE2, 'side by side')):
    a2.plot([x], [y], 's', ms=8, color=col); a2.text(x + .04, y, t, color=INK, fontsize=11.5, va='center')
a2.set_xlim(-.02, 1.03); a2.set_ylim(-.06, 1.1); a2.set_yticks([0, .5, 1]); a2.set_xticks([0, .25, .5, .75, 1], ['0', '\u00bc', '\u00bd', '\u00be', '1'])
a2.set_ylabel('electrons that changed hand', color=SOFT); bare(a2)
bg.text(5.72 + 1.8, 2.72, 'most flux through one ring, in fluxoids', color=SOFT, ha='center', va='center')

# 3. lines on our net
head(XL[2], 7.72, '3.  Our four-port net can count links')
soft(XL[2], 7.47, 'The smallest lines along the gaps\u2019 contacts:')
C = J('count.json')
T10, T16, T14 = np.array(C['smallest_handed']['places'], float), np.array(C['smallest_whole']['places'], float), [np.array(p, float) for p in C['smallest_linked']]
for y, cur, seed, h, t in ((5.62, [T10], 1, '10 contacts: a hand of \u2153', 'The electron\u2019s two halves\ncome back 120\u00b0 apart'),
                           (4.1, [T16], 2, '16 contacts: a hand of 1', 'The first that counts one\nalong every axis'),
                           (2.58, T14, 3, '14 and 14: one link', 'The first two that run\nthrough each other')):
    cur = view([P - np.concatenate(cur).mean(0) for P in cur], seed)
    ax = fig.add_axes([9.9 / 14.4, y / 8.7, 1.62 / 14.4, 1.42 / 8.7])
    REACH[0] = .55
    strands(ax, cur, [TUBE, TUBE2], 2.6, gap=5, knots=4.6)
    m = 1.08 * max(np.abs(P[:, :2]).max() for P in cur); ax.set_xlim(-m, m); ax.set_ylim(-m, m)
    bg.text(11.78, y + 1.0, h, fontsize=11.6, fontweight='bold', color=INK, va='center'); soft(11.78, y + .82, t, fontsize=11)

# 4. what lines can take
y0 = 2.14
head(.45, y0, '4.  What lines can take from an electron')
X = [.45, 2.6, 8.75]
R = [('its hand', 'Light\u2019s flux: one link, one electron, if linked while wide. Thin lines leave no trace', 'Measured: it sets how fast a neutral pion turns into light'),
     ('its tag', 'The same link: \u00bd on the electron\u2019s strand, \u2159 the other way on each quark strand', 'Nothing left over, but only for the whole family'),
     ('the electron itself', 'The coat\u2019s own lines: one link takes one wave from each of the four strands', 'Never seen. Held back by a factor of about 10\u00b9\u2076\u2070')]
bg.plot([.45, 13.95], [y0 - .25] * 2, color=LINE, lw=1)
for i, r in enumerate(R):
    y = y0 - .5 - .36 * i
    for j, (x_, c) in enumerate(zip(X, r)):
        bg.text(x_, y, c, fontsize=11.6, color=INK, va='center', fontweight='bold' if j == 0 else 'normal')
bg.text(.45, .3, 'Panels 1 and 2: cubic net of 12 voxels a side, without the electron\u2019s weight, with light\u2019s flux put in by hand, nothing stepped in time. That one link moves one electron is standard physics.', fontsize=10.3, color=SOFT, va='center')
fig.savefig(os.path.join(HERE, 'one_link_one_electron.png'))
