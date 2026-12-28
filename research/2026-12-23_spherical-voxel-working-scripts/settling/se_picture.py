"""The two pictures of the settling test.
leftover.png   what is left over once a foam has settled, in powers of ten of what is measured
port.png       one wall pulls one per cent harder: what its own port and the ports round it do"""
from se_lib import *                                                          # first, for it sets one thread for each script
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                               # noqa: E402

from se_ports import LAWS, answer, parts, whole                               # noqa: E402
from wl_grip import Springs                                                   # noqa: E402
from wl_lib import N0, moved, slopes                                          # noqa: E402

INK, SOFT, GRID, BASE, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})
text = lambda name: open(os.path.join(OUT, name)).read()


def leftover():
    wait = [float(x) for x in re.findall(r"pull [\d.e+]+ J/m\^3, ([\d.e+]+) times the measured level", text("se_books.txt"))]
    skin = [float(x) for x in re.findall(r"film [257] N[^\n]*leftover \+[^\n]*?([\d.e+]+) times the measured level", text("se_left.txt"))]
    chance = [float(x) for x in re.search(r"([\d.e-]+) of the measured level, either sign; times N in beats ([\d.e-]+)", text("se_left.txt")).groups()]
    second = float(re.search(r"J/m\^3, ([\d.e-]+) of the measured level; times N", text("se_left.txt")).group(1))
    stiff = [float(x) for x in re.findall(r"K = +([\d.]+) N", text("se_books.txt"))]
    light = float(re.search(r"as much pull: ([\d.e-]+) of the measured level", text("se_left.txt")).group(1))
    all_ = N / S ** 3 / LEVEL
    rows = [("Light's noise, if gravity read all of it", (all_, all_), BLUE, "10¹⁰⁹ times too much"),
            ("New voxels that wait one beat for a pull", (min(wait), max(wait)), BLUE, "10⁵² to 10⁵⁵ times too much, fades"),
            ("A skin round the whole vacuum", (min(skin), max(skin)), ORANGE, "10⁵¹ to 10⁵² times too much, wrong sign, fades"),
            ("Answer to the push of the light in space", (light, light), BLUE, "40,000 times too little, fades"),
            ("What a slow stretch leaves in a loss-free foam", (second * NW * min(stiff), second * NW * max(stiff)), BLUE, "900 to 500,000 times too little, fades"),
            ("Voxels strewn by chance", chance, SOFT, "100,000 to a million times too little, either sign")]
    print("times the measured level:", [(n, "%.2g" % a, "%.2g" % b) for n, (a, b), _, _ in rows])
    fig, ax = plt.subplots(figsize=(11.6, 6.2), dpi=170)
    fig.subplots_adjust(left=.355, right=.975, top=.80, bottom=.155)
    for x in range(-20, 121, 20):
        ax.axvline(x, color=GRID, lw=1, zorder=1)
    ax.axvline(0, color=INK, lw=1.6, zorder=2)
    for k, (name, (lo, hi), c, say_) in enumerate(rows):
        y = len(rows) - 1 - k
        a, b = np.log10(lo), np.log10(hi)
        ax.plot([a, b], [y, y], color=c, lw=9, solid_capstyle="round", zorder=4)      # a range from the weakest wall law to the stiffest
        if a == b:
            ax.plot([a], [y], "o", ms=9, color=c, zorder=4)                   # one value
        right = k == 0
        ax.text(a - 4 if right else max(b, 0) + 4, y, say_, color=INK, fontsize=10.6, va="center", ha="right" if right else "left", zorder=5, bbox=dict(fc="white", ec="none", pad=1.5))
        ax.text(-23, y, name, color=INK, fontsize=11.3, va="center", ha="right", clip_on=False)
    ax.set_xlim(-20, 121)
    ax.set_ylim(-.6, len(rows) - .35)
    ax.set_yticks([])
    ax.set_xticks([0, 20, 40, 60, 80, 100, 120])
    ax.set_xticklabels(["measured", "10²⁰", "10⁴⁰", "10⁶⁰", "10⁸⁰", "10¹⁰⁰", "10¹²⁰"])
    ax.tick_params(length=0, colors=SOFT, pad=7)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel("Size over the measured level of dark energy", color=SOFT, labelpad=8)
    fig.text(.022, .935, "Nothing that is left over after settling fits dark energy", color=INK, fontsize=15.6, fontweight="bold")
    fig.text(.022, .88, "Blue pulls, as dark energy does. Orange presses, the wrong way. Gray: either way by chance. Voxels 10⁻³¹ m wide.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Paper sums. Ranges are for wall laws from the weakest to the stiffest. \"Fades\": it sinks as space grows, faster than the galaxy surveys allow.", color=SOFT, fontsize=9.2)
    plt.savefig(os.path.join(OUT, "leftover.png"), facecolor="white")
    plt.close()


def port():
    B = Springs("54")
    F = hd.Foam(B.X, np.zeros(B.n), B.L)
    H = whole(B, parts(LAWS["film 1 N, vapor at one temperature"]))
    w0 = int(np.nonzero((F.i == 0) & (F.A > .3))[0][0])
    gX, gw = slopes(F, EA=np.eye(F.m)[w0])
    y = answer(F, H, .01 * N0 / A1 * np.c_[gX, gw].ravel())
    up, dn = moved(F, y[:, :3], y[:, 3]), moved(F, -y[:, :3], -y[:, 3])
    dC = 100 * (up.A / up.l - dn.A / dn.l) / 2 / (F.A / F.l)
    ring = F.y[F.pv[F.pw == w0]]                                              # corners of the pulled wall, where it stands
    mid, u = ring.mean(0), F.u[w0]
    shape = lambda w, s: F.y[F.pv[F.pw == w]] + s
    shifts = [np.array(q) @ F.L for q in np.ndindex(3, 3, 3)]
    shifts = [q - F.L.sum(0) for q in shifts]
    fins, own = [], []
    two = (F.i[w0], F.j[w0])
    for w in range(F.m):
        for s in shifts:
            p = shape(w, s)
            meet = (np.linalg.norm(p[:, None] - ring[None], axis=2) < 1e-6).sum()
            if w != w0 and meet == 1 and F.i[w] not in two and F.j[w] not in two:
                fins.append((w, p))                                           # touches one corner of the pulled wall, between two other voxels
            if w != w0 and meet == 2 and (F.P[F.a[w]] + s - mid) @ u < 0 and min(np.linalg.norm(F.P[F.a[w]] + s - F.X[0]), np.linalg.norm(F.P[F.c[w]] + s - F.X[0])) < 1e-6:
                own.append((w, p))                                            # the walls of the voxel behind that meet the pulled wall along a seam
    assert len(fins) == 6 and len(own) == 6, (len(fins), len(own))
    e1 = ring[0] - mid
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    flat = lambda p: np.c_[(p - mid) @ e1, (p - mid) @ e2]
    eye = 4.2                                                                 # seen square on, from this far in front of the wall
    look = lambda p: flat(p) * (eye / (eye - (p - mid) @ u))[:, None]
    fig = plt.figure(figsize=(11.6, 6.6), dpi=170)
    ax = fig.add_axes([.015, .07, .58, .79])
    from matplotlib.patches import Polygon
    PALE, LIGHT = "#fbd9c8", "#8fbcf0"
    for w, p in own:
        ax.add_patch(Polygon(look(p), closed=True, fc=PALE, ec=INK, lw=1.3, zorder=2))
    for w, p in fins:
        ax.add_patch(Polygon(look(p), closed=True, fc=LIGHT, ec=INK, lw=1.3, zorder=3, alpha=.95))
    ax.add_patch(Polygon(look(ring), closed=True, fc=ORANGE, ec=INK, lw=2.2, zorder=4))
    ax.text(0, 0, "%.2f%%" % dC[w0], ha="center", va="center", fontsize=17, fontweight="bold", color=INK, zorder=9)
    for w, p in fins:
        q = look(p)
        k = np.roll(q, -1, 0)
        s = q[:, 0] * k[:, 1] - q[:, 1] * k[:, 0]
        c = ((q + k) * s[:, None]).sum(0) / (3 * s.sum())                     # middle of the area as it is seen
        ax.text(*c, "+%.2f%%" % dC[w], ha="center", va="center", fontsize=9.6, color=INK, zorder=9)
    for w, p in own:
        q = look(p)
        far = q[np.linalg.norm(flat(p), axis=1) > -1]
        c = far.mean(0)
        c = c / np.linalg.norm(c) * (np.linalg.norm(c) * 1.0 + .02)
        if abs(c[0]) < .1:                                                    # the others alternate, so two labels will do
            ax.text(*c, "%.2f%%" % dC[w], ha="center", va="center", fontsize=9.6, color=INK, zorder=2.5)
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.set_axis_off()
    tx = .625
    fig.text(tx, .745, "The orange wall pulls 1% harder.", color=INK, fontsize=13, fontweight="bold")
    fig.text(tx, .68, "Its area shrinks by %.2f%% and the way\nacross it grows by %.2f%%, so its port\nholds %.2f%% less charge for each volt." % (-100 * (up.A[w0] - dn.A[w0]) / 2 / F.A[w0], 100 * (up.l[w0] - dn.l[w0]) / 2 / F.l[w0], -dC[w0]), color=INK, fontsize=12, va="top", linespacing=1.5)
    fig.text(tx, .47, "It draws its own voxel in a little: the\nports beside it lose too (pale). The walls\nbetween the voxels round it gain (blue).", color=INK, fontsize=12, va="top", linespacing=1.5)
    fig.text(tx, .275, "A wave much longer than a voxel meets the\nwhole foam, and there gain and loss cancel\nexactly: 377 ohm, for soft and stiff walls.", color=INK, fontsize=12, va="top", linespacing=1.5)
    fig.text(.022, .935, "One port changes, and the foam round it makes up for it exactly", color=INK, fontsize=15.6, fontweight="bold")
    fig.text(.022, .88, "One wall between two voxels, seen square on, and the walls that touch it. Numbers: change of each port's capacity.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Paper sum, 54 voxels, film as strong as light's noise. Pale walls alternate between the two values. Taken for granted: a port's gap is the whole way across.", color=SOFT, fontsize=9.2)
    plt.savefig(os.path.join(OUT, "port.png"), facecolor="white")
    plt.close()
    print("pulled wall %.3f%%; walls of its voxel that meet it %s; the six at its corners %s" % (dC[w0], np.round([dC[w] for w, _ in own], 3), np.round([dC[w] for w, _ in fins], 3)))


leftover()
port()
