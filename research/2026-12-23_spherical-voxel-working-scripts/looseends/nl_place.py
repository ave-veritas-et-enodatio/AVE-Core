"""Added after, when an independent check had shown for section 9CJ that the minus is the lowest only among moves that do not know how a charge lies on its voxel. The same question for crossings that read lines.

Usage: nl_place.py <own|port> <P> <seed> <folder for the output>
  One voxel with its four neighbors. A crossing may count with any phase that depends on the port, on whether the number of lines at each of the four ports is odd or even, and on the place that the charge takes on the
  middle voxel. Two charges on one voxel count minus if they change places, as in nl_run.py.
  own   the four places are told apart by pattern and by up or down along one fixed direction
  port  by pattern and by half a unit along or against the port that is crossed, so that no direction is singled out
  P     strength of the pairs in hops. 0: no pairs, ten charges
Goes downhill from random phases with the routine of section 9CL. Energies in plain hops."""
import itertools, os, sys
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [HERE] + [os.path.join(S, x) for x in ("fieldlines", "halfunit", "onekind", "notch")]
from fl_run import Star, descend  # noqa: E402
from hu_run import BALANCE, STAR, SWAP  # noqa: E402
from nl_run import Pairs, best_contacts  # noqa: E402
from ok_voxel import ONE, PORTS, STORE, along, crossing, save, star_excluding  # noqa: E402


class Placed(Star):
    """phase[k][l + 16 m]: port k, lines l, place m of the charge that comes to it."""

    def __init__(self, told, P):
        every = np.arange(1 << 20, dtype=np.int64)
        many = sum((every >> b & 1) for b in range(20))
        states = every[many % 2 == 0] if P else every[many == 10]
        number, on = lambda s: np.searchsorted(states, s), lambda v, p: states >> 4 * v + p & 1
        before = lambda v, p: 1 - 2 * (sum((on(v, q) for q in range(p)), 0 * states) & 1)
        self.size, self.labels = len(states), 64
        self.rest = sum(BALANCE * STORE[p] * on(v, p) for v in range(5) for p in range(4)).astype(float)
        self.count = np.array([sum(on(v, p) for p in range(4)) for v in range(5)])
        self.name = sum((self.count[1 + j] & 1) << j for j in range(4))
        self.up = []
        for a, b, k in STAR:
            read = np.kron(ONE, np.linalg.eigh(-along(PORTS[k]))[1]) if told == "port" else np.eye(4)
            T = np.array([np.outer(read[:, m], read[:, m].conj()) @ crossing(k, SWAP) for m in range(4)])       # the part of the crossing that ends on place m
            assert abs(T.sum(0) - crossing(k, SWAP)).max() < 1e-14
            rows, cols, amps = [], [], []
            for p, r in itertools.product(range(4), repeat=2):
                if abs(T[:, p, r]).max() > 1e-14:
                    f = np.flatnonzero(on(b, r) & (1 - on(a, p)))
                    rows.append(number(states[f] ^ (1 << 4 * b + r) ^ (1 << 4 * a + p)))
                    cols.append(f)
                    amps.append(T[:, p, r][:, None] * (before(a, p) * before(b, r))[f])
            to, f, amp = np.concatenate(rows), np.concatenate(cols), np.concatenate(amps, 1)
            o = np.lexsort((f, to))
            to, f, amp = to[o], f[o], amp[:, o]
            start = np.searchsorted(to, np.arange(self.size + 1))
            A = sp.csr_matrix((amp[0], f, start), shape=(self.size,) * 2)
            back = sp.csr_matrix((np.arange(len(f)) + 1.0, f, start), shape=(self.size,) * 2).T.tocsr()
            place = back.data.astype(np.int64) - 1
            self.up.append((A, amp, self.name[f], to, f, sp.csr_matrix((amp[0][place], back.indices, back.indptr), shape=(self.size,) * 2), place))
        self.pair = Pairs(P).pair if P else None

    def matrices(self, phase):
        out = []
        for k, (A, amp, label, _, _, B, place) in enumerate(self.up):
            data = sum(amp[m] * phase[k][16 * m:16 * m + 16][label] for m in range(4))
            out.append((sp.csr_matrix((data, A.indices, A.indptr), shape=A.shape), sp.csr_matrix((data[place].conj(), B.indices, B.indptr), shape=B.shape)))
        return out

    def apply(self, H, x):
        y = super().apply(H, x)
        return y if self.pair is None else y + self.pair @ x

    def pull(self, x):
        out = np.zeros((4, self.labels), complex)
        for k, (_, amp, label, to, f, _, _) in enumerate(self.up):
            for m in range(4):
                z = x[to].conj() * amp[m] * x[f]
                out[k, 16 * m:16 * m + 16] = np.bincount(label, z.real, 16) + 1j * np.bincount(label, z.imag, 16)
        return out


def turns(star, phase, chance, same, pairs=None):
    """How two crossings count, one order against the other, for all lines that come up in more than one case of 10^4 and all places of the two charges, weighed by how often the lines come up. A rule under which charges
    exclude gives a minus for different ports and a plus for the same port, since the voxel's own rule is counted apart. pairs: only these pairs of places."""
    weight, z = [], []
    for k, l in ((k, k) for k in range(4)) if same else itertools.combinations(range(4), 2):
        for s in np.flatnonzero(chance > 1e-4):
            for p, q in itertools.product(range(4), repeat=2):
                if (not same or p < q) and (pairs is None or (p, q) in pairs):
                    weight.append(chance[s])
                    z.append(phase[k][s + 16 * p] * phase[l][(s ^ 1 << k) + 16 * q] * np.conj(phase[l][s + 16 * q] * phase[k][(s ^ 1 << l) + 16 * p]))
    weight, z = np.array(weight) / sum(weight), np.array(z) * (1 if same else -1)
    off = np.degrees(abs(np.angle(z)))
    return {"mean, times one for the same port and times minus one for different ones": [float((weight @ z).real), float((weight @ z).imag)], "degrees off, root mean square": float((weight @ off ** 2) ** .5),
            "degrees off, at most": float(off.max()), "share less than a quarter of a turn off": float(weight @ (off < 90))}


def run(told, P, seed, folder):
    star = Placed(told, float(P))
    lines = (np.arange(16)[:, None] >> np.arange(4)) & 1
    rule = np.array([np.tile((-1.0) ** lines[:, :k].sum(1), 4) for k in range(4)]) + 0j
    theta, base = best_contacts(float(P), 4)[:2] if float(P) else (np.zeros(4), star_excluding(s=SWAP, n=10))
    exact = star.lowest(rule * (1j * np.exp(1j * theta)[:, None] if float(P) else 1))[0]
    assert abs(exact - base) < 1e-6, (exact, base)                                                  # the rule, which does not mind the place, is among the ways searched
    phase, e, x, way = descend(star, np.random.default_rng(1816000 + int(seed)), 400)
    chance = np.bincount(star.name, abs(x) ** 2, 16)
    more = {"by the same port, " + name: turns(star, phase, chance, True, pairs) for name, pairs in (("half units alike", [(0, 2), (1, 3)]), ("patterns alike", [(0, 1), (2, 3)]), ("neither alike", [(0, 3), (1, 2)]))}
    save(folder, "place_%s_%s_%s" % (told, P, seed), {"places told apart": told, "P": float(P), "seed": int(seed), "phases that are free": 4 * star.labels, "rounds": len(way), "ends that exclude": base, "the same from the rule": exact, "level": e, "above ends that exclude": e - base,
                                                   "charges, mean": float(abs(x) ** 2 @ star.count.sum(0)), "two crossings by different ports": turns(star, phase, chance, False),
                                                   "two crossings by the same port": turns(star, phase, chance, True), **more, "way down": way[::max(1, len(way) // 100)]})


if __name__ == "__main__":
    run(*sys.argv[1:])
