"""Two, three and four electrons on small pieces, in full, with the reading rule at every corner (Q1872 to Q1874).

Usage: co_few.py levels                      nothing turning, steps, rings and pairs of any number: against halves that exclude (Q1872)
       co_few.py trade piece                 two held ends that trade places, for a corner that gets firmer (Q1873, Q1874)
       co_few.py alike piece electrons A draws [first draw] [steps] [hold]   with an extra minus, do all spins alike lie lowest? (Q1872, Q1873)
Pieces: 'four', one four-cornered voxel; 'six', one with six corners (two three-sided and three four-sided walls); 'five', a three-sided and a
four-sided wall side by side (added after the lines were fixed, since the six-cornered one is slow with four electrons). hold, also added after:
what a lit seam costs whose two halves are not tied to each other. In the vacuum that is some 12, for it is shut then for all that goes round; in
these pieces the few rings that it stops cost 1 to 3. Energies in units of what one
ring's sign is worth (K). A crossing of seam e from its first corner to its second lights it with the tied pair (up, down) - (down, up), or takes
that pair away; the other way round it has the other sign. On top comes the reading rule: a minus for each lit seam that stands before e at
either corner. With an odd number of electrons one line runs out of the piece, by a seam that stays lit; its halves are left to the world outside.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from co_common import save

PIECES = {
    "four": (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
    "five": (5, [(0, 1), (0, 2), (0, 4), (1, 2), (2, 3), (3, 4)], [(0, 1, 2), (0, 2, 3, 4)]),
    "six": (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)]),
}
ROOT = np.sqrt(.5)


class Piece:
    def __init__(self, name, outside=None):
        self.name = name
        self.n, self.seams, self.walls = PIECES[name]
        self.ports = [[e for e, s in enumerate(self.seams) if c in s] for c in range(self.n)]
        self.outside = outside                          # the corner whose fourth seam stays lit, if any; it stands last there, so it is never read
        self.rims = [[(self.seams.index((min(a, b), max(a, b))), a < b) for a, b in zip(w, w[1:] + w[:1])] for w in self.walls]
        self.before = {(c, e): sum(1 << x for x in self.ports[c] if x < e) for c in range(self.n) for e in self.ports[c]}

    def patterns(self, ends):
        """Every way to light the seams that goes with ends at these corners."""
        want = [(c in ends) ^ (c == self.outside) for c in range(self.n)]
        return [p for p in range(1 << len(self.seams)) if all(sum(p >> e & 1 for e in self.ports[c]) % 2 == want[c] for c in range(self.n))]

    def sign(self, p, e, first):
        """The reading rule for crossing e, with the seams lit as p says, and the sign for the way it is crossed."""
        a, b = self.seams[e]
        return (-1) ** (((p & self.before[a, e]).bit_count() + (p & self.before[b, e]).bit_count()) + (not first))


# ---------------------------------------------------------------- nothing turning: against halves that exclude

def corner_ops():
    """Four states of an end at a corner (electron up, down, positron up, down): they exclude each other there, which is Pauli's rule for one place."""
    z, down, one = np.diag([1., -1]), np.array([[0, 1.], [0, 0]]), np.eye(2)
    out = []
    for k in range(4):
        m = np.eye(1)
        for j in range(4):
            m = np.kron(m, z if j < k else down if j == k else one)
        out.append(m)
    return out


SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def round_all(x, p):
    """All ring moves of a piece one after the other, on the seams lit as p says: they come back to p with this sign."""
    amp, now = 1, p
    for rim in x.rims:
        for e, first in rim:
            amp *= x.sign(now, e, first) * (-1 if now >> e & 1 else 1)
            now ^= 1 << e
    assert now == p
    return amp


def lowest(H, count, lift=100.):
    """The lowest levels with all their copies: what is found is lifted out of the way, and the search starts again until nothing new lies below."""
    w, V = spl.eigsh(H, k=count + 10, which="SA", tol=1e-10, ncv=90)
    while True:
        op = spl.LinearOperator(H.shape, matvec=lambda x: H @ x + lift * (V @ (V.conj().T @ x)), dtype=complex)
        more, U = spl.eigsh(op, k=8, which="SA", tol=1e-10, ncv=60)
        if more.min() > np.sort(w)[count - 1] + 1e-7:
            return np.sort(w)
        w, V = np.r_[w, more], np.linalg.qr(np.c_[V, U])[0]


def levels(charge, seed, price=3., step=1., pair=1., count=20):
    """The lowest levels on the four-cornered voxel. Things at different corners take no notice of each other but by the reading rule.
    With an odd charge one line leaves by the fourth seam of the last corner."""
    x, rng = Piece("four", 3 if charge % 2 else None), np.random.default_rng([155, seed])
    pts = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) + rng.normal(size=(4, 3)) * .2
    way = [pts[b] - pts[a] for a, b in x.seams]
    turn = [np.tensordot(v / np.linalg.norm(v), SIGMA, 1) @ np.array([[0, 1], [-1, 0]]) for v in way]              # how a pair is made: turned about the seam
    w, g = rng.uniform(.5, 1.5, 6), rng.uniform(.5, 1.5, 4)
    ops = corner_ops()
    number = [(k >> 3 & 1) + (k >> 2 & 1) - (k >> 1 & 1) - (k & 1) for k in range(16)]                            # charge of a corner's state
    heads = [k.bit_count() for k in range(16)]
    states = {}
    for s in itertools.product(range(16), repeat=4):
        if sum(number[k] for k in s) == charge:
            for p in x.patterns([c for c in range(4) if heads[s[c]] % 2]):
                states[s, p] = len(states)
    r, c, v = [], [], []
    entries = [{j: [(i, m[i, j]) for i in np.flatnonzero(m[:, j])] for j in range(16)} for m in ops]
    up = [{j: [(i, m.T[i, j]) for i in np.flatnonzero(m.T[:, j])] for j in range(16)} for m in ops]

    def add(col, s, p, amp):
        r.append(states[tuple(s), p]), c.append(col), v.append(amp)

    for (s, p), col in states.items():
        add(col, s, p, price * sum(heads[k] for k in s))
        for q, rim in enumerate(x.rims):
            amp, now = -g[q], p
            for e, first in rim:
                amp *= x.sign(now, e, first) * (-1 if now >> e & 1 else 1)
                now ^= 1 << e
            add(col, s, now, amp)
        for e, (a, b) in enumerate(x.seams):
            lit = p >> e & 1
            for first in (True, False):
                i, j = (a, b) if first else (b, a)      # from i to j
                mark = x.sign(p, e, first) * (1 if not lit else -1)
                for k in range(4):
                    for si, m1 in entries[k][s[i]]:
                        for sj, m2 in up[k][s[j]]:
                            new = list(s)
                            new[i], new[j] = si, sj
                            add(col, new, p ^ 1 << e, -step * w[e] * m1 * m2 * mark)
            for i, j, first in ((a, b, True), (b, a, False)):                    # an electron at i and a positron at j, or both gone
                mark = x.sign(p, e, first) * (1 if not lit else -1)
                for k, l in itertools.product(range(2), repeat=2):
                    amp = pair * w[e] * (1 if first else -1) * turn[e][k, l]
                    if amp == 0:
                        continue
                    for si, m1 in up[k][s[i]]:
                        for sj, m2 in up[2 + l][s[j]]:
                            new = list(s)
                            new[i], new[j] = si, sj
                            add(col, new, p ^ 1 << e, amp * m1 * m2 * mark)
                    for si, m1 in entries[k][s[i]]:
                        for sj, m2 in entries[2 + l][s[j]]:
                            new = list(s)
                            new[i], new[j] = si, sj
                            add(col, new, p ^ 1 << e, np.conj(amp) * m1 * m2 * -mark)
    H = sp.csr_matrix((v, (r, c)), shape=(len(states),) * 2)
    assert abs(H - H.conj().T).max() < 1e-12
    flat = {round_all(x, p) for _, p in itertools.islice(states, 0, None, 97)}
    assert len(flat) == 1                               # the four ring moves one after the other are one number, the same for every state
    flat = flat.pop()
    got = lowest(H, count)
    want = []
    for signs in itertools.product((1, -1), repeat=4):  # one free table for every set of ring signs that a foam allows
        if np.prod(signs) != flat:
            continue
        u = next(u for u in itertools.product((1, -1), repeat=6) if all(np.prod([u[e] for e, _ in rim]) == s for rim, s in zip(x.rims, signs)))
        h = np.zeros((16, 16), complex)                 # electrons and, for positrons, the places that they leave
        for e, (a, b) in enumerate(x.seams):
            for f, t in ((0, -step), (8, step)):
                h[f + 2 * b:f + 2 * b + 2, f + 2 * a:f + 2 * a + 2] += t * u[e] * w[e] * np.eye(2)
                h[f + 2 * a:f + 2 * a + 2, f + 2 * b:f + 2 * b + 2] += t * u[e] * w[e] * np.eye(2)
            for i, j, s in ((a, b, 1), (b, a, -1)):
                block = pair * u[e] * w[e] * s * turn[e]
                h[2 * i:2 * i + 2, 8 + 2 * j:8 + 2 * j + 2] += block
                h[8 + 2 * j:8 + 2 * j + 2, 2 * i:2 * i + 2] += block.conj().T
        h[range(8), range(8)] += price
        h[range(8, 16), range(8, 16)] -= price
        one = np.linalg.eigvalsh(h)
        base = 8 * price - sum(s * k for s, k in zip(signs, g))
        filled = 8 + charge
        best = [(0., tuple(range(filled)))]
        seen = {best[0][1]}
        todo = [best[0][1]]
        while todo and len(seen) < 4000:                # the lowest fillings: move one at a time
            f = todo.pop(0)
            for i in f:
                if i + 1 < 16 and i + 1 not in f:
                    n = tuple(sorted(set(f) - {i} | {i + 1}))
                    if n not in seen:
                        seen.add(n)
                        todo.append(n)
        want += [base + one[list(f)].sum() for f in seen]
    want = np.sort(want)[:count]
    return len(states), float(np.abs(got[:count] - want).max()), float(np.abs(got[:count]).max()), got[:4].tolist(), want[:4].tolist()


# ---------------------------------------------------------------- halves that turn

class Halves:
    """All states with ends at the given sets of corners, `up` halves standing up: blocks (ends, seams lit), and in each the halves as bits:
    2 e and 2 e + 1 for the two ends of seam e, 2 S + c for the end at corner c."""

    def __init__(self, piece, places, up2):
        """up2: twice the total, up less down."""
        self.x, self.S = piece, len(piece.seams)
        self.blocks, self.at, self.size = {}, {}, 0
        cache = {}
        for A in places:
            for p in piece.patterns(A):
                slots = [2 * e + k for e in range(self.S) if p >> e & 1 for k in (0, 1)] + [2 * self.S + c for c in A]
                n = len(slots)
                ups = (n + up2) // 2
                if (n + up2) % 2 or not 0 <= ups <= n:
                    continue
                if (n, ups) not in cache:
                    small = np.arange(1 << n)
                    cache[n, ups] = small[np.array([int(k).bit_count() for k in range(1 << min(n, 12))])[small & 4095] + (np.array([int(k).bit_count() for k in range(1 << max(n - 12, 0))])[small >> 12] if n > 12 else 0) == ups]
                small = cache[n, ups]
                masks = np.zeros(len(small), np.int64)
                for k, s in enumerate(slots):
                    masks |= (small >> k & 1) << s
                self.blocks[A, p] = np.sort(masks)
                self.at[A, p] = self.size
                self.size += len(small)

    def cross(self, masks, amp, idx, p, e, first):
        """Switch seam e in the direction given: tied pair on or off, with the reading rule. All numbers are real."""
        amp = amp * self.x.sign(p, e, first)            # first: + for lighting it with (up, down) - (down, up)
        a, b = 1 << 2 * e, 2 << 2 * e
        if p >> e & 1:
            ia, ib = (masks & a) > 0, (masks & b) > 0
            keep = ia != ib
            s = np.where(ia[keep], ROOT, -ROOT)
            return masks[keep] & ~(a | b), -amp[keep] * s, idx[keep]             # taking away is less the lighting read backward: S is real and odd
        return np.r_[masks | a, masks | b], np.r_[amp * ROOT, -amp * ROOT], np.r_[idx, idx]

    def matrix(self, entries):
        r, c, v = (np.concatenate(z) for z in zip(*entries)) if entries else (np.zeros(0, int),) * 3
        return sp.csr_matrix((v, (r, c)), shape=(self.size, self.size))

    def put(self, out, A, p, masks, amp, cols):
        if (A, p) in self.blocks and len(masks):
            row = np.searchsorted(self.blocks[A, p], masks)
            out.append((self.at[A, p] + row, cols, amp))

    def rings(self, g):
        out = []
        for (A, p), masks in self.blocks.items():
            cols = self.at[A, p] + np.arange(len(masks))
            for q, rim in enumerate(self.x.rims):
                m, amp, i, now = masks, np.full(len(masks), -g[q]), cols, p
                for e, first in rim:                    # a round trip, one step after the other
                    m, amp, i = self.cross(m, amp, i, now, e, first)
                    now ^= 1 << e
                self.put(out, A, now, m, amp, i)
        return self.matrix(out)

    def steps(self, w, extra=False, only=None):
        """An end steps along a seam to a corner that is free, and its half goes along. extra: one more minus for each trade."""
        out = []
        for (A, p), masks in self.blocks.items():
            cols = self.at[A, p] + np.arange(len(masks))
            for e, (a, b) in enumerate(self.x.seams):
                if only is not None and e != only or (a in A) == (b in A):
                    continue
                i, j = (a, b) if a in A else (b, a)
                m, amp, k = self.cross(masks, np.full(len(masks), -w[e]), cols, p, e, i == a)
                bit = m >> 2 * self.S + i & 1
                m = (m & ~(1 << 2 * self.S + i)) | bit << 2 * self.S + j
                if extra:
                    amp = amp * (-1) ** sum(min(i, j) < c < max(i, j) for c in A)
                self.put(out, tuple(sorted(set(A) - {i} | {j})), p ^ 1 << e, m, amp, k)
        return self.matrix(out)

    def untied(self):
        """How many lit seams have halves that are not tied to each other."""
        out = []
        for (A, p), masks in self.blocks.items():
            cols = self.at[A, p] + np.arange(len(masks))
            diag = np.zeros(len(masks))
            for e in range(self.S):
                if p >> e & 1:
                    d = (masks >> 2 * e & 1) != (masks >> 2 * e + 1 & 1)
                    diag += np.where(d, .5, 1.)
                    self.put(out, A, p, masks[d] ^ (3 << 2 * e), np.full(d.sum(), .5), cols[d])
            out.append((cols, cols, diag))
        return self.matrix(out)

    def turning(self):
        """L (L + 1) of every corner, added up."""
        out = []
        for (A, p), masks in self.blocks.items():
            cols = self.at[A, p] + np.arange(len(masks))
            diag = np.zeros(len(masks))
            for c in range(self.x.n):
                here = [2 * e + (self.x.seams[e][1] == c) for e in self.x.ports[c] if p >> e & 1] + ([2 * self.S + c] if c in A else [])
                diag += .75 * len(here)
                for s, t in itertools.combinations(here, 2):
                    bs, bt = masks >> s & 1, masks >> t & 1
                    diag += np.where(bs == bt, .5, -.5)
                    d = bs != bt
                    self.put(out, A, p, masks[d] ^ (1 << s | 1 << t), np.ones(d.sum()), cols[d])
            out.append((cols, cols, diag))
        return self.matrix(out)


def low(H, k=1, vectors=False):
    if H.shape[0] < 700:
        v, s = np.linalg.eigh(H.toarray())
        return (v[:k], s[:, :k]) if vectors else v[:k]
    start = np.random.default_rng(7).normal(size=H.shape[0])
    if vectors:
        v, s = spl.eigsh(H, k=k, which="SA", v0=start, tol=1e-9, ncv=max(40, 4 * k))
        o = np.argsort(v)
        return v[o], s[:, o]
    return np.sort(spl.eigsh(H, k=k, which="SA", v0=start, tol=1e-9, ncv=max(40, 4 * k), return_eigenvectors=False))


def far_corner(x):
    return x.n - 1


def alike(name, electrons, A, draws, step=.6, seed0=0, both=True, hold=0.):
    """Extra minus in: is the lowest state one with all spins alike? By how much not, and (both) the same without the extra minus."""
    x = Piece(name, far_corner(Piece(name)) if electrons % 2 else None)
    places = list(itertools.combinations(range(x.n), electrons))
    least = Halves(x, places, electrons % 2)
    most = Halves(x, places, electrons)
    turn = [A * h.turning() + (hold * h.untied() if hold else 0) for h in (least, most)]
    rows = []
    for d in range(seed0, seed0 + draws):
        rng = np.random.default_rng([155, x.n, electrons, d])
        g, w = rng.uniform(.5, 1.5, len(x.walls)), step * rng.uniform(.5, 1.5, len(x.seams))
        row = dict(draw=d)
        for key, extra in (("extra minus", True), ("as it is", False))[: 1 + both]:
            E = [low(h.rings(g) + h.steps(w, extra) + t)[0] for h, t in zip((least, most), turn)]
            row[key] = float(E[1] - E[0])
        rows.append(row)
    return least.size, rows


def trade(name, A, hold=0.):
    """Two ends held at two corners of a three-sided wall; three steps make them trade places. Product of the three steps between the lowest
    states, for both halves up and for the state without a unit. Ends that exclude: -1 and +1 when nothing turns."""
    x = Piece(name)
    a, b, c = x.walls[0]
    hops = [((a, b), (c, b), (a, c)), ((c, b), (c, a), (b, a)), ((c, a), (b, a), (c, b))]       # (before, after, the step)
    pairs = sorted({tuple(sorted(p)) for h in hops for p in h[:2]})
    out = {}
    for unit, up2 in ((1, 2), (0, 0)):
        h = Halves(x, pairs, up2)                       # only the three places that the trade goes through
        still = h.rings(np.ones(len(x.walls))) + A * h.turning() + hold * h.untied()
        state, gap = {}, []
        for P in pairs:
            at = np.concatenate([h.at[k] + np.arange(len(m)) for k, m in h.blocks.items() if k[0] == P])
            v, s = low(still[at][:, at], 3, True)
            pick = 0
            if not unit:                                # two ends without a unit: the lowest state here that is no part of a whole unit
                up = Halves(x, [P], 2)
                E1 = low(up.rings(np.ones(len(x.walls))) + A * up.turning() + hold * up.untied())[0]
                pick = next(k for k in range(3) if abs(v[k] - E1) > 1e-6) if A else None
            if pick is None:                            # nothing turning: both states lie at one level; take the one that swaps with a minus
                full = np.zeros((h.size, 3))
                full[at] = s
                tot = sum_of_halves(h)
                small = full.T @ (tot @ full)
                ev, vec = np.linalg.eigh(small)
                s, pick = s @ vec, 0
            q = np.zeros(h.size)
            q[at] = s[:, pick]
            state[P] = q
            gap.append(float(v[1] - v[0]))
        prod = 1.
        for before, after, (i, j) in hops:
            e = x.seams.index((min(i, j), max(i, j)))
            T = h.steps(-np.ones(len(x.seams)), only=e)
            prod *= float(state[tuple(sorted(after))] @ (T @ state[tuple(sorted(before))]))
        out["whole unit" if unit else "no unit"] = prod
        out["next level" + (" (whole unit)" if unit else "")] = min(gap)
    return out


def sum_of_halves(h):
    """Total S (S + 1)."""
    out = []
    for (A, p), masks in h.blocks.items():
        cols = h.at[A, p] + np.arange(len(masks))
        here = [2 * e + k for e in range(h.S) if p >> e & 1 for k in (0, 1)] + [2 * h.S + c for c in A]
        diag = np.full(len(masks), .75 * len(here))
        for s, t in itertools.combinations(here, 2):
            d = (masks >> s & 1) != (masks >> t & 1)
            diag += np.where(d, -.5, .5)
            h.put(out, A, p, masks[d] ^ (1 << s | 1 << t), np.ones(d.sum()), cols[d])
        out.append((cols, cols, diag))
    return h.matrix(out)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "levels":
        rows = []
        for charge in (0, 1, 2, 3, 4) if len(sys.argv) < 3 else [int(sys.argv[2])]:
            size, miss, scale, got, want = levels(charge, charge)
            rows.append(dict(charge=charge, states=size, miss=miss))
            print(f"charge {charge}: {size} states, the lowest 20 levels are those of halves that exclude to {miss:.1e} (levels up to {scale:.1f}); lowest {np.round(got, 6)} against {np.round(want, 6)}", flush=True)
        save("levels" + ("" if len(sys.argv) < 3 else "_" + sys.argv[2]) + ".json", rows)
    elif what == "trade":
        rows = []
        hold = float(sys.argv[3]) if len(sys.argv) > 3 else 0.
        for A in (0., .1, .3, .6, 1., 2., 3., 5., 10., 30.):
            r = dict(piece=sys.argv[2], A=A, hold=hold, **trade(sys.argv[2], A, hold))
            rows.append(r)
            print({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()}, flush=True)
        save(f"trade_{sys.argv[2]}_{hold:g}.json", rows)
    elif what == "alike":
        name, electrons, A, draws = sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        first, step, hold = (t(sys.argv[k]) if len(sys.argv) > k else d for k, t, d in ((6, int, 0), (7, float, .6), (8, float, 0.)))
        size, rows = alike(name, electrons, A, draws, step, first, name != "six", hold)
        up = [r["extra minus"] for r in rows]
        print(f"{name} corners, {electrons} electrons, A = {A:g}, steps {step:g}, hold {hold:g}: {size} states; with an extra minus all spins alike lie lowest in {sum(abs(u) < 1e-6 for u in up)} of {draws}, else up to {max(up):.4f} above"
              + ("" if name == "six" else f"; without it they lie {min(r['as it is'] for r in rows):.3f} to {max(r['as it is'] for r in rows):.3f} above"), flush=True)
        save(f"alike_{name}_{electrons}_{A:g}_{step:g}_{hold:g}_{first}.json", dict(piece=name, electrons=electrons, A=A, step=step, hold=hold, size=size, rows=rows))
