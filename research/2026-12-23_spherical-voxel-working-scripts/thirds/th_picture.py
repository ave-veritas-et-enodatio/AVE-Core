"""Draws corners_of_a_patch.png: a patch whose whole units have passed through the boundary, with the charge of its corners and edges, and the same three corners with nought to three electrons. And knots_and_their_states.png: four closed lines and the steps in which their states come.
Usage: th_picture.py"""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import th_corner as C, th_knot as K

HERE = os.path.dirname(os.path.abspath(__file__)); INK, SOFT, BLUE, ORANGE = "#191919", "#666666", "#257de0", "#f47230"; plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def layer(ax, n=6):
    """The places: ports, voxels, and in the patch the gaps that hold the units."""
    pieces, corners = C.shapes(n)["triangle"]; r = np.arange(-9, n + 10); I, J = (a.ravel() for a in np.meshgrid(r, r, indexing="ij")); gap = np.c_[I, J] @ C.BASIS; inside = C.inside(pieces, I, J, 0); A, B = (np.c_[I + f, J + f] @ C.BASIS for f in (1 / 3, 2 / 3)); ia, ib = (C.inside(pieces, I + f, J + f, 1 / 3) for f in (1 / 3, 2 / 3)); x, y = (-1.95, n + 1.95), (-1.45, n * .866 + 1.75)
    see = lambda p: (p[:, 0] > x[0]) & (p[:, 0] < x[1]) & (p[:, 1] > y[0]) & (p[:, 1] < y[1]); c = np.array([k[:2] for k in corners], float) @ C.BASIS; mid = c.mean(0); ax.add_patch(plt.Polygon(mid + (c - mid) * 1.19, closed=True, facecolor="#e9f1fc", edgecolor=BLUE, lw=1.6, zorder=0))
    for d in C.A_TO_B:
        l = np.stack([A, B + np.array(d) @ C.BASIS], 1)
        for p, q in l[see(l[:, 0]) & see(l[:, 1])]: ax.plot(*np.c_[p, q], color="#d4d4d4", lw=.9, zorder=1)
    for p, i in ((A, ia), (B, ib)): ax.scatter(*p[see(p) & ~i].T, s=17, color="#9a9a9a", lw=0, zorder=2); ax.scatter(*p[see(p) & i].T, s=19, facecolor="white", edgecolor="#8a8a8a", lw=1, zorder=2)
    ax.scatter(*gap[inside].T, s=44, color=INK, lw=0, zorder=3)
    for p in c: u = (p - mid) / np.linalg.norm(p - mid); ax.text(*(p + (1.75 if u[1] < .5 else 1.45) * u), "⅓", ha="center", va="center", fontsize=17, color=INK, fontweight="bold", zorder=5, bbox=dict(boxstyle="round,pad=.12", fc="white", ec="none"))
    for k in range(3): p = (c[k] + c[k - 1]) / 2; u = (p - mid) / np.linalg.norm(p - mid); ax.text(*(p + 1.05 * u), "0", ha="center", va="center", fontsize=12.5, color=INK, zorder=5, bbox=dict(boxstyle="round,pad=.12", fc="white", ec="none"))
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")


def four(ax):
    t = np.array([[0, 0], [1, 0], [.5, .866]]); names = (("+2", "Delta⁺⁺"), ("+1", "proton, Delta⁺"), ("0", "neutron, Delta⁰"), ("−1", "Delta⁻"))
    for k, (total, name) in enumerate(names):
        o = np.array([(k % 2) * 2.35, 1.95 - (k // 2) * 1.95]); p = t + o; ax.add_patch(plt.Polygon(p, closed=True, facecolor="#e9f1fc", edgecolor=BLUE, lw=1.6, zorder=1))
        for c, (x, y) in enumerate(p):
            full = c < k; ax.scatter([x], [y], s=190 if full else 150, color=ORANGE if full else "white", edgecolor=ORANGE if full else BLUE, lw=1.6, zorder=3); dx, dy, ha = ((-.17, -.02, "right"), (.17, -.02, "left"), (.17, .06, "left"))[c]; ax.text(x + dx, y + dy, "−⅓" if full else "+⅔", ha=ha, va="center", color=INK, fontsize=12.5)
        ax.text(o[0] + .5, o[1] - .33, f"{name}:  {total}", ha="center", va="center", color=INK, fontsize=10.2)
    ax.scatter([-.36], [-.80], s=110, color=ORANGE, lw=0); ax.text(-.2, -.80, "a corner with an electron", va="center", color=SOFT, fontsize=9.3); ax.scatter([1.78], [-.80], s=100, color="white", edgecolor=BLUE, lw=1.6); ax.text(1.94, -.80, "an empty corner", va="center", color=SOFT, fontsize=9.3)
    ax.set_xlim(-.62, 3.95); ax.set_ylim(-1.0, 3.12); ax.set_aspect("equal"); ax.axis("off")


def heads(fig, items, top=.955):
    for x, title, below in items: fig.text(x, top, title, color=INK, fontsize=11.6, fontweight="bold", va="bottom"); fig.text(x, top - .013, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.38)


fig = plt.figure(figsize=(11.4, 5.75), dpi=160, facecolor="white"); a = fig.add_axes([.012, .055, .475, .755]); b = fig.add_axes([.525, .055, .465, .755]); layer(a); four(b)
heads(fig, ((.014, "Whole units only, and a third at every corner", "One layer of voxels. In the patch every unit has passed through the boundary\nfrom its voxel to a gap. The edges come out neutral, the corners do not."),
            (.531, "The same three corners with nought to three electrons", "The patch the other way round, so that an empty corner is +⅔.\nThe charges are those of the proton, the neutron and the Delta.")))
fig.text(.014, .018, "Left: calculated. Gray dots: voxels with their unit. Open dots: voxels whose unit has left. Black dots: gaps, with two units each. Right: a drawing. It gives no spin and no weight.", color=SOFT, fontsize=8.1); fig.savefig(os.path.join(HERE, "corners_of_a_patch.png"), facecolor="white"); plt.close(fig)


def knot(ax, lines, view, tones):
    """A closed line seen from one side, broken where it passes under."""
    q = np.linalg.qr(np.c_[view, np.eye(3)[:, :2]])[0]; up = q[:, 0] * np.sign(q[:, 0] @ view); e = q[:, 1]; f = np.cross(up, e); X = K.crossings(lines, np.array(view, float))
    for a, l in enumerate(lines):
        p = np.c_[l @ e, l @ f]; n = len(p); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0, append=p[:1]), axis=1))]; keep = np.ones(n, bool)
        for _, _, b, t, _ in X:
            if b == a: at = s[int(t)] + (t % 1) * (s[int(t) + 1] - s[int(t)]); d = abs(s[:-1] - at); keep &= np.minimum(d, s[-1] - d) > .12
        z = np.where(keep[:, None], p, np.nan); z = np.r_[z, z[:1]]; ax.plot(*z.T, color=tones[a], lw=3.4, solid_capstyle="round")
    ax.set_aspect("equal"); ax.axis("off"); ax.margins(.06)


fig = plt.figure(figsize=(11.4, 3.9), dpi=160, facecolor="white"); got = json.load(open(os.path.join(HERE, "knot.json")))["states"]; steps = {"(2,3)": "3 states, thirds of a turn apart", "(2,5)": "5 states, fifths of a turn apart", "Borromean rings": "16 states, in quarters of a turn", "the neutron's four rings": "40 states, in halves and tenths"}
assert got["(2,3)"]["steps"] == [3] and got["(2,5)"]["steps"] == [5] and got["Borromean rings"]["steps"] == [4, 4] and got["the neutron's four rings"]["states"] == 40 and sorted(got["the neutron's four rings"]["steps"]) == [2, 2, 10]
near = K.LONG + [np.outer(2.4 * K.s, K.OUT) + np.outer(1.7 * (1 - np.cos(K.T)), K.SIDE) + np.array([.02, .03, -.05])]
for k, (name, whose, lines, view) in enumerate((("(2,3)", "AVE-Core's electron", K.SHAPES["(2,3)"], (0., .02, 1.)), ("(2,5)", "AVE-Core's proton, as a winding", K.SHAPES["(2,5)"], (0., .02, 1.)), ("Borromean rings", "AVE-Core's proton, as three rings", K.LONG, (1., 1.02, 1.05)), ("the neutron's four rings", "AVE-Core's neutron", near, (.75, 1.5, -1.05)))):
    ax = fig.add_axes([.012 + .247 * k, .20, .235, .54]); knot(ax, lines, view, [BLUE if name == "(2,3)" else "#8c8c8c"] * 3 + [ORANGE]); x = .012 + .247 * k + .1175; fig.text(x, .135, whose, ha="center", color=INK, fontsize=10, fontweight="bold"); fig.text(x, .075, steps[name], ha="center", color=INK, fontsize=9.4)
heads(fig, ((.014, "Only the electron's knot has states in thirds", "A direction that comes back reversed when it is carried once round the line can rest in so many ways. The steps are given by the knot alone.\nThey label the knot. Seen from afar they are not a charge."),), .93)
fig.savefig(os.path.join(HERE, "knots_and_their_states.png"), facecolor="white")
