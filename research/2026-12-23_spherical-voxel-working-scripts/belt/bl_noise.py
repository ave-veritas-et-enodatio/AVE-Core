"""Q2062: does light's noise part the belt's two electrons on the cubic net?

A box of 8 x 8 x 8 voxels with half a turn round every square and a weight: a level up on every other voxel, down on the rest.
Four states then lie lowest above the middle: two directions of spin for each of two electrons. One wave of light is given off and
taken up again, with all levels in between and the filled ones barred, and the still field between charges is added.
Smooth time, Planck's constant and light's speed one, lengths in voxels, 1/137 put in.
"""
import itertools

import bl_common as bl
import numpy as np

ALPHA = 1 / 137.035999


def belt_signs(net):
    x, y = np.rint(net.places[net.ends[:, 0]]).astype(int)[:, :2].T
    axis = np.argmax(np.abs(net.way), axis=1)
    return np.where(axis == 0, 1., np.where(axis == 1, (-1.) ** x, (-1.) ** (x + y)))


def crystal_box(m):
    """The cubic net without its list of squares, which is not needed here."""
    pts = np.array(list(itertools.product(range(m), repeat=3)), float)
    n, code = len(pts), np.array([m * m, m, 1])
    ends, way = [], []
    for a in range(3):
        e = np.eye(3)[a]
        ends.append(np.stack([np.arange(n), (((pts + e) % m) @ code).astype(int)], 1)), way.append(np.tile(e, (n, 1)))
    net = bl.Net(n, float(m), np.vstack(ends), np.vstack(way), None, np.full(3 * n, .5))     # a hop of a half gives light's speed
    net.places = pts
    return net


def shift_of_rest(net, sign, weight, twist, grip=None, extra=None):
    """What light's noise adds to the four states at rest, as a table, with the still field and the moving waves apart."""
    m = int(net.side)
    even = (-1.) ** np.rint(net.places).sum(1)
    net.level = weight * even
    H = bl.table(net, sign.astype(complex), twist[None])[0]
    if extra is not None:
        H = H + extra
    e, v = np.linalg.eigh(H)
    up = v[:, net.n // 2:net.n // 2 + 4]
    rest = e[net.n // 2:net.n // 2 + 4]
    q = np.array(list(itertools.product(range(m), repeat=3))) * 2 * np.pi / m
    q = q[1:]
    s = 2 * np.sin(q / 2)
    w = np.linalg.norm(s, axis=1)
    e2 = 4 * np.pi * ALPHA
    f = (np.arange(net.n) < net.n // 2).astype(float)
    still, moving = np.zeros((4, 4), complex), np.zeros((4, 4), complex)
    i, j = net.ends.T
    axis = np.argmax(np.abs(net.way), axis=1)
    hop = -net.hop * sign * np.exp(1j * net.way @ twist)
    grip = np.ones(len(i)) if grip is None else grip
    for a in range(len(q)):
        wave = np.exp(1j * net.places @ q[a])
        A = v.conj().T @ (wave[:, None] * up)
        still += e2 / w[a]**2 / net.n * (A.conj().T * (.5 - f)) @ A
        # two waves of light across the way it runs, a wall takes the phase of its middle
        t = np.linalg.svd((s[a] / w[a])[None])[2][1:]
        mid = np.exp(1j * (net.places[i] + net.way / 2) @ q[a]) * grip
        for pol in t:
            x = 1j * hop * mid * pol[axis]                       # what the wave does to a crossing from i to j
            V = np.zeros((net.n, 4), complex)
            np.add.at(V, j, x[:, None] * up[i])
            np.add.at(V, i, -(hop.conj() * mid * pol[axis] * 1j)[:, None] * up[j])
            A = v.conj().T @ V
            d = (1 - f) / (rest.mean() - e - w[a]) + f / (rest.mean() - e + w[a])
            moving += e2 / (2 * w[a]) / net.n * (A.conj().T * d) @ A
    return rest, still, moving


if __name__ == "__main__":
    rng = np.random.default_rng(62)
    net = crystal_box(8)
    sign = belt_signs(net)
    twist = np.zeros(3)                                          # with 8 voxels a side the resting wave, a quarter turn a voxel, fits the box
    for weight in (.05, .2):
        for what in ("light as it is", "each wall gripped by light unevenly, 0.7 to 1.3, for comparison"):
            grip = None if what.startswith("light") else rng.uniform(.7, 1.3, len(net.ends))
            rest, still, moving = shift_of_rest(net, sign, weight, twist, grip)
            both = np.linalg.eigvalsh(still + moving)
            print("weight %.2f, %s: four states at rest at %.6f, apart by %.1e; noise moves them by %.6f on average (still field %.6f, waves %.6f) and parts them by %.1e of that" %
                  (weight, what, rest.mean(), np.ptp(rest), both.mean(), np.linalg.eigvalsh(still).mean(), np.linalg.eigvalsh(moving).mean(), np.ptp(both) / abs(both.mean())), flush=True)
