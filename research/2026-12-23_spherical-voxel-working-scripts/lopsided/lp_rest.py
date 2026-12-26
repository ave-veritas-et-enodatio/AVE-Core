"""Added after the tests: an electron at rest on Kelvin's foam in each filling. How heavy, how many alike, and which mirror sign.

Three fillings, each with the inside that its own cause gives it: in quadrature and plain (like signs) from a voxel that both wires share,
at 1.3 times the least pull; the right sign from a voxel that turns along, at 14 steps. Each is then made weaker or stronger as a whole.
Its strength is the root of its mean square for each row, in steps. The mirror: both ends of a pair at rest are turned inside out together.
Usage: lp_rest.py quadrature | like | right"""
import sys
import time

import numpy as np

import lp_common as lp
import lp_far as far

PRICE = far.PRICE


class Rest:
    def __init__(self, net, kinds):
        self.over = kinds.over
        self.one = net.fold(net.places.table(PRICE, tie=(0., 0.), wires=(1,))).at()

    def table(self, Y):
        return np.block([[self.one, Y], [Y.conj().T, -self.one]])

    def mirror(self, Y):
        """The mirror through the voxel's middle: wire 1 goes to wire 2 and back. Wire 2's own phase is free and is set so that the tie stays."""
        A, n = self.over, len(Y)
        back = A.conj().T @ Y.conj().T @ A.conj().T                              # what the mirror makes of the tie, but for that phase
        f = np.vdot(back, Y)
        f = f / abs(f) if abs(f) > 1e-9 else 1.
        Q = np.zeros((2 * n, 2 * n), complex)
        Q[:n, n:], Q[n:, :n] = f * A.conj().T, A
        sq = (Q @ Q)[0, 0]
        Q = Q / np.sqrt(sq + 0j)                                                 # the mirror twice is nothing at all
        H = self.table(Y)
        return Q, max(np.abs(Q @ H @ Q.conj().T - H).max(), np.abs(Q @ Q - np.eye(2 * n)).max())

    def look(self, Y):
        e, v = np.linalg.eigh(self.table(Y))
        m = len(e) // 2
        up, low = np.nonzero(np.abs(e - e[m]) < 1e-6)[0], np.nonzero(np.abs(e - e[m - 1]) < 1e-6)[0]
        row = {"weight, steps": e[m], "ends alike": len(up)}
        Q, row["mirror, miss"] = self.mirror(Y)
        signs = [np.linalg.eigvals(v[:, q].conj().T @ Q @ v[:, q]) for q in (up, low)]
        row["mirror signs of an end and of the filled level, off from plus or minus one"] = max(np.abs(np.abs(s.real) - 1).max() for s in signs)
        pairs = np.outer(signs[0].real, signs[1].real).ravel()
        row["pairs at rest, mirror sign odd and even"] = [int((pairs < -.99).sum()), int((pairs > .99).sum())]
        return row


def main():
    which = sys.argv[1]
    net = lp.Net("kelvin", 4)
    kinds = far.Kinds(net)
    rest = Rest(net, kinds)
    ss = np.outer(net.sign, net.sign)
    if which == "right":
        W, kind = -14. * np.tile(net.x @ net.x.T, (2, 2)) * ss, "right"
    else:
        W, kind = 1.3 * net.first(PRICE, net.shared("voxel"))[0] * ss, {"quadrature": "image", "like": "like"}[which]
    rng = np.random.default_rng(4)
    noise = rng.normal(size=ss.shape) + 1j * rng.normal(size=ss.shape)
    t0 = time.time()
    E, Y, _, left, _ = far.Vacuum(net, W).settle(W * noise, kinds.keep(kind), rounds=250)
    size = np.sqrt((np.abs(Y) ** 2).sum() / len(Y))
    out = {"energy where it settles, steps a voxel": E, "strength where it settles, steps": size, "still to win": left, "as it settles": rest.look(Y)}
    for F in np.arange(0, 12.01, .125):
        out["%.3f" % F] = rest.look(Y / size * F)
    print(which, E, size, left, "%.0f s" % (time.time() - t0))
    for q in ("0.000", "0.500", "1.000", "as it settles", "3.000", "6.000", "12.000"):
        print(which, q, out[q])
    lp.save("rest_%s.json" % which, out)


if __name__ == "__main__":
    main()
