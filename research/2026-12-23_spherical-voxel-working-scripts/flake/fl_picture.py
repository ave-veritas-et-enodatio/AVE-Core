"""Draws flake_in_a_mess.png: one worked flake with nothing in order around it and the charges at its corners, and why one quark with one antiquark needs a ring that cannot have its spare ports up and down in turn.
Usage: fl_picture.py"""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import fl_flake as F

HERE = os.path.dirname(os.path.abspath(__file__)); INK, SOFT, BLUE, ORANGE = "#191919", "#666666", "#257de0", "#f47230"; plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10}); N, DRAW = 12, 1


def mess(ax):
    """The worked draw itself. The strength of each hop between voxels is the width of its line; places outside are drawn moved at random."""
    stored = next(x for x in json.load(open(os.path.join(HERE, "outside_%d_24.json" % N)))["each"] if x["draw"] == DRAW); (H, _), fixed, place, c, turn, (A, B) = F.matrices("outside", N, 1000 * DRAW + stored["draws passed over"]); n = A * B; r = np.random.default_rng(3); pieces, _ = F.th.shapes(N)["triangle"]; I, J = (a.ravel() for a in np.meshgrid(np.arange(A) - 5, np.arange(B) - 5, indexing="ij"))
    own = np.concatenate([F.th.inside(pieces, I, J, 0)] * 2 + [F.th.inside(pieces, I + f, J + f, 1 / 3) for f in (1 / 3, 2 / 3)]); far = np.where(own, 0, 1.)[:, None]; q = place + far * r.normal(0, .16, place.shape); mid = c.mean(0); x, y = (-2.6, N + 2.6), (-2.0, N * .866 + 2.3); see = lambda p: (p[..., 0] > x[0]) & (p[..., 0] < x[1]) & (p[..., 1] > y[0]) & (p[..., 1] < y[1])
    ax.add_patch(plt.Polygon(mid + (c - mid) * 1.1, closed=True, facecolor="#e9f1fc", edgecolor=BLUE, lw=1.6, zorder=0)); K = H.tocoo()
    for a, b, t in zip(K.row, K.col, abs(K.data)):
        if a >= 3 * n > b >= 2 * n and t > 0 and np.linalg.norm(place[a] - place[b]) < 1: p = q[[a, b]]; ax.plot(*p.T, color="#cfcfcf", lw=.5 + 9 * t * (.5 if own[a] and own[b] else 1), zorder=1) if see(p).all() else None
    v = np.arange(4 * n) >= 2 * n; there = v & (fixed > 0) & see(q); ax.scatter(*q[there & ~own].T, s=13, color="#9a9a9a", lw=0, zorder=2); ax.scatter(*q[there & own].T, s=13, facecolor="white", edgecolor="#8a8a8a", lw=.8, zorder=2); ax.scatter(*place[:n][own[:n]].T, s=24, color=INK, lw=0, zorder=3)
    for p, z in zip(c, stored["charges"]): u = (p - mid) / np.linalg.norm(p - mid); ax.text(*(p + (1.75 if u[1] < .5 else 1.35) * u), "%.3f" % z, ha="center", va="center", fontsize=13.5, color=INK, fontweight="bold", zorder=5, bbox=dict(boxstyle="round,pad=.15", fc="white", ec="none"))
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")


def ring(ax, m, o, size):
    """A ring of m voxels with their spare ports up and down in turn, as far as that goes."""
    t = math.pi / 2 + 2 * math.pi * np.arange(m) / m; p = np.c_[np.cos(t), np.sin(t)] * size + o; ax.plot(*np.r_[p, p[:1]].T, color="#b5b5b5", lw=2.2, zorder=1)
    for k, (a, b) in enumerate(p):
        stuck = m % 2 and k == m - 1; ax.scatter([a], [b], s=620, color="white", edgecolor=ORANGE if stuck else BLUE, lw=2, zorder=2); ax.text(a, b - .01, "?" if stuck else ("↑", "↓")[k % 2], ha="center", va="center", fontsize=16, fontweight="bold", color=INK, zorder=3)


fig = plt.figure(figsize=(11.4, 5.75), dpi=160, facecolor="white"); a = fig.add_axes([.012, .055, .475, .77]); b = fig.add_axes([.525, .055, .465, .75]); mess(a); ring(b, 6, np.array([1.25, 1.45]), 1.0); ring(b, 3, np.array([4.35, 1.3]), .82)
b.text(1.25, -.25, "Six to a ring, as in the layer:\nup and down in turn fits", ha="center", va="top", color=INK, fontsize=10.4, linespacing=1.4); b.text(4.35, -.25, "Three to a ring:\nthe last can be neither", ha="center", va="top", color=INK, fontsize=10.4, linespacing=1.4); b.set_xlim(-.2, 5.7); b.set_ylim(-1.15, 3.0); b.set_aspect("equal"); b.axis("off")
for x, title, below in ((.014, "A mess all round, and the corners keep their thirds", "A flake 12 voxels to a side. Outside it every link is drawn by chance and three in ten\nvoxels are left out. The miss shrinks as the flake grows."), (.531, "One quark with one antiquark needs a ring of three", "Each voxel of the layer has a spare port, up or down (arrows), and neighbors\ntake turns. Without such a ring no flake has just one corner of each kind.")): fig.text(x, .955, title, color=INK, fontsize=11.6, fontweight="bold", va="bottom"); fig.text(x, .942, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.38)
fig.text(.014, .018, "Left: worked, except that the places outside are drawn moved. Gray dots: voxels with their unit. Open dots: voxels whose unit has left. Black dots: gaps, two units each. Right: a drawing.", color=SOFT, fontsize=8.1); fig.savefig(os.path.join(HERE, "flake_in_a_mess.png"), facecolor="white")
