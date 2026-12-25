"""A look ahead, added after: the strand of section 9DI on the net with three ports, and what a mirror does to a strand's hand.

A strand's equations on one sheet: a store M on each voxel, plus one hop through every port, -(TZ - i TX s.e) for a port that points along e, with
TZ and TX in the two inside states and s the spin. From sheet to sheet: c times the same hops, and w TZ TX. All as in ../coat/coat_tests.py; only
the net is another one. On a net with z ports a wave that runs in step is in balance where M = z + 2 z c.

hand     does a mirror through a voxel's middle turn a strand on the four-port net into itself, or into the one with the other hand? Has a voxel
         with three ports such a mirror?
three    a half strand on the three-port net and one on its mirror image: how many light waves, of which hand, how fast in which direction, and
         whether they lie at the top of the half-filled sea. The cut's twin is left in and named.
Writes <task>.json into out/."""
import itertools, json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import E4, HAND, SG, TZ, coat                # noqa: E402

I2, X, Z = np.eye(2), np.array([[0., 1], [1, 0]]), np.diag([1., -1])


class Three:
    """The net with three ports, contacts of length one, or its mirror image."""

    def __init__(self, sign=1):
        at = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8 * sign
        self.cell = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / 2
        self.links = []
        for i, j in itertools.product(range(4), repeat=2):
            for n in itertools.product(range(-3, 4), repeat=3):
                e = at[j] + np.array(n) @ self.cell - at[i]
                if abs(np.linalg.norm(e) - 2 ** .5 / 4) < 1e-9:
                    self.links.append((i, j, e / np.linalg.norm(e)))
        assert len(self.links) == 12
        self.G = 2 * np.pi * np.linalg.inv(self.cell * 2 ** 1.5).T

    def hops(self, ks):
        H = np.zeros((len(ks), 16, 16), complex)
        for i, j, e in self.links:
            H[:, 4 * i:4 * i + 4, 4 * j:4 * j + 4] += np.exp(1j * ks @ e)[:, None, None] * -(np.kron(Z, I2) - 1j * np.kron(X, np.tensordot(e, SG, 1)))
        return H

    def strand(self, M, ks, c=.1, w=.5):
        ks = np.atleast_2d(ks)
        n, hp = len(M), self.hops(ks)
        tz, step = np.kron(np.eye(4), np.kron(Z, I2)), np.kron(np.eye(4), np.kron(Z @ X, I2))
        H = np.zeros((len(ks), 16 * n, 16 * n), complex)
        for l in range(n):
            H[:, 16 * l:16 * l + 16, 16 * l:16 * l + 16] = M[l] * tz + hp
        for l in range(n - 1):
            H[:, 16 * l:16 * l + 16, 16 * l + 16:16 * l + 32] = T = c * hp + w * step
            H[:, 16 * l + 16:16 * l + 32, 16 * l:16 * l + 16] = np.conj(np.swapaxes(T, -1, -2))
        return H


def hand():
    n = np.array([0, 1, -1]) / 2 ** .5                       # this mirror keeps two ports of the four and swaps the other two
    flip = np.eye(3) - 2 * np.outer(n, n)
    kept = lambda ports: all(min(np.linalg.norm(flip @ e - f) for f in ports) < 1e-9 for e in ports)
    assert kept(E4)
    U = np.kron(I2, np.kron(Z, 1j * np.tensordot(n, SG, 1)))
    rng = np.random.default_rng(3)
    ks, M = rng.normal(size=(40, 3)), np.linspace(5.4, 4, 6)
    big = np.kron(np.eye(6), U)
    a = big @ coat(6, M, .1, .5, ks @ flip) @ big.conj().T
    net, best = Three(), 0
    for i in range(4):                                       # only four mirrors keep a voxel's three ports: the plane they lie in, and one through each port
        first = [e for a_, _, e in net.links if a_ == i]
        second = [e + f for a_, b, e in net.links if a_ == i for c_, _, f in net.links if c_ == b and np.linalg.norm(e + f) > 1e-9]
        planes = [np.cross(first[0], first[1])] + [p - q for p, q in itertools.combinations(first, 2)]
        for m in planes:
            F = np.eye(3) - 2 * np.outer(m, m) / (m @ m)
            holds = lambda shell: all(min(np.linalg.norm(F @ e - f) for f in shell) < 1e-6 for e in shell)
            assert holds(first)
            best += holds(second)
    return {"four ports, mirrored strand against the strand with its through step turned round": float(abs(a - coat(6, M, .1, -.5, ks)).max()), "against the strand itself": float(abs(a - coat(6, M, .1, .5, ks)).max()), "mirrors that keep a three-port voxel's ports": 4 * 4, "of these, keep its neighbors' ports too": int(best)}


def three(n=60, far=4.05):
    """The store falls from `far` deep in the voxel to 3 at the cut, as one over the radius; sheets thick enough that n of them reach that far."""
    M = 1 / np.linspace(1 / far, 1 / 3, n)
    out = {"sheets": n, "stores": [float(M[0]), float(M[-1])], "store passes 3.6 at sheet": float(np.interp(-3.6, -M, np.arange(1, n + 1)))}
    for name, sign, w in (("three ports", 1, .5), ("mirror image, other hand", -1, -.5), ("mirror image, same hand", -1, .5)):
        net = Three(sign)
        e, V = np.linalg.eigh(net.strand(M, np.zeros(3), w=w)[0])
        light = np.argsort(abs(e))[:4]
        P = V[:, light]
        x = np.repeat(np.arange(1, n + 1), 16)
        where, R = np.linalg.eigh(P.conj().T @ (x[:, None] * P))
        P = P @ R
        q, half, twin = .01, P[:, :2], P[:, 2:]
        S = [np.kron(np.eye(8 * n), s) for s in SG]
        rows = {}
        for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, -1, 1], [1, 2, 3]):
            d = np.array(d) / np.linalg.norm(d)
            H = net.strand(M, q * d, w=w)[0]
            for who, Q in (("half", half), ("twin", twin)):
                spin = sum(d[i] * S[i] for i in range(3))
                h = Q.conj().T @ H @ Q
                v = np.linalg.eigvalsh(h)
                rows.setdefault(who, []).append([float((v[1] - v[0]) / 2 / q), float(np.sign(np.trace(h @ (Q.conj().T @ spin @ Q)).real))])
        out[name] = {"levels nearest the middle": np.sort(abs(e))[:6].tolist(), "places": where.tolist(), "half: speed by direction, and its hand": rows["half"], "twin at the cut: the same": rows["twin"]}
    # is the middle the top of the sea? all over the zone, on fewer sheets
    net, m = Three(), 14
    M = np.linspace(3.9, 3, m)
    u = (np.arange(6) + .5) / 6 - .5
    ks = np.array(list(itertools.product(u, repeat=3))) @ net.G
    e = np.concatenate([np.linalg.eigvalsh(net.strand(M, k)) for k in np.array_split(ks, 24)])
    out["half-filled sea, %d sheets, %d waves" % (m, len(ks))] = {"highest filled": float(e[:, 8 * m - 1].max()), "lowest empty": float(e[:, 8 * m].min())}
    return out


if __name__ == "__main__":
    r = globals()[sys.argv[1]]()
    json.dump(r, open(os.path.join(HERE, "out", sys.argv[1] + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
