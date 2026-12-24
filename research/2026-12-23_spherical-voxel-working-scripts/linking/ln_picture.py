"""Draws one_full_twist.png: a line through a contact and a loop round it, the line with the loop added, and two lines on a handle.
The contact is drawn with the standard formula for the four-port net's surface; the counts under the panels are read from the saved outputs in this folder. Usage: ln_picture.py <folder>"""
import json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

folder = sys.argv[1]
wind = {tuple(r[0]): r[1:] for r in json.load(open(os.path.join(folder, "wind_four_14.json")))["times round (neck, ring), full twists, sign: all handles alike"]}
assert wind[(1, 1)] == [1, -1] and wind[(2, 3)] == [6, 1]

INK, SOFT, LINE, LOOP = "#191919", "#666666", np.array([37, 125, 224]) / 255, np.array([244, 114, 48]) / 255
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
AXIS = unit(np.array([1., 1, 1])); U = unit(np.cross(AXIS, [0, 0, 1.])); V = np.cross(AXIS, U)


def neck(theta, s):
    """The point of the surface at angle theta round the contact's axis and distance s along it."""
    theta, s = np.broadcast_arrays(np.asarray(theta, float), np.asarray(s, float))
    ray = np.cos(theta)[..., None] * U + np.sin(theta)[..., None] * V
    base = np.pi / 4 * np.ones(3) + s[..., None] * AXIS
    f = lambda r: (lambda x: np.cos(x).prod(-1) + np.sin(x).prod(-1))(base + r[..., None] * ray)
    low, high = np.zeros(theta.shape), np.full(theta.shape, 2.6)
    grid = np.linspace(0, 2.6, 131)
    seen = np.stack([f(np.full(theta.shape, g)) for g in grid]) < 0          # the first place along the ray where the voxel's inside ends
    k = np.where(seen.any(0), seen.argmax(0), len(grid) - 1)
    low, high = grid[np.maximum(k - 1, 0)], grid[k]
    for _ in range(40):
        middle = (low + high) / 2
        inside = f(middle) > 0
        low, high = np.where(inside, middle, low), np.where(inside, high, middle)
    return base + low[..., None] * ray


def handle(p, q, size=1., thick=.42):
    """The point of a ring-shaped surface at angle p the short way round and q the long way."""
    p, q = np.broadcast_arrays(np.asarray(p, float), np.asarray(q, float))
    return np.stack([(size + thick * np.cos(p)) * np.cos(q), (size + thick * np.cos(p)) * np.sin(q), thick * np.sin(p)], -1)


def outward(f, a, b, h=1e-4):
    return unit(np.cross(f(a + h, b) - f(a - h, b), f(a, b + h) - f(a, b - h)))


def band(f, a, b, width, colour, sign, lift=.02):
    """A ribbon lying on the surface along the line (a, b), as small four-sided pieces."""
    x, n = f(a, b), sign * outward(f, a, b)
    side = unit(np.cross(n, np.gradient(x, axis=0)))
    left, right = x + width * side + lift * n, x - width * side + lift * n
    return [(np.array([left[k], left[k + 1], right[k + 1], right[k]]), n[k], colour, 1., lift) for k in range(len(a) - 1)]


def sheet(f, a, b, sign, colour, alpha):
    A, B = np.meshgrid(a, b, indexing="ij")
    x, n = f(A, B), sign * outward(f, A, B)
    return [(np.array([x[i, j], x[i + 1, j], x[i + 1, j + 1], x[i, j + 1]]), n[i, j], colour, alpha, 0.) for i in range(len(a) - 1) for j in range(len(b) - 1)]


def draw(ax, pieces, view, up):
    """Four layers: the far side of the surface, ribbons on it, the near side, ribbons on it. Shaded by a lamp near the eye."""
    e3 = unit(np.array(view, float))
    e1 = unit(np.cross(up, e3))
    e2 = np.cross(e3, e1)
    lamp = unit(e3 + .35 * e2 - .35 * e1)
    layer = lambda p: 2 * (p[1] @ e3 > 0) + (p[4] > 0)
    pieces = sorted(pieces, key=lambda p: (layer(p), (p[0] @ e3).mean() + 2 * p[4]))
    flat = [np.c_[p[0] @ e1, p[0] @ e2] for p in pieces]
    light = [.62 + .38 * abs(p[1] @ lamp) for p in pieces]
    colours = [(*np.clip(np.array(p[2]) * l, 0, 1), p[3]) for p, l in zip(pieces, light)]
    ax.add_collection(PolyCollection(flat, facecolors=colours, edgecolors=colours, linewidths=.15))
    allx = np.concatenate(flat)
    ax.set_xlim(allx[:, 0].min(), allx[:, 0].max())
    ax.set_ylim(allx[:, 1].min(), allx[:, 1].max())
    ax.set_aspect("equal")
    ax.axis("off")


def straight(ax, twists):
    """A straight ribbon with a given number of full twists; its two faces have two shades."""
    x = np.linspace(0, 1, 1201)
    a = 2 * np.pi * twists * x
    high = .045 * np.cos(a)
    for k in range(len(x) - 1):
        face = LINE if np.sin((a[k] + a[k + 1]) / 2 + np.pi / 2) >= 0 else LINE * .45 + .55
        ax.fill([x[k], x[k + 1], x[k + 1], x[k]], [high[k], high[k + 1], -high[k + 1], -high[k]], color=face, lw=.2)
    ax.set_xlim(-.01, 1.01)
    ax.set_ylim(-.06, .06)
    ax.axis("off")


GREY = np.array([.90, .92, .95])
turn = np.linspace(0, 2 * np.pi, 97)
along = np.linspace(-.80, .80, 61)
t = np.linspace(-.80, .80, 500)
ease = lambda x: np.clip((x + .58) / 1.16, 0, 1)
smooth = lambda x: ease(x) ** 2 * (3 - 2 * ease(x))
START = 1.25
sign_of = lambda f, a, b, middle: 1 if outward(f, np.array([a]), np.array([b]))[0] @ (f(a, b) - middle) > 0 else -1
SIGN = sign_of(neck, START, 0., np.pi / 4 * np.ones(3))
RSIGN = sign_of(handle, 0., 0., np.array([1., 0, 0]))
body = sheet(neck, turn, along, SIGN, GREY, .62)
ring = sheet(handle, np.linspace(0, 2 * np.pi, 49), np.linspace(0, 2 * np.pi, 121), RSIGN, GREY, .62)
way = np.linspace(0, 2 * np.pi, 900)
round_ = np.linspace(0, 2 * np.pi, 400)
eye, up = U * .75 + V * 1.0 + AXIS * .30, AXIS
above, top = (0, -.72, .75), (0, 0, 1)
shows = [
    (body + band(neck, np.full(500, START), t, .10, LINE, SIGN) + band(neck, round_, np.zeros(400), .06, LOOP, SIGN, .012), eye, up,
     "A line through a contact,\nand a loop round it", 0, "The line lies flat. No twist:\nit counts plus."),
    (body + band(neck, START + 2 * np.pi * smooth(t), t, .10, LINE, SIGN), eye, up,
     "The loop added\nto the line", 1, "Pulled straight, the ribbon has\none full twist: minus."),
    (ring + band(handle, way + .4, way, .065, LINE, RSIGN), above, top,
     "A line once each way\nround a handle", wind[(1, 1)][0], "One full twist: minus."),
    (ring + band(handle, 3 * way + .4, 2 * way, .065, LINE, RSIGN), above, top,
     "Twice one way and three times\nthe other, the (2,3)", wind[(2, 3)][0], "Six full twists: plus."),
]
fig = plt.figure(figsize=(12.6, 4.5), dpi=170, facecolor="white")
for n, (pieces, view, high, head, twists, foot) in enumerate(shows):
    left = .012 + .25 * n
    draw(fig.add_axes((left, .30, .222, .52)), pieces, view, high)
    fig.text(left, .965, head, color=INK, fontsize=11, fontweight="bold", va="top", linespacing=1.3)
    straight(fig.add_axes((left, .195, .222, .06)), twists)
    fig.text(left, .155, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(folder, "one_full_twist.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
