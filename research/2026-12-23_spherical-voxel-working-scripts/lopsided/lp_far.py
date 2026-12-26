"""Q2077 and Q2078: how far a filling goes on Kelvin's foam, and which kind lies lowest.

The tie is worked out until it repeats itself, always downhill (optimal damping). The shared part acts inside one voxel, so the tie is one
table of 48 rows and columns, the same for all waves. Kinds that point nowhere are those that the foam's 24 turns leave alone. Of these
  right       keeps its look in a film run backwards and gives electron and positron the measured mirror sign
  right late  the same a quarter beat late: a film run backwards turns it into its opposite
  image       each place with its own image, in quadrature with every level
  like        keeps its look in the film and gives the wrong mirror sign
Usage: lp_far.py turning <strength> <waves along an edge> | dear <pull over the least> <waves along an edge>"""
import itertools
import sys
import time

import numpy as np

import lp_common as lp

jo = lp.jo
PRICE = 6.5


def half_turn_matrix(R):
    """The turn R of space as it acts on a lean (up to one sign)."""
    K = np.array([[R[0, 0] - R[1, 1] - R[2, 2], R[0, 1] + R[1, 0], R[0, 2] + R[2, 0], R[2, 1] - R[1, 2]],
                  [R[0, 1] + R[1, 0], R[1, 1] - R[0, 0] - R[2, 2], R[1, 2] + R[2, 1], R[0, 2] - R[2, 0]],
                  [R[0, 2] + R[2, 0], R[1, 2] + R[2, 1], R[2, 2] - R[0, 0] - R[1, 1], R[1, 0] - R[0, 1]],
                  [R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1], np.trace(R)]]) / 3
    x, y, z, w = np.linalg.eigh(K)[1][:, -1]
    return w * np.eye(2) - 1j * (x * jo.PAULI[0] + y * jo.PAULI[1] + z * jo.PAULI[2])


class Kinds:
    def __init__(self, net):
        self.net = net
        n, x, z = net.n, net.x, net.z
        o = jo.other(z)
        self.turns = []
        for perm in itertools.permutations(range(3)):
            for s in itertools.product((1, -1), repeat=3):
                R = np.zeros((3, 3))
                R[range(3), perm] = s
                if np.linalg.det(R) < 0:
                    continue
                U = half_turn_matrix(R)
                to = np.array([np.argmin(np.linalg.norm(x - R @ q, axis=1)) for q in x])
                D = np.zeros((2 * n, 2 * n), complex)
                D[to, range(n)] = jo.over(z[to], z @ U.T)
                D[n + to, n + np.arange(n)] = jo.over(o[to], o @ U.T)
                self.turns.append(D)
        far = np.array([np.argmin(np.linalg.norm(x + q, axis=1)) for q in x])
        r = np.arange(n)
        self.over = np.zeros((2 * n, 2 * n), complex)                # a table that turns wire 1 upside down and the waves round
        self.over[r, n + far] = -1j * jo.over(z, o[far])
        self.over[n + r, far] = 1j * jo.over(o, z[far])

    def check(self):
        """The foam's turns and the upside-down table on wire 1 at some waves: worst miss."""
        t = self.net.fold(self.net.places.table(PRICE, tie=(0., 0.), wires=(1,)))
        k = np.array([.3, .1, -.2])
        H = t.at(k)
        miss = []
        for D in self.turns:
            back = [np.abs(D @ H @ D.conj().T - t.at(R @ k)).max() for R in self.rotations()]
            miss.append(min(back))
        return max(miss), np.abs(self.over @ H @ self.over.conj().T + t.at(-k)).max()

    @staticmethod
    def rotations():
        out = []
        for perm in itertools.permutations(range(3)):
            for s in itertools.product((1, -1), repeat=3):
                R = np.zeros((3, 3))
                R[range(3), perm] = s
                if np.linalg.det(R) > 0:
                    out.append(R)
        return out

    def nowhere(self, Y):
        return sum(D @ Y @ D.conj().T for D in self.turns) / len(self.turns)

    def film(self, Y):
        return -self.net.trade(Y.T)

    def flip(self, Y):
        return self.over.conj().T @ Y @ self.over

    def keep(self, kind):
        """A projection on one kind that points nowhere."""
        f, g = {"right": (1, 1), "right late": (-1, -1), "image": (-1, 1), "like": (1, -1)}[kind]

        def p(Y):
            Y = self.nowhere(Y)
            Y = (Y + f * self.film(Y)) / 2
            return (Y + g * self.flip(Y)) / 2
        return p

    def shares(self, Y):
        """Shares of a tie's strength (squared): what points nowhere, what points one way, and what the film keeps."""
        size = np.linalg.norm(Y) ** 2
        part = lambda y: np.linalg.norm(y) ** 2 / size
        arrow = sum(np.trace(R) * D @ Y @ D.conj().T for R, D in zip(self.rotations(), self.turns)) * 3 / len(self.turns)
        return {"points nowhere": part(self.nowhere(Y)), "points one way, as an arrow does": part(arrow), "kept by the film": part(Y + self.film(Y)) / 4}


class Vacuum:
    def __init__(self, net, W):
        """W: pull between every two of the 48 kinds, plus or minus."""
        self.net, self.W = net, W
        self.H1 = net.free + PRICE * np.diag(net.sign)
        self.nil = 2 * np.minimum(np.linalg.eigvalsh(self.H1), 0).sum() / net.nk

    def fill(self, Y):
        m = 2 * self.net.n
        H = np.zeros((self.net.nk, 2 * m, 2 * m), complex)
        H[:, :m, :m], H[:, m:, m:] = self.H1, -self.H1
        H[:, :m, m:], H[:, m:, :m] = Y, Y.conj().T
        e, v = np.linalg.eigh(H)
        f = v[:, :, :m]
        P = -(f[:, :m] @ f[:, m:].conj().transpose(0, 2, 1)).mean(0)
        free = e[:, :m].sum() / self.net.nk + 2 * np.vdot(Y, P).real - self.nil
        return P, free, e

    def settle(self, Y, keep=None, rounds=300, tol=1e-6):
        """Downhill from the tie Y until it stands. Returns the energy a voxel, the tie, the levels, what was still to win and the rounds."""
        keep = keep or (lambda Y: Y)
        P, free, e = self.fill(keep(Y))
        for i in range(rounds):
            P2, free2, e = self.fill(keep(self.W * P))
            d = P2 - P
            slope = free2 - free - 2 * np.vdot(self.W * P, d).real
            bend = -(self.W * np.abs(d) ** 2).sum()
            step = 1. if bend <= 0 else min(1., -slope / (2 * bend))
            P, free = P + step * d, free + step * (free2 - free)
            if i > 5 and abs(slope) < tol:
                break
        return free - (self.W * np.abs(P) ** 2).sum(), self.W * P, e, abs(slope), i


def at_rest(net, Y):
    one = net.fold(net.places.table(PRICE, tie=(0., 0.), wires=(1,))).at()
    return np.abs(np.linalg.eigvalsh(np.block([[one, Y], [Y.conj().T, -one]]))).min()


def report(net, kinds, r):
    E, Y, e, left, rounds = r
    out = {"energy, steps a voxel": E, "largest tie": np.abs(Y).max(), "least level, all waves": np.abs(e).min(), "least level at rest": at_rest(net, Y), "still to win": left, "rounds": rounds}
    if np.abs(Y).max() > 1e-3:
        out.update(kinds.shares(Y))
    return out


if __name__ == "__main__":
    mode, size, m = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    which = sys.argv[4:]
    net = lp.Net("kelvin", m)
    kinds = Kinds(net)
    out = {"foam's turns and upside-down table, worst miss": kinds.check(), "least level without a tie": np.abs(net.levels(PRICE)[0]).min()}
    ss = np.outer(net.sign, net.sign)
    if mode == "turning":
        W = -size * np.tile(net.x @ net.x.T, (2, 2)) * ss
    else:
        W = size * lp.Net("kelvin").first(PRICE, lp.Net("kelvin").shared("voxel"))[0] * ss
        out["pull, steps"] = np.abs(W).max()
    vac = Vacuum(net, W)
    few = vac if m == 4 else Vacuum(lp.Net("kelvin", 4), W)                         # more waves start from where 64 waves have settled
    t0 = time.time()
    rng = np.random.default_rng(4)
    noise = lambda: .1 * W * (rng.normal(size=ss.shape) + 1j * rng.normal(size=ss.shape))
    for kind in which or ("right", "right late", "image", "like", "anything"):
        keep, sizes = (None, (1., 1.)) if kind == "anything" else (kinds.keep(kind), (10., 1.))
        r = min((few.settle(noise() * s, keep, rounds=250) for s in sizes), key=lambda q: q[0])
        if m > 4:
            r = vac.settle(r[1], keep, rounds=60)
        out[kind] = report(net, kinds, r)
        print(mode, size, m, kind, {q: round(float(v), 5) for q, v in out[kind].items()}, "%.0f s" % (time.time() - t0), flush=True)
    lp.save("far_%s.json" % "_".join(q.replace(" ", "-") for q in sys.argv[1:]), out)
    print(out["foam's turns and upside-down table, worst miss"], out["least level without a tie"], out.get("pull, steps"))
