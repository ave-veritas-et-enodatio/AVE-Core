"""The two pictures of this step.
sealed-vapor.png       what a tiny new voxel at a corner costs by its width, under a film of liquid whose vapor comes and goes, and under the same film with the vapor shut in
three-simple-laws.png  Kelvin's foam pressed flat or drawn out along the corner line of its cube, under three laws, each foam at its best size
usage: wl_picture.py data   writes out/wl_picture.txt and out/wl_picture_vapor.txt (about a minute);   wl_picture.py draw"""
import sys

if sys.argv[1] == 'data':
    from wl_bubble import *
    hump = (1.5, 1.54, 1.565, 1.578, 1.584, 1.5872, 1.591, 1.597, 1.61, 1.64, 1.68)            # past stacked cubes, where the noise has a narrow hump
    fs = sorted(set(np.round(np.r_[np.geomspace(.05, 1.45, 34), hump, np.geomspace(1.75, 20, 26), 1.], 4))); out = []; soap = lambda F, phi, x: (NW * (3 * x ** 3 - 4 * F.A.sum() / A1 * x * x) + phi / x) / x ** 3
    say(out, '# f, noise at one room, cost for each room at the best size, beats: soap film whose walls push (3, -4, 0, 0), sticky wall (12, 6), springy wall k = 10, favorite room 10 N'); xs = np.geomspace(.25, 120, 4000)
    for f in fs:
        X, L = hd.abc(f); L = L @ (np.eye(3) + 1e-5 * wr.HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3); F = hd.Foam(X, np.zeros(1), L, rng=(3, 3, 4)); phi = F.lightw(hd.grid(6, L), tol=1e-8)
        say(out, '%.4f %9.4f %10.4f %10.4f %10.4f %10.4f' % (f, phi, soap(F, phi, xs).min(), *[best(LAW[k], F, phi)[1] for k in ('grip126', 'spring10', 'room10')]))
    keep(out, 'wl_picture.txt'); out = []
    say(out, '# width of the new voxel, noise, cost in beats with the film\'s pull a = 1: vapor comes and goes, vapor shut in at one temperature. The lower of two states of the lines round the tiny voxel: loose, stiff')
    X, L = hd.bcc(2); F0 = hd.Foam(X, np.zeros(16), L); y = F0.y[np.argmin(np.linalg.norm(F0.y - L.sum(0) / 2, axis=1))]; R2 = min(((F0.P - y) ** 2).sum(1)); ks = hd.grid(2, L); n0 = noise(F0, ks, tol=1e-9)[0]; laws = (Free(1.), Bubble(1.))
    for t in (1e-6, 2e-5, 1e-4, 2.5e-4, 5e-4, .001, .002, .003, .0045, .006, .008, .01, .0125, .015, .018, .0213, .0222, .0224, .023, .025, .0275, .03, .034, .04, .047, .055, .065, .075, .087, .1, .115, .13, .145, .16, .175, .19, .205, .22, .235, .25, .265, .28, .295, .306):
        F = hd.Foam(np.vstack([X, y]), np.r_[np.zeros(16), -R2 + t], L); tiny = np.array([((F.i[c] == 16) | (F.j[c] == 16)).any() for c in F.tc])
        e = min(noise(F, ks, tol=1e-9, it=3000, z0=z)[0] for z in ((np.where(tiny, hd.CAP, 0.),) if t < .015 else (None, np.where(tiny, hd.CAP, 0.)) if t < .03 else (None,))) - n0; say(out, '%.6f %+9.4f %+10.4f %+10.4f' % (F.V[-1] ** (1 / 3), e, *[e + b.cost(F) - b.cost(F0) for b in laws]))
    keep(out, 'wl_picture_vapor.txt')
else:
    import os
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    HERE = os.path.dirname(os.path.abspath(__file__)); kJ = .903293; ink, soft, grid, base = '#191919', '#666666', '#e7e7e7', '#c2c2c2'; plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12.5})
    blue, orange, green = '#257de0', '#f47230', '#00b894'
    def bare(ax):
        ax.tick_params(length=0, colors=soft, pad=7)
        for s in ax.spines.values(): s.set_visible(False)

    # ---- a tiny new voxel, vapor free and shut in
    D = np.loadtxt(os.path.join(HERE, 'out', 'wl_picture_vapor.txt')); w = 100 * np.r_[0, D[:, 0]]; free = np.r_[-5 / 3 * 11.6494, D[:, 2]] * kJ; shut = D[:, 3] * kJ
    fig, ax = plt.subplots(figsize=(10.4, 6.4), dpi=170); fig.subplots_adjust(left=.085, right=.97, top=.80, bottom=.175)
    for y in range(-20, 61, 20):
        if y: ax.axhline(y, color=grid, lw=1, zorder=1)
    ax.axhline(0, color=base, lw=1.5, zorder=1); ax.plot(w, free, color=orange, lw=2.6, solid_joinstyle='round', zorder=3); ax.plot(w[1:], shut, color=blue, lw=2.6, solid_joinstyle='round', zorder=3); ax.plot([0], [free[0]], 'o', ms=9, color=orange, mec='white', mew=2, zorder=5, clip_on=False)
    ax.text(5.6, 51.5, 'Vapor sealed in', color=ink, fontweight='bold', va='center'); ax.text(5.6, 46.6, 'a tiny voxel always costs energy, without limit as it shrinks to nothing', color=soft, fontsize=11.5, va='center'); ax.plot([4.2, 5.3], [51.5, 51.5], color=blue, lw=3, solid_capstyle='round')
    ax.text(5.6, -11.2, 'Vapor free to turn back into liquid', color=ink, fontweight='bold', va='center'); ax.text(5.6, -15.8, 'tiny voxels give energy back, so ever more of them form', color=soft, fontsize=11.5, va='center'); ax.plot([4.2, 5.3], [-11.2, -11.2], color=orange, lw=3, solid_capstyle='round')
    ax.set_xlim(0, 30.5); ax.set_ylim(-22, 64); ax.set_xticks(range(0, 31, 5)); ax.set_xticklabels(['0', '5%', '10%', '15%', '20%', '25%', '30%']); ax.set_yticks(range(-20, 61, 20)); ax.set_yticklabels(['\u221220', '0', '+20', '+40', '+60']); bare(ax)
    ax.set_xlabel('Width of the new voxel, as a share of a full one', color=soft, labelpad=11); ax.set_ylabel('kJ to add it', color=soft, labelpad=6)
    fig.text(.022, .935, 'A liquid film keeps its voxels only if their vapor is sealed in', color=ink, fontsize=16.5, fontweight='bold')
    fig.text(.022, .872, "What one tiny extra voxel costs. The same film in both cases, light's own noise included, the neighbors held still.", color=soft, fontsize=11.8)
    fig.text(.022, .022, 'Joules for voxels 3.5 \u00d7 10\u207b\u00b2\u2079 m wide, the widest still allowed; narrower voxels cost more in proportion. The film pulls with 10.5 kJ a voxel, a choice.', color=soft, fontsize=9.6)
    plt.savefig(os.path.join(HERE, 'out', 'sealed-vapor.png'), facecolor='white'); plt.close()

    # ---- pressed flat or drawn long under three laws
    D = np.loadtxt(os.path.join(HERE, 'out', 'wl_picture.txt')); f = D[:, 0]; fig, ax = plt.subplots(figsize=(10.4, 6.8), dpi=170); fig.subplots_adjust(left=.082, right=.785, top=.825, bottom=.165); lo, hi = -42, 62
    for y in range(-40, 61, 20):
        if y: ax.axhline(y, color=grid, lw=1, zorder=1)
    ax.axhline(0, color=base, lw=1.5, zorder=1)
    for col, c in ((3, orange), (2, green), (5, blue)): ax.plot(f, np.clip(D[:, col] * kJ, lo - 60, hi + 60), color=c, lw=2.5, solid_joinstyle='round', solid_capstyle='round', zorder=3)
    ax.plot([1], [0], 'o', ms=9, color=ink, mec='white', mew=2, zorder=5)
    ax.text(1, -9, 'at rest: all three\nset to zero here', color=ink, ha='center', va='top', fontsize=11, linespacing=1.3); ax.plot([1, 1], [-3.2, -8.2], color=soft, lw=1, zorder=2)
    ax.annotate('narrow hump:\nstacked cubes', (1.57, 27), (1.36, 36), color=soft, fontsize=11, ha='right', va='bottom', linespacing=1.3, arrowprops=dict(arrowstyle='-', color=soft, lw=1, shrinkA=2, shrinkB=2))
    ax.annotate('a second resting\nshape, 12 walls', (2.52, -1.6), (2.2, 15), color=soft, fontsize=11, ha='left', va='bottom', linespacing=1.3, arrowprops=dict(arrowstyle='-', color=soft, lw=1, shrinkA=2, shrinkB=3))
    ax.set_xscale('log'); ax.set_xlim(.05, 20); ax.set_ylim(lo, hi); ax.set_xticks([.05, .1, .2, .5, 1, 2, 5, 10, 20]); ax.set_xticklabels(['1/20', '1/10', '1/5', '1/2', '1', '2', '5', '10', '20']); ax.minorticks_off(); ax.set_yticks(range(-40, 61, 20)); ax.set_yticklabels(['\u221240', '\u221220', '0', '+20', '+40', '+60']); bare(ax)
    ax.set_xlabel('How far the voxels are drawn out (1 = at rest)', color=soft, labelpad=11); ax.set_ylabel('kJ for each voxel-size of space', color=soft, labelpad=6)
    ax.text(-.02, -.095, 'pressed flat', transform=ax.transAxes, color=soft, ha='left', va='top'); ax.text(1.02, -.095, 'drawn long', transform=ax.transAxes, color=soft, ha='right', va='top')
    for y, c, name, note in ((14.5, blue, 'Favorite size', 'each voxel has\none best size'), (D[-1, 3] * kJ - .5, orange, 'Sticky wall', 'lets go with distance'), (D[-1, 2] * kJ, green, 'Soap film', 'walls that push')):
        ax.plot([1.02, 1.05], [y, y], transform=ax.get_yaxis_transform(), color=c, lw=3, clip_on=False, solid_capstyle='round'); ax.text(1.065, y, name, transform=ax.get_yaxis_transform(), color=ink, va='center', fontweight='bold'); ax.text(1.065, y - 4.2, note, transform=ax.get_yaxis_transform(), color=soft, va='top', fontsize=11, linespacing=1.25)
    fig.text(.022, .945, 'Of three simple laws, only a favorite size keeps the voxels in shape', color=ink, fontsize=16.5, fontweight='bold')
    fig.text(.022, .885, "Energy to press the foam flat or draw it long, light's own noise included. Where a curve sinks, the foam gives way.", color=soft, fontsize=11.8)
    fig.text(.022, .018, 'Joules for voxels 3.5 \u00d7 10\u207b\u00b2\u2079 m wide, the widest still allowed; narrower voxels cost more in proportion.', color=soft, fontsize=9.6)
    plt.savefig(os.path.join(HERE, 'out', 'three-simple-laws.png'), facecolor='white')
