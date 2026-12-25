"""Q1675 and the picture: one voxel, a patch, an electron.  The rest that all voxels share against the trembling that every voxel has on its own."""
import os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
s = 3.5e-29; beat = 5.64e12; me = 0.511e-3; rest = me / beat; LC = 3.8616e-13; room = {'K1': 4*np.sqrt(3)/9*1.0, 'D': 16/(3*np.sqrt(3))/2*1.0}
room = {'K1': (2/np.sqrt(3))**3/2, 'D': (4/np.sqrt(3))**3/8}                    # s^3 a voxel
print(f"one beat {beat:.3g} GeV; shared rest {rest:.3e} of a beat, for a swing of one beat {20*np.log10(rest):.1f} dB")
for sig in (.12, .5):
    n = (sig / rest)**2; print(f"  trembling of a voxel {sig} of the swing: as large as the rest when averaged over {n:.2e} voxels, a patch " + ", ".join(f"{(n*v)**(1/3)*s:.1e} m wide ({k})" for k, v in room.items()) +
        "; over an electron " + ", ".join(f"{(LC/s)**3/v:.2e} voxels, rest {20*np.log10(rest*np.sqrt((LC/s)**3/v)/sig):.0f} dB clear ({k})" for k, v in room.items()))
W = np.geomspace(s, 2e-10, 400); v = room['K1']; num = np.maximum((W / s)**3 / v, 1); db = lambda x: 20*np.log10(x)
ink, soft, grid, blue, orange = '#0b0b0b', '#52514e', '#e1e0d9', '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': ink, 'axes.edgecolor': '#c3c2b7', 'axes.labelcolor': soft, 'xtick.color': soft, 'ytick.color': soft})
f, ax = plt.subplots(figsize=(9.2, 5.4), dpi=200, facecolor='#fcfcfb'); ax.set_facecolor('#fcfcfb')
ax.fill_between(W, db(.12/np.sqrt(num)), db(.5/np.sqrt(num)), color=blue, alpha=.18, lw=0); ax.plot(W, db(.25/np.sqrt(num)), color=blue, lw=2); ax.axhline(db(rest), color=orange, lw=2)
ax.set_xscale('log'); ax.set_xlim(1e-29, 2e-10); ax.set_ylim(-620, 40); ax.set_yticks([0, -100, -200, -300, -400, -500, -600])
cross = (((.25/rest)**2 * v)**(1/3)) * s; ax.plot([cross], [db(rest)], 'o', ms=9, mfc=ink, mec='#fcfcfb', mew=2, zorder=5)
ax.axvline(LC, color=soft, lw=1, ls=(0, (4, 3))); ax.axvline(s, color=soft, lw=1, ls=(0, (4, 3)))
ax.text(s*1.6, 14, 'one voxel', color=soft); ax.text(LC/1.5, 14, 'one electron', color=soft, ha='right')
ax.text(3e-25, -105, 'each voxel\'s own trembling,\naveraged over the patch', color=ink); ax.text(3e-28, db(rest)-14, 'the mismatch all voxels share: the electron\'s weight', color=ink, va='top')
ax.annotate(f'even at {cross:.0e} m'.replace('e-19', ' × 10⁻¹⁹'), (cross, db(rest)), xytext=(cross*6, db(rest)+42), color=ink, arrowprops=dict(arrowstyle='-', color=soft, lw=1))
xx = LC; ax.annotate('', (xx*2.2, db(rest)-3), (xx*2.2, db(.25/np.sqrt((xx/s)**3/v))+0), arrowprops=dict(arrowstyle='<->', color=ink, lw=1.2)); ax.text(xx*3, (db(rest)+db(.25/np.sqrt((xx/s)**3/v)))/2, 'about\n170 dB', color=ink, va='center')
ax.grid(axis='y', color=grid, lw=.8); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ('top', 'right', 'left')]; ax.tick_params(length=0)
ax.set_xlabel('width of the patch of voxels you look at (meters)'); ax.set_ylabel('dB relative to one voxel\'s plus or minus swing')
f.suptitle('Up close the mismatch is lost in the noise. Zoomed out, it is all that is left', x=.02, y=.975, ha='left', fontsize=14, fontweight='bold')
f.text(.02, .905, 'Swing of 5.6 × 10¹² GeV on voxels 3.5 × 10⁻²⁹ m apart, every voxel trembling by 12 to 50 percent on its own', color=soft, fontsize=10.5)
f.subplots_adjust(left=.085, right=.975, top=.87, bottom=.115); f.savefig('out/zoom.png'); print('picture: out/zoom.png')
