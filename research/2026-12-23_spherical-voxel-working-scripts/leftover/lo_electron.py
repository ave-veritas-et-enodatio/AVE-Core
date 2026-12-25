"""What an electron at rest feels of left-over halves that all point one way (Q494).

Usage: lo_electron.py <cells> <store> <nodes> [drift] <folder for the output>      with the word drift: only what the drift does by itself
A pointer that moves by itself, once and once again with the electron's hops in between, could join the electron's own half unit with the voxel's left-over half. Worked here:
  second order in the drift h (this is what Q494 asks for); third order in h; and third order with the drift once and a grip g twice.
The extra charge sits in the lowest level above the filled ones: the still wave of the plain pattern with its half unit up or down. The store is set above 4, so that this electron has a
weight (the store less 4, in hops). What is given is the energy between an electron with its half unit along the common direction and one against it, for h = 1 and g = 1."""
import itertools, json, os, sys, time
import numpy as np
from lo_medium import STORE, crossing
from lo_rings import net
from lo_sizes import HALF, ONE, Vacuum, events, nodes, sort_out

PAULI = [ONE] + [m / 1j for m in HALF[1:]]


class OneMore(Vacuum):
    """The vacuum and one charge more, as a pair of states: half unit up, half unit down."""

    def __init__(self, L, M, s):
        V, contacts = net(L)
        super().__init__(V, contacts, [crossing(k, s) for k in range(4)], M * STORE, np.ones(len(contacts)), 2 * V)
        e, x = np.linalg.eigh(self.one(self.u))
        assert e[2 * V + 1] - e[2 * V] < 1e-9 < e[2 * V + 2] - e[2 * V] and abs(e[2 * V] - (M - 4)) < 1e-9
        up = np.zeros((V, 4, 2), complex)
        up[:, 0, 0] = up[:, 1, 1] = 1 / np.sqrt(V)                                                  # the same wave on the plain pattern
        extra, P = up.reshape(4 * V, 2), x[:, 2 * V:2 * V + 2]
        assert np.allclose(P @ (P.conj().T @ extra), extra)
        self.sea, self.level = self.X, self.E + e[2 * V]
        self.two = [np.column_stack([self.sea, extra[:, c]]) for c in range(2)]

    def runs(self, flips, voxels, times):
        """Both states, run for each of the times."""
        out = []
        for c in range(2):
            self.X, self.E = self.two[c], self.level
            key = (flips, voxels, c)
            if key not in self.kept:
                value = self.run(flips, voxels, times)
                del self.kept[flips, voxels]
                self.kept[key] = value
            out.append(self.kept[key])
        return out

    def turned(self, things):
        out = set()
        for x in things:
            out ^= {self.at[x]}
        return tuple(sorted(out))


def once(voxels):
    return tuple(sorted(v for v in set(voxels) if list(voxels).count(v) % 2))


def product(parts):
    out = {}
    for e in parts:
        for v, m in e[1].items():
            out[v] = out.get(v, ONE) @ m
    return out


def second(vac, terms, t, w):
    """Second order: a list of (left-over halves, 2 x 2 matrix on the electron)."""
    out = []
    for one, two in itertools.product(terms, repeat=2):                                             # first and second in time
        c = sort_out(two[2] + one[2], vac)
        if c is None:
            continue
        runs, A = vac.runs(vac.turned(one[2]), once(one[3]), t), np.zeros((2, 2), complex)
        for b in range(2):
            left = (vac.even(once(c[1] + two[3]))[:, None] * vac.two[b]).conj().T
            for k in range(2):
                A[b, k] = sum(ww * np.linalg.det(left @ q) * np.exp(l) for ww, (q, l) in zip(w, runs[k]))
        out.append((product([two, one]), -one[0] * two[0] * c[0] * A))
    return out


def third(vac, triples, t, w):
    """Third order for given triples of terms, first in time first."""
    out = []
    for one, two, three in triples:
        c = sort_out(three[2] + two[2] + one[2], vac)
        if c is None:
            continue
        before, after = vac.runs(vac.turned(one[2]), once(one[3]), t), vac.runs(vac.turned(one[2] + two[2]), once(c[1] + three[3]), t)
        m, A = vac.even(once(two[3]))[:, None], np.zeros((2, 2), complex)
        for b, k in itertools.product(range(2), repeat=2):
            Q2, L2 = np.stack([q.conj().T for q, _ in after[b]]), np.conj([l for _, l in after[b]])
            for (q, l), ww in zip(before[k], w):
                A[b, k] += ww * (w * np.linalg.det(Q2 @ (m * q)) * np.exp(l + L2)).sum()
        out.append((product([three, two, one]), one[0] * two[0] * three[0] * c[0] * A))
    return out


def joined(found, v):
    """The part that joins the direction of the left-over half of voxel v (rows) with that of the electron (columns); other voxels' halves have to drop out."""
    out = np.zeros((3, 3), complex)
    for parts, A in found:
        rest = np.prod([np.trace(m) / 2 for x, m in parts.items() if x != v])
        for i, j in itertools.product(range(3), repeat=2):
            out[i, j] += rest * np.trace(PAULI[1 + i] @ parts[v]) / 2 * np.trace(PAULI[1 + j] @ A) / 2
    return out


def run(L, M, each, s, grips=True):
    vac = OneMore(L, M, s)
    V, (t, w) = vac.V, nodes(each=each)
    out = {"voxels": V, "store": M, "swap": s, "weight of the electron": M - 4, "gap of the vacuum": float(vac.gap)}
    drift = events(vac, 0, 1, contacts=[], voxels=[0])
    J = joined(second(vac, drift, t, w), 0)
    out["second order in the drift"] = {"k": float(V * 2 * np.trace(J).real / 3), "largest part of any kind": float(V * 2 * abs(J).max())}
    vac.kept = {}
    J = joined(third(vac, [x for x in itertools.product(drift, repeat=3) if len({e[2][1] for e in x}) == 3], t, w), 0)
    k = np.trace(J).real / 3
    out["third order in the drift"] = {"k": float(V * 2 * k), "not alike in all directions by": float(V * 2 * abs(J - k * np.eye(3)).max())}
    vac.kept = {}
    if not grips:
        return out
    grip, tot = events(vac, 1, 0, contacts=[0]), 0
    for v in vac.contacts[0][:2]:                                                                   # the drift on either side of the contact; all four contacts of a voxel are alike
        drift = events(vac, 0, 1, contacts=[], voxels=[v])
        triples = [x for d in drift for a, b in itertools.product(grip, repeat=2) for x in ((d, a, b), (a, d, b), (a, b, d))]
        J = joined(third(vac, triples, t, w), v)
        n = np.ones(3) / np.sqrt(3)
        out["third order, drift once and grip twice, one contact, drift on voxel %d" % (v > 0)] = {"along the contact": float((n @ J @ n).real), "across it": float(((np.trace(J) - n @ J @ n) / 2).real)}
        tot += np.trace(J).real / 3
    out["third order, drift once and grip twice"] = {"k": float(2 * V / 2 * 4 * tot)}
    return out


if __name__ == "__main__":
    start, (L, M, each), folder = time.time(), sys.argv[1:4], sys.argv[-1]
    s = float(os.environ.get("AVE_SWAP", 1.5))
    alone = "drift" in sys.argv
    out = run(int(L), float(M), int(each), s, not alone)
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "electron_%s_%s_%s%s%s.json" % (L, M, each, "_drift" if alone else "", "" if s == 1.5 else "_swap%g" % s)), "w"), indent=1)
    print(json.dumps(out), "%.0f s" % (time.time() - start))
