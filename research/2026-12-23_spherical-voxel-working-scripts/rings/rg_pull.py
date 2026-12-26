"""Two ends on one voxel save what their two halves cost, 1.5 hops. Is that enough to gather pairs and spoil the light electron? (Added after Q2124)

Usage: rg_pull.py
The table of the electron's steps and half-turned pairs on Kelvin's foam at the price where it is light (section 9PJ). A pull between two ends
with opposite halves on one voxel gathers pairs by itself only above U_c, 1 / U_c = the mean over all waves of 1 / 2E (one kind of end; the
same number for an electron and a positron). Also: how often an end is found on a voxel in that vacuum, and so what the pull adds to the
price, which is set by hand anyway. Steps are the unit, 194 J at 3.5e-29 m.
"""
import itertools

import numpy as np

from rg_common import JOULE_HOP, save, te

STEP = 194.
HEX = [np.array(w) / 2 for w in itertools.product((-1, 1), repeat=3)]
SQUARE = [s * np.eye(3)[a] for a in range(3) for s in (1, -1)]


def table(six, four, m):
    g = ((np.arange(m) + .5) / m - .5) * 4 * np.pi
    k = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    steps = sum(t * np.cos(k @ w) for t, ways in ((six, HEX), (four, SQUARE)) for w in ways)
    turned = sum(t * np.sin(k @ w)[:, None] * w / np.linalg.norm(w) for t, ways in ((six, HEX), (four, SQUARE)) for w in ways)
    price = 8 * six + 6 * four
    E = np.sqrt((price - steps) ** 2 + (turned ** 2).sum(1))
    return dict(price=price, gathers_above=float(1 / np.mean(1 / (2 * E))), ends_a_voxel_for_each_half=float((1 - (price - steps) / E).mean() / 2))


def main():
    f = te.Foam(*te.kelvin(2))
    seams = np.asarray(abs(f.d1).sum(0)).ravel()
    six, four = (float(f.area[seams == k][0] / f.area.mean()) for k in (6, 4))
    pull, out = 1.5 * JOULE_HOP / STEP, []
    for name, t in (("alike", (1., 1.)), ("by area", (six, four))):
        for m in (24, 48):
            r = dict(walls=name, waves=m ** 3, pull=pull, pull_J=1.5 * JOULE_HOP, **table(*t, m))
            r["added_to_the_price"] = -pull * r["ends_a_voxel_for_each_half"]
            out.append(r)
            print("walls %-7s %6d waves: pull %.2f steps (%.0f J); pairs gather above %.1f steps; an end of each half on %.3f of the voxels, which takes %.2f steps off the price of %.1f" % (
                name, m ** 3, pull, r["pull_J"], r["gathers_above"], r["ends_a_voxel_for_each_half"], -r["added_to_the_price"], r["price"]))
    save("pull.json", out)


if __name__ == "__main__":
    main()
