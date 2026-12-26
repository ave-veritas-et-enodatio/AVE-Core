"""One picture of the result. Above: the two ways an electron has across a voxel, and why the order of two crossings leaves no mark. Below: how two electrons trade places in a voxel, against how many of its walls are lit.
Writes ties_do_not_keep_two_electrons_apart.png. Reads out/crowd_*.json (ht_crowd.py)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, RegularPolygon
from ht_crowd import load, comb, np, os, HERE
INK, SOFT, RIM, BLUE, ORANGE, PALE = '#191919', '#666666', '#A9B3C1', '#257DE0', '#F47230', '#E3E9F1'
fig = plt.figure(figsize=(12.6, 11.2), dpi=200); fig.patch.set_facecolor('white')
text = lambda x, y, s, size=13, color=INK, weight='normal', ha='left', va='center': fig.text(x, y, s, fontsize=size, color=color, weight=weight, ha=ha, va=va, linespacing=1.4)
text(.045, .968, 'Half units that cancel inside a voxel can not keep two electrons apart', 19, weight='bold')
text(.045, .932, 'Each wall only knows its own crossing. The rule needs a voxel that notices in which order two walls were crossed.', 13.5, SOFT)
ax = fig.add_axes([.045, .475, .91, .43]); ax.set_xlim(0, 14.16); ax.set_ylim(0, 5.95); ax.set_aspect('equal'); ax.axis('off')
R = .74; w = R*np.sqrt(3)
def cells(x, y):
    for k in (-1, 0, 1): ax.add_patch(RegularPolygon((x+k*w, y), 6, radius=R, facecolor=PALE if k else 'white', edgecolor=RIM, lw=1.8, zorder=1))
def dot(x, y, c=BLUE, hole=False): ax.add_patch(Circle((x, y), .18, facecolor='white' if hole else c, edgecolor=c, lw=2.6, zorder=4))
def arrow(a, b, c=INK): ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=17, lw=2, color=c, shrinkA=9, shrinkB=9, zorder=3))
X = (3.95, 8.07, 12.18)
for y, name in ((4.62, 'First way:\nin, then out'), (2.42, 'Second way:\nout first,\nthen in')): ax.text(0, y, name, fontsize=14.5, weight='bold', va='center', color=INK, linespacing=1.35)
y = 4.62
for x in X: cells(x, y)
dot(X[0]-w, y); arrow((X[0]-w, y), (X[0], y)); dot(X[1], y); arrow((X[1], y), (X[1]+w, y)); dot(X[2]+w, y)
for x, s in zip(X, ('An electron steps in.', 'It steps out.', 'It is on the other side.')): ax.text(x, y-1.0, s, ha='center', fontsize=12.5, color=SOFT)
y = 2.42
for x in X: cells(x, y)
dot(X[0]-w, y); dot(X[0], y, ORANGE, True); dot(X[0]+w, y); arrow((X[0], y), (X[0]+w, y)); dot(X[1]-w, y); dot(X[1], y, ORANGE, True); dot(X[1]+w, y); arrow((X[1]-w, y), (X[1], y)); dot(X[2]+w, y)
for x, s in zip(X, ('The voxel throws one out\nand keeps the hole.', 'The one that steps in\nfills the hole.', 'Same end, but now it is\nthe other electron.')): ax.text(x, y-.84, s, ha='center', va='top', fontsize=12.5, color=SOFT, linespacing=1.3)
ax.text(0, .22, 'If two electrons never share a place, the second way has to count with a minus. With half units at the walls it counts just like\nthe first. Think of two switches on separate circuits: which one you flip first makes no difference.', fontsize=13, color=INK, va='center', linespacing=1.45)
bx = fig.add_axes([.105, .075, .83, .305]); q = np.linspace(.002, .5, 250); cat = [comb(2*k, k)//(k+1) for k in range(9)]; A = [1-2*cat[m]/cat[m+1] for m in range(6)]; B = [load('B', m) for m in range(4)]; B = [(t, s) for t, s, _, _ in B]+[B[-1][:2]]*2
W = np.array([comb(11, 2*m)*q**(2*m)*(1-q)**(11-2*m) for m in range(6)]); a = (W*np.array(A)[:, None]).sum(0)/W.sum(0); s = np.array([x[1] for x in B])[:, None]; t = np.array([x[0] for x in B])[:, None]; b = (W*s*t).sum(0)/(W*s).sum(0)
bx.axvspan(3.8, 7, color=PALE, zorder=0); bx.axhline(0, color=RIM, lw=1.2, zorder=1); bx.plot(14*q, a, color=BLUE, lw=2.4, zorder=3); bx.plot(14*q, b, color=ORANGE, lw=2.4, zorder=3)
bx.set_xlim(0, 7); bx.set_ylim(-1.08, 1.08); bx.set_yticks([-1, 0, 1]); bx.set_yticklabels(['kept apart', 'no rule', 'shared'], fontsize=12.5, color=INK); bx.set_xticks(range(8)); bx.tick_params(length=0, labelsize=12, colors=SOFT); [bx.spines[k].set_visible(False) for k in ('top', 'right', 'left')]; bx.spines['bottom'].set_color(RIM)
[lab.set_color(INK) for lab in bx.get_yticklabels()]
bx.set_xlabel('lit walls on a voxel, of its 14 (walls that a line crosses)', fontsize=12.5, color=SOFT, labelpad=7)
bx.text(5.4, .80, 'only here can an electron run free', ha='center', fontsize=12.5, color=INK); k = np.argmin(abs(14*q-2.55))
bx.annotate('all half units pull alike', (14*q[k], a[k]), (1.32, .24), fontsize=12.5, color=INK, ha='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.4, shrinkB=3)); k = np.argmin(abs(14*q-2.6))
bx.annotate('near ones pull more', (14*q[k], b[k]), (3.0, -.80), fontsize=12.5, color=INK, ha='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.4, shrinkB=3))
text(.045, .415, 'In numbers: two electrons that trade places by way of one voxel', 14.5, weight='bold')
out = os.path.join(HERE, 'ties_do_not_keep_two_electrons_apart.png'); fig.savefig(out, dpi=200, facecolor='white'); print(out, 'kept apart fades: at 3.8 lit walls %+.2f and %+.2f' % (np.interp(3.8, 14*q, a), np.interp(3.8, 14*q, b)))
