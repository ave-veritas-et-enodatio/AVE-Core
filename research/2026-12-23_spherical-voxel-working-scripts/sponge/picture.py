"""Pictures of the step: the two sponges that Kelvin's foam allows, the electron's two halves on the wall, weight against imbalance.
usage: picture.py sponge | charts"""
import itertools, os, re, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID})
rgb = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255
NB = np.array([(sx, sy, sz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)] + [(s*2*(i == 0), s*2*(i == 1), s*2*(i == 2)) for i in range(3) for s in (1, -1)])

def plus(P, kind):
    """sign of a voxel of Kelvin's foam, sites in half cube sides (all even or all odd)"""
    if kind == 'K1': return P[..., 0] % 2 == 0
    return np.isin(P.sum(-1) % 4, (0, 3))

def drawn(kind, lo, hi, size=900, zoom=1., view=(1.0, 0.62, 0.52)):
    """the plus voxels between lo and hi, seen along `view`; first voxel met along each line of sight"""
    d = -np.array(view)/np.linalg.norm(view); right = np.cross(d, (0, 0, 1)); right /= np.linalg.norm(right); up = np.cross(right, d)
    mid = np.full(3, (lo + hi)/4); half = zoom*((hi - lo)/4*1.66 + 0.45)
    g = np.linspace(-half, half, size); U, V = np.meshgrid(g, g[::-1]); O = mid + U[..., None]*right + V[..., None]*up; O = O.reshape(-1, 3)
    def site(p):
        a = np.round(p); b = np.round(p - .5) + .5; near = ((p - a)**2).sum(-1) < ((p - b)**2).sum(-1)
        return np.round(2*np.where(near[:, None], a, b)).astype(int)
    inside = lambda P: np.all((P >= lo) & (P <= hi), -1) & plus(P, kind)
    T = ((hi - lo)/4*1.66 + 0.45)*1.25; live = np.arange(len(O)); hit = np.full(len(O), np.nan); step = .012
    for t in np.arange(-T, T, step):
        ok = inside(site(O[live] + t*d)); hit[live[ok]] = t; live = live[~ok]
    k = np.where(~np.isnan(hit))[0]; a = hit[k] - step; b = hit[k].copy()
    for _ in range(9):
        c = (a + b)/2; ok = inside(site(O[k] + c[:, None]*d)); b = np.where(ok, c, b); a = np.where(ok, a, c)
    p = O[k] + b[:, None]*d; S = site(p); Q = S[:, None] + NB[None]          # its 14 neighbors
    e = ((p[:, None] - Q/2)**2).sum(-1) - ((p - S/2)**2).sum(-1)[:, None]    # squared distances over the nearest: zero on the window
    L = np.linalg.norm(NB, axis=1)/2; e = e/(2*L); o = np.argsort(e, 1); w = o[:, 0]
    seam = np.take_along_axis(e, o[:, 1:2], 1)[:, 0]
    n = NB[w]/np.linalg.norm(NB[w], axis=1)[:, None]; like = plus(np.take_along_axis(Q, w[:, None, None], 1)[:, 0], kind)
    light = np.array((.35, .75, .95)); light /= np.linalg.norm(light); shade = np.clip(.60 + .42*np.clip(n @ light, 0, 1) - .10*np.clip(-(n @ light), 0, 1), 0, 1.02)
    shade = np.where(like, .80 + .22*(shade - .5)/.52, shade); depth = ((p @ d) - (p @ d).min())/np.ptp(p @ d); col = np.where(like[:, None], rgb("#cfe3fa"), rgb(BLUE))*shade[:, None]
    col = col*(1 - .22*depth[:, None]) + .22*depth[:, None]*np.array((.93, .95, .98)); line = np.clip(1 - seam/.018, 0, 1)[:, None]; col = col*(1 - .72*line) + .72*line*rgb("#12365f")
    im = np.ones((size*size, 3)); im[k] = np.clip(col, 0, 1); return im.reshape(size, size, 3)

if sys.argv[1] == 'sponge':
    from waves import sponge, grid, depth_in, Wave
    from rest import halves
    from scipy.ndimage import map_coordinates
    A, P, Q = sponge('K1'); a = A[0, 0]; N = 27; h = a/N; m = 6.; x = depth_in(A, P, Q, grid(A, N))
    W = Wave(A, m*np.clip(2*x/(1.5*h), -1, 1)); e, V, r = W.lowest(4, tol=1e-8, strict=4, it=150); DL, DR = halves(W, V)[4:6]
    print("levels at rest", e, "largest difference of the two halves' density over its top", np.abs(DL - DR).max()/DL.max())
    n = 420; u = np.linspace(-1.25, 1.25, n)*a; U, Z = np.meshgrid(u, u); pts = np.stack([U/np.sqrt(2), U/np.sqrt(2), Z], -1) + P[0]   # the plane x = y through the middles of plus and minus voxels
    look = lambda D: map_coordinates(D, (pts/h).reshape(-1, 3).T, order=3, mode='grid-wrap').reshape(n, n)
    sg = depth_in(A, P, Q, pts); fig = plt.figure(figsize=(13.2, 12.8)); gs = fig.add_gridspec(2, 2, hspace=.24, wspace=.06, height_ratios=(1.12, 1))
    for i, (kind, lo, hi, head, sub) in enumerate((('K1', 0, 4, "Opposite to 8 neighbors, alike to 6", "alike through the square windows"), ('K2', -1, 6, "Opposite to 10 neighbors, alike to 4", "alike through four windows set as the four ports"))):
        ax = fig.add_subplot(gs[0, i]); ax.imshow(drawn(kind, lo, hi, zoom=(1., .82)[i]), interpolation='bilinear'); ax.axis('off'); ax.set_title(head + "\n", loc='left', fontsize=13.5, pad=4); ax.text(0, 1.012, sub, transform=ax.transAxes, fontsize=11, color=SOFT)
        if i == 0: ax.legend([plt.Line2D([], [], marker='s', ls='', ms=11, color=c, mec=e_) for c, e_ in ((BLUE, BLUE), ("#cfe3fa", "#9dbfe6"))], ["plus voxel, wall to a minus voxel", "window to the next plus voxel (left out)"], loc='upper left', bbox_to_anchor=(-.01, .015), frameon=False, fontsize=11, handletextpad=.3, labelspacing=.3)
        else: ax.text(.0, -.035, "The minus voxels are the gaps. They have the same shape and the same room.", transform=ax.transAxes, fontsize=11)
    for i, (D, head) in enumerate(((DL, "One half of the weightless electron"), (DR, "The other half"))):
        ax = fig.add_subplot(gs[1, i]); d = look(D); d = np.clip(d/np.quantile(d, .997), 0, 1)[..., None]
        base = np.where((sg > 0)[..., None], rgb("#dbe9fb"), rgb("#fde5d8")); ink = np.where((sg > 0)[..., None], rgb("#0d3c78"), rgb("#8a3208"))
        im = base*(1 - d**1.3) + rgb("#191919")*d**1.3
        ax.imshow(im, origin='lower', extent=(0, 1, 0, 1), interpolation='bilinear'); ax.axis('off'); ax.set_title(head, loc='left', fontsize=13.5, pad=8)
        ax.text(.5, .5, "+", ha='center', va='center', fontsize=20, color="#0d3c78"); ax.text(.5 + a/np.sqrt(2)/(2.5*a), .5 + .5/2.5, "–", ha='center', va='center', fontsize=20, color="#8a3208")
        if i == 0: ax.text(0, -.02, "A cut through the sponge on the upper left, voxels 6 depths across. Dark: where the wave is.\nBoth halves sit on the same walls. Each is about two thirds of one hand and one third of the other.", transform=ax.transAxes, fontsize=11, va='top', linespacing=1.4)
    fig.savefig(os.path.join(OUT, "sponge.png"), dpi=110, bbox_inches='tight', facecolor='white')

if sys.argv[1] == 'charts':
    fig, (left, right) = plt.subplots(1, 2, figsize=(14.6, 5.2), gridspec_kw=dict(wspace=.62))
    names = {'K1': "foam, 8 unlike of 14", 'D': "four-port net, grown", 'K2': "foam, 10 unlike of 14", 'G': "three-port net and\nits mirror image"}; tone = {'K1': "#0d3c78", 'D': "#257de0", 'K2': "#7db4f0", 'G': "#9a9a9a"}
    for k in names:
        row = [l for l in open(os.path.join(OUT, f"weight_{k}.txt")) if 'share' not in l and 'M0 s =  6.0' in l][0]
        pts = np.array([(float(a), float(b)) for a, b in re.findall(r"imbalance ([\d.]+) gives weight ([\d.]+)", row)]); s = (pts[:, 1]/pts[:, 0]).mean()
        x = np.array((-8, 8.)); left.plot(x, s*x/100, color=tone[k], lw=2.2); left.plot(100*pts[:, 0], pts[:, 1], 'o', ms=7, color=tone[k], mec='white', mew=1.3, zorder=4)
        left.text(8.25, s*.08 + (.006 if k == 'K1' else -.008 if k == 'D' else 0), names[k], va='center', fontsize=10.5)
    left.plot([0], [0], 'o', ms=9, color=INK, mec='white', mew=1.6, zorder=6); left.annotate("in balance:\nweightless", xy=(0, 0), xytext=(-5.6, .10), fontsize=10.5, arrowprops=dict(arrowstyle='-', color='#8a8a8a', lw=1, shrinkB=6))
    left.set_xlim(-8, 8); left.set_ylim(-.25, .25); left.set_xticks([-8, -4, 0, 4, 8]); left.set_xticklabels(["8 % more\nminus", "4", "0", "4", "8 % more\nplus"]); left.set_yticks([-.2, -.1, 0, .1, .2])
    left.set_ylabel("the electron's weight, in beats of a voxel"); left.set_title("A sponge: weight is what is out of balance", loc='left', fontsize=13, pad=12)
    rows = [l for l in open(os.path.join(OUT, "weight_layer_all.txt")) if 'layer' in l and 'fills' in l]
    for m, c in ((3, "#f9b48d"), (6, "#f47230"), (12, "#b34a12")):
        d = sorted({(100*float(re.search(r"fills ([\d.]+)", l)[1]), float(re.search(r"levels \[\s*([\d.]+)", l)[1])) for l in rows if f"M0 s = {m}," in l}); d = np.array(d)
        sg = d[:, 1]; j = np.argmin(sg); ways = []                            # the level passes through zero: give it its sign before joining the dots
        for s in (1, -1):                                                     # is the least one before or after the crossing?  the straighter way
            v = np.where(np.arange(len(d)) < j, sg, -sg); v[j] = s*sg[j]; ways.append((np.abs(np.diff(np.diff(v)/np.diff(d[:, 0]))).max(), v))
        val = min(ways, key=lambda q: q[0])[1]
        xx = np.linspace(d[0, 0], d[-1, 0], 1200); yy = np.abs(np.interp(xx, d[:, 0], val)); keep = xx <= 75; right.plot(xx[keep], yy[keep], color=c, lw=2.2)
        cross = xx[np.argmin(yy)]; right.plot(d[d[:, 0] <= 75, 0], d[d[:, 0] <= 75, 1], 'o', ms=6.5, color=c, mec='white', mew=1.2, zorder=4)
        print(m, "depths: weightless where the layer fills %.1f per cent" % cross)
        end = min(75, xx[-1]); right.text(end + 1, np.interp(end, xx, yy) + {3: 0, 6: -.07, 12: .07}[m], f"voxel {m} depths across", va='center', fontsize=10.5)
    right.set_xlim(18, 75); right.set_ylim(0, 4); right.set_xticks([20, 40, 60]); right.set_yticks([0, 1, 2, 3, 4]); right.set_xlabel("share of space the layer fills, per cent"); right.set_ylabel("the lightest wave's weight, in beats of a voxel")
    right.set_title("One wall with two flips: light at one width only", loc='left', fontsize=13, pad=12)
    for ax in (left, right):
        ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(length=0)
        for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    left.axhline(0, color="#bdbdbd", lw=1); fig.savefig(os.path.join(OUT, "balance.png"), dpi=125, bbox_inches='tight', facecolor='white')
