"""The picture an_electron_in_the_noise.png (section 9HG). Left: what one port of the electron's voxel shows, against how long one looks. Right: which of light's waves make its magnet too strong, sorted in two ways (the second since the check of 2026-12-25).
Read from out/ports.json and out/magnet.json; only the view is chosen here."""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from nz_ports import closed

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, 'out', n)))
M, P = J('magnet.json'), J('ports.json')
BLUE, ORANGE, INK, SOFT, LINE = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9'
plt.rcParams.update({'font.family': ['Liberation Sans', 'DejaVu Sans'], 'font.size': 12.5, 'axes.unicode_minus': False})
fig = plt.figure(figsize=(13.6, 7.3), dpi=150, facecolor='white')
fig.text(.025, .955, "An electron in the vacuum's noise", fontsize=19, fontweight='bold', color=INK, va='center')
fig.text(.025, .911, "Light's waves tremble even in an empty vacuum. That hides the electron at first sight, and it leaves a mark on it.", fontsize=13, color=SOFT, va='center')
t = dict(color=INK, fontsize=12.5, linespacing=1.28)


from nz_closed import share                                                                        # the running sum in closed form
from nz_audit import four                                                                          # the same, wave number and rate taken together


def plain(ax):
    for s in ('top', 'right', 'left', 'bottom'): ax.spines[s].set_visible(False)
    ax.tick_params(length=0, colors=SOFT, labelsize=12); ax.minorticks_off(); ax.set_axisbelow(True)


# left: one port
ax = fig.add_axes([.055, .175, .40, .58]); plain(ax)
fig.text(.025, .842, "One port shows nothing at a glance", fontsize=14.5, fontweight='bold', color=INK, va='center')
fig.text(.025, .803, "Lines on one port of the electron's voxel, averaged over a time", fontsize=12.5, color=INK, va='center')
T = np.logspace(math.log10(.1), math.log10(30), 90); jit = np.sqrt(closed(1 / 137.036, T, 40)); t20 = P['four-port, closed form, 20 dB after']['137.036']; rms = P['four-port N=14 1/alpha=137.036']['jitter of one port, lines']
smooth = P['smooth vacuum: T^2 x jitter, four ports']['137.036']; jit = np.where(T > 9, smooth / T ** 2, jit)                                      # past nine hop times the net's grain no longer counts
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(.1, 30); ax.set_ylim(6e-4, 12); ax.minorticks_off()
ax.set_xticks([.1, 1, 10]); ax.set_xticklabels(['0.1', '1', '10 hop times']); ax.set_yticks([.001, .01, .1, 1, 10]); ax.set_yticklabels(['0.001', '0.01', '0.1', '1', '10']); ax.grid(axis='y', color=LINE, lw=.8)
ax.plot(T, jit, color=ORANGE, lw=2.4, zorder=3); ax.plot([.1, 30], [.25, .25], color=BLUE, lw=2.4, zorder=3)
dot = lambda a, x, y, c: a.plot([x], [y], 'o', ms=9, color=c, mec='white', mew=1.6, zorder=5)
dot(ax, t20, .025, ORANGE); dot(ax, t20, .25, BLUE)
ax.text(.115, 4.1, "the port's own jitter: 3 lines either way", va='bottom', ha='left', **t)
ax.text(.115, .29, "the electron's share:\na quarter of a line,\n22 dB under it", va='bottom', ha='left', bbox=dict(fc='white', ec='none', pad=1.2), **t)
ax.annotate('', (t20, .031), (t20, .2), arrowprops=dict(arrowstyle='<->', color=SOFT, lw=1.1, shrinkA=0, shrinkB=0)); ax.text(t20 * 1.12, .082, "20 dB above after\nfive hop times", va='center', ha='left', bbox=dict(fc='white', ec='none', pad=1.2), **t)
ax.text(.115, .0042, "All four ports together do not jitter at all.\nThey carry exactly one line, at every moment.", va='top', ha='left', fontweight='bold', **t)

# right: which waves make the magnet's excess
bx = fig.add_axes([.555, .175, .425, .58]); plain(bx)
fig.text(.525, .842, "Waves of about its own length mark its magnet", fontsize=14.5, fontweight='bold', color=INK, va='center')
fig.text(.525, .803, "Share of the excess from all of light's waves up to a given wave number", fontsize=12.5, color=INK, va='center')
C, B = M['curve'], M['bands']; k, s = np.array(C['k']), np.array(C['running sum']); on = (k > 3e-3) & (k < 1e3)
bx.set_xscale('log'); bx.set_xlim(4e-3, 6e2); bx.set_ylim(0, 1.42); bx.minorticks_off(); bx.set_xticks([.01, .1, 1, 10, 100]); bx.set_xticklabels(['0.01', '0.1', "1", '10', '100']); bx.set_yticks([0, .5, 1]); bx.set_yticklabels(['0', '0.5', '1']); bx.grid(axis='y', color=LINE, lw=.8)
bx.plot([4e-3, 6e2], [1, 1], color=SOFT, lw=1.2, zorder=1); bx.plot(k[on], s[on], color=BLUE, lw=2.4, zorder=3); bx.plot(k[on], [four(x) for x in k[on]], color=BLUE, lw=1.8, ls=(0, (4, 2.4)), zorder=2)
half, (top, where) = B['half reached at'], B['largest running sum, and where']; assert np.abs(share(k) - s)[on].max() < 2e-3; dot(bx, half, .5, BLUE); dot(bx, where, top, BLUE)
bx.text(half * .82, .53, "half of it from waves up to\na fifth of the electron's own", va='bottom', ha='right', **t)
bx.text(1.05, .735, "dashed: sorted in a way that every\nobserver agrees on. There all waves\nadd, and the whole is the same", va='top', ha='left', **t)
bx.text(where, top + .035, "%d per cent too much at the electron's own wave number" % round(100 * (top - 1)), va='bottom', ha='center', **t)
bx.text(5.5e2, .955, "the whole of it: 0.116 per cent\nof the magnet, as measured", va='top', ha='right', **t)
fig.text(.555, .115, "long waves", fontsize=11.5, color=SOFT, ha='left', va='center'); fig.text(.98, .115, "short waves", fontsize=11.5, color=SOFT, ha='right', va='center')
bx.text(6.5, 1.075, "shorter waves take\nsome of it back", va='bottom', ha='left', **t)
fig.text(.555 + .425 / 2, .115, "wave number, in units of the electron's own", fontsize=11.5, color=SOFT, ha='center', va='center')
i, m = [x * 100 for x in B['inertia and moment in all down to 5e-28 m, by the smooth sum']]
fig.text(.025, .046, "Left: a four-port net, light's noise alone, and a charge that is held still. Right: solid, waves sorted by their length around an electron at rest. In a smooth vacuum whose waves\nend at a voxel of 5 × 10$^{-28}$ m its own field makes the orbit harder to turn by %.2f per cent and the spin's moment weaker by %.2f. The excess is what is left. First order in light's\nstrength, with Planck's constant, 1/137, the electron's weight and its half spin put in. A smooth vacuum gives the same mark as a net." % (i, -m), fontsize=11, color=SOFT, va='center', linespacing=1.35)
fig.savefig(os.path.join(HERE, 'an_electron_in_the_noise.png'), dpi=150); print(half, top, where, i, m, t20, rms)
