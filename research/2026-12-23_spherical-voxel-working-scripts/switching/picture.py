"""Picture: when a window acts comes with the definition of time, for how long does not.  Cost in top speed against the same tie acting all the time (= 1), small swings.
Left: a drive that really switches (smoothest pattern, formula of drive.py, dots from its matrices).  Right: the sum over all ways (round window b = c = 0.15, from instant.py)."""
import re, sys, io, contextlib
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()): from instant import cost
bg, ink, soft, grid, blue, orange = '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3dd', '#257de0', '#f47230'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'text.color': ink, 'font.size': 11.5, 'axes.edgecolor': '#b9b8b1', 'xtick.color': soft, 'ytick.color': soft})
f = plt.figure(figsize=(11.6, 5.7), dpi=200, facecolor=bg)
f.text(.03, .935, 'Once a beat comes with the definition of time. For how long does not', fontsize=15.5, fontweight='bold')
f.text(.03, .885, 'What a tie costs a particle in top speed, against the same tie acting all the time (= 1)', color=soft, fontsize=11.5)
def axis(p, title):
    a = f.add_axes(p); a.set_facecolor(bg); a.tick_params(length=0); a.grid(axis='y', color=grid, lw=.9); a.set_axisbelow(True)
    for s in ('top', 'right', 'left'): a.spines[s].set_visible(False)
    f.text(p[0] - .035, p[1] + p[3] + .045, title, fontsize=12.5, fontweight='bold'); return a
A = axis([.065, .2, .4, .53], 'Read as a drive that really switches'); r = np.geomspace(.25, 10, 2000); c = 1 + (2/3 + 2*r*r)/(r*r - 1)**2/(1/3)
A.set_xscale('log'); A.set_yscale('log'); A.plot(r[r < 1], c[r < 1], color=blue, lw=2.4); A.plot(r[r > 1], c[r > 1], color=blue, lw=2.4); A.axhline(1, color='#8d8c86', lw=1.1)
D = [[float(q) for q in re.search(r'r = ([\d.]+): slower by ([\d.]+) x\^2', l).groups()] for l in open('out/drive.txt') if l.startswith('   r =')]; rest = .5*(2/3)/2/4/np.pi**2
A.plot([d[0] for d in D], [d[1]/rest for d in D], 'o', ms=8, color=blue, mec=bg, mew=1.6, zorder=4, clip_on=False); A.set_ylim(.75, 420); A.set_xlim(.25, 10); A.set_yticks([1, 10, 100]); A.set_yticklabels(['1', '10', '100']); A.set_xticks([.25, .5, 1, 2, 5, 10]); A.set_xticklabels(['¼', '½', '1', '2', '5', '10']); A.minorticks_off()
A.set_xlabel('switches in one beat', color=soft, fontsize=10.8, labelpad=7); A.text(1.5, 130, 'once a beat is the worst rate:\nthe drive runs along with light', fontsize=10.8, linespacing=1.3, va='bottom'); A.text(.26, 1.1, 'all the time', va='bottom', color=soft, fontsize=10.2)
B = axis([.565, .2, .4, .53], 'Read as the sum over all ways'); l = np.concatenate([np.linspace(.02, .3, 15), np.linspace(.35, 3, 40)]); b = .15; far = cost(b, b, 3*b, top=10, nmax=60); y = [cost(b, b, 0., top=10)/far] + [cost(b, b, q*b, top=10, nmax=4000 if q < .1 else 400)/far for q in l]; l = np.r_[0, l]
B.axhline(0, color='#8d8c86', lw=1.1); B.plot(l, y, color=orange, lw=2.4); i = np.argmin(abs(l - 1)); B.plot([0, 1, 3], [y[0], 0, y[-1]], 'o', ms=9, color=orange, mec=bg, mew=1.6, zorder=4, clip_on=False)
B.set_xlim(0, 3); B.set_ylim(-8, 2.4); B.set_yticks([-6, -4, -2, 0, 1]); B.set_yticklabels(['−6', '−4', '−2', '0', '1']); B.set_xticks([0, 1, 2, 3]); B.set_xlabel('length of the act, in widths of the window', color=soft, fontsize=10.8, labelpad=7)
B.text(.16, y[0] - .05, 'at an instant: faster than light', fontsize=10.8, va='center'); B.text(1.08, -.75, 'as long as the window is wide:\nno cost', fontsize=10.8, va='top', linespacing=1.3); B.text(3, 1.35, 'all the time: slower than light', ha='right', fontsize=10.8)
f.text(.03, .035, 'On paper, small swings. The definition picks no point on the right-hand curve. That length is the same thing as one top speed for all.', color=soft, fontsize=10.8)
f.savefig('out/how_long.png', facecolor=bg); print('instant over all the time', round(y[0], 2), 'at one width', round(cost(b, b, b, top=10, nmax=60)/far, 4))
