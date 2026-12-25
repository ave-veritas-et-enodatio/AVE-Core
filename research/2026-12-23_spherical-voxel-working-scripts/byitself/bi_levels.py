"""Exact lowest levels of charges on groups of voxels, with either of the two rules or without.

The voxel is that of section 9CH: four alike ports, a plain and a turned pattern for a charge, half a unit on the charge, so four places. Its store costs M for the plain
pattern and gives M for the turned one; a charge hops through a contact with strength 1 and swaps its pattern with strength s, steered by its half unit.
Energies are in units of the plain hop. Needs numpy, scipy and a C compiler (bi_levels.c is built into a temporary folder)."""
import ctypes, functools, itertools, math, os, subprocess, sys, tempfile
import numpy as np
import scipy.sparse as sp
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "onekind"), os.path.join(HERE, "..", "notch")]
from nt_voxel import turned  # noqa: E402
from ok_voxel import ONE, PORTS, STORE, along, crossing, one_charge  # noqa: E402

AXES = {"cube axis": (0, 0, 1), "port": (1, 1, 1)}                                        # the direction along which a half unit is read as up or down
ENTRY = np.dtype([("to", "i4"), ("from", "i4"), ("table", "i4"), ("more", "i4"), ("size", "c16")])
COUNT = np.array([bin(w).count("1") for w in range(16)])                                  # charges on a voxel, for each way its four places can be filled
AT_REST = sum(STORE[p] * (np.arange(16) >> p & 1) for p in range(4))                       # what its store then holds, in units of M


@functools.lru_cache(None)
def lib():
    out = os.path.join(tempfile.mkdtemp(prefix="bi_"), "bi_levels.so")
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", os.path.join(HERE, "bi_levels.c"), "-o", out], check=True)
    return ctypes.CDLL(out)


def ptr(x):
    return x.ctypes.data_as(ctypes.c_void_p)


def places(plain, turned_over):
    """The four places of a voxel: up and down along the first direction in the plain pattern, along the second in the turned one."""
    out = np.zeros((4, 4), complex)
    for i, d in enumerate((plain, turned_over)):
        out[2 * i:2 * i + 2, 2 * i:2 * i + 2] = np.linalg.eigh(-along(np.array(d) / np.linalg.norm(d)))[1]
    return out


def arrive(p, c, own, notch, inner):
    """A charge comes to place p of a voxel through a contact that lies in direction c: a table on the states of this voxel. If it leaves, the table is turned round.
    own: whether it counts minus for each charge that stands before place p. notch: the angle by which the voxel turns about the contact, right if its count becomes odd and
    left if even; None if it has no such seat. inner: the same for a second seat that turns about a direction of the place; the four directions stand like the four ports."""
    out = 0
    for odd in (1, 0):
        w = np.array([w for w in range(16) if not w >> p & 1 and COUNT[w] % 2 != odd])
        sign = (-1.0) ** COUNT[w & (1 << p) - 1] if own else np.ones(len(w))
        part = sp.csr_matrix((sign, (w | 1 << p, w)), shape=(16, 16))
        for angle, axis in ((notch, c), (inner, PORTS[p])):
            if angle is not None:
                part = sp.kron(part, turned(0.5, axis, angle if odd else -angle), format="csr")
        out = out + part
    return out


class Half:
    """The states of some of the voxels, and what can be done to them. If `between` is on, a charge that comes or goes counts minus for each charge on the voxels before its own."""

    def __init__(self, voxels, seats, between):
        self.voxels, self.between = voxels, between
        self.each = [16 * 2 ** seats[v] for v in voxels]
        self.fill = [np.repeat(np.arange(16), n // 16) for n in self.each]
        self.count = functools.reduce(lambda a, b: (a[:, None] + b).ravel(), [COUNT[f] for f in self.fill])
        self.sign = sp.diags((-1.0) ** self.count) if between else sp.identity(len(self.count))

    def parity(self, voxels):
        """Minus for each charge on any of these voxels; None if none of them is in this half."""
        here = [i for i, v in enumerate(self.voxels) if v in voxels]
        if here:
            return sp.diags((-1.0) ** functools.reduce(lambda a, b: (a[:, None] + b).ravel(), [COUNT[f] * (i in here) for i, f in enumerate(self.fill)]), format="csr")

    def at(self, v, part):
        out = sp.identity(1)
        for i, w in enumerate(self.voxels):
            out = sp.kron(out, part if w == v else sp.diags((-1.0) ** COUNT[self.fill[i]]) if self.between and i < self.voxels.index(v) else sp.identity(self.each[i]), format="csr")
        return out


def tree_signs(contacts, V, turns):
    """What voxels that turn a third of a turn do on a group without closed rings, written as signs: for every contact, the voxels whose charges each count minus when a charge
    crosses it. If a voxel turns, put its contacts in some order. A crossing of one of them then counts minus for every charge that sits behind an earlier one. So two crossings
    of different contacts of this voxel count opposite in the two orders, and two of the same contact do not, just as with the turns (section 9CG)."""
    signs = [set() for _ in contacts]
    for v in range(V):
        behind = set()
        for i, c in enumerate(contacts):
            if turns[v] and v in c[:2]:
                signs[i] ^= behind
                branch = {c[0], c[1]} - {v}
                while True:
                    more = {w for d in contacts if v not in d[:2] and branch & set(d[:2]) for w in d[:2]} - branch
                    if not more:
                        break
                    branch |= more
                assert not branch & behind, "a closed ring"
                behind |= branch
    return signs


class Group:
    """Charges on V voxels joined by contacts (a, b, k): port k of voxel a, which is of the first kind, to voxel b of the second; two charges for each voxel if n is not given.

    own: for every voxel, whether two charges on it count minus if they change places. between: whether charges on different voxels do, by signs in the order of the voxels.
    notch, inner: for every voxel the angles by which its two seats turn (see `arrive`), None without. The rule between voxels then comes from the turning, and `between` stays off.
    axis: the direction along which up and down are read, by name, or for every voxel two directions, one for each pattern. It matters only if charges on a voxel count plain.
    turns: for every voxel whether it turns a third of a turn at each crossing, written as signs in place of a seat; only for groups without closed rings.
    phase: a number of size one for every contact, that a charge picks up when it goes from b to a. stores: other energies at rest, 16 numbers for every voxel."""

    def __init__(self, contacts, V, M, s, own=False, between=False, notch=None, inner=None, turns=None, axis="cube axis", n=None, phase=None, stores=None, threads=1):
        self.threads, n = threads, 2 * V if n is None else n
        own, notch, inner = ([x] * V if not isinstance(x, (list, tuple)) else x for x in (own, notch, inner))
        halves = min(itertools.combinations(range(V), V // 2), key=lambda c: sum((a in c) != (b in c) for a, b, _ in contacts))
        halves = [list(halves), [v for v in range(V) if v not in halves]]                 # cut where the fewest contacts cross
        seats = [(notch[v] is not None) + (inner[v] is not None) for v in range(V)]
        self.halves = low, high = [Half(c, seats, between) for c in halves]
        read = [places(*d) for d in ([(AXES[axis],) * 2] * V if isinstance(axis, str) else axis)]
        stores = [AT_REST * M] * V if stores is None else stores
        for half in self.halves:
            half.rest = functools.reduce(lambda a, b: (a[:, None] + b).ravel(), [stores[v][f] for v, f in zip(half.voxels, half.fill)])
        inside, across, signs = {i: sp.diags(half.rest.astype(complex)) for i, half in enumerate(self.halves)}, [], tree_signs(contacts, V, turns) if turns is not None else [()] * len(contacts)
        for i, (a, b, k) in enumerate(contacts):
            T = read[a].conj().T @ crossing(k, s) @ read[b] * (1 if phase is None else phase[i])
            ha, hb = int(a in halves[1]), int(b in halves[1])
            come = [(high if ha else low).at(a, arrive(p, PORTS[k], own[a], notch[a], inner[a])) for p in range(4)]
            go = [(high if hb else low).at(b, arrive(q, -PORTS[k], own[b], notch[b], inner[b])).conj().T.tocsr() for q in range(4)]
            parity = low.parity(signs[i]), high.parity(signs[i])
            if parity[hb] is not None:
                go = [parity[hb] @ x for x in go]
            if ha != hb and parity[ha] is not None:
                come = [parity[ha] @ x for x in come]
            if ha == hb:
                part = sum(come[p] @ sum(T[p, q] * go[q] for q in range(4)) for p in range(4))
                if parity[1 - ha] is not None:
                    across.append((part, parity[0]) if ha else (parity[1], part))
                else:
                    inside[ha] = inside[ha] + part + part.conj().T
            elif ha:
                across += [(come[p], low.sign @ sum(T[p, q] * go[q] for q in range(4))) for p in range(4)]
            else:
                across += [(go[q], sum(T[p, q] * come[p] for p in range(4)) @ low.sign) for q in range(4)]
        across += [(A.conj().T, B.conj().T) for A, B in across]
        low.order = np.argsort(low.count, kind="stable")                                  # the low states by how many charges they hold
        ways = functools.reduce(lambda a, b: (a[:, None] * 16 + b).ravel(), high.fill)
        high.order = np.argsort(ways, kind="stable")                                      # the high states by how their charges sit
        begin = np.searchsorted(low.count[low.order], np.arange(n + 2))
        room = n - high.count[high.order]
        fit = (room >= 0) & (room <= low.count.max())
        self.fits = np.where(fit, begin[np.clip(room, 0, n)], 0).astype(np.int32)
        self.first = np.concatenate([[0], np.cumsum(np.where(fit, begin[np.clip(room, 0, n) + 1] - self.fits, 0))]).astype(np.int64)
        self.bunch = np.append(np.flatnonzero(np.diff(ways[high.order], prepend=-1)), len(ways)).astype(np.int32)
        tables, entries = [inside[0]] + [B for _, B in across], []
        for t, A in enumerate([sp.identity(len(ways), format="csr")] + [A for A, _ in across] + [inside[1]]):
            A = sp.coo_matrix(sp.csr_matrix(A)[high.order][:, high.order])
            keep = fit[A.row] & (abs(A.data) > 1e-14)
            entries.append((A.row[keep], A.col[keep], np.full(keep.sum(), t if t < len(tables) else -1), A.data[keep]))
        to, come_from, table, size = map(np.concatenate, zip(*entries))
        which = np.searchsorted(self.bunch, to, side="right") - 1
        by = np.lexsort((to, come_from, table, which))
        self.entries = np.zeros(len(by), ENTRY)
        for name, x in (("to", to), ("from", come_from), ("table", table), ("size", size)):
            self.entries[name] = x[by]
        new = np.flatnonzero(np.any([np.diff(x[by], prepend=-2) != 0 for x in (which, table, come_from)], axis=0))
        self.entries["more"][new] = np.diff(np.append(new, len(by))) - 1
        self.start = np.searchsorted(which[by], np.arange(len(self.bunch))).astype(np.int64)
        rows, cols, values, so_far = [], [], [], 0
        for B in tables:
            B = sp.csr_matrix(B, dtype=complex)[low.order][:, low.order]
            B.data[abs(B.data) < 1e-14] = 0
            B.eliminate_zeros()
            rows.append(B.indptr + so_far)
            cols.append(B.indices)
            values.append(B.data)
            so_far += B.nnz
        self.rows, self.cols, self.values = np.concatenate(rows).astype(np.int64), np.concatenate(cols).astype(np.int32), np.concatenate(values)
        self.lows, self.size = len(low.order), int(self.first[-1])

    def step(self, v, old, back, w):
        """w = H v - back * old - share * v with share = <v, H v - back * old>; gives the share and the length of w."""
        share, length = ctypes.c_double(), ctypes.c_double()
        lib().bi_step(len(self.bunch) - 1, ptr(self.bunch), ptr(self.start), ptr(self.entries), ptr(self.first), ptr(self.fits), self.lows, ptr(self.rows), ptr(self.cols), ptr(self.values),
                      ptr(v), ptr(old), ctypes.c_double(back), ptr(w), ctypes.byref(share), ctypes.byref(length), self.threads)
        return share.value, length.value

    def lowest(self, miss=1e-5, most=400, seed=1, state=False, still=0.0):
        """The lowest level by Lanczos' way, from a random state in which states that cost much are rare. It stops when the state found is a true one to `miss`; the level is then good to about the square of that.
        If `still` is given it also stops when 20 more steps have lowered the level by less than that; this serves where many levels lie close together.
        With `state` the way is gone a second time to put the state itself together."""
        rng, (low, high) = np.random.default_rng(seed), self.halves
        many = np.diff(self.first)
        rest = np.repeat(high.rest[high.order], many) + low.rest[low.order][np.repeat(self.fits - self.first[:-1], many) + np.arange(self.size)]
        begin = (rng.normal(size=self.size) + 1j * rng.normal(size=self.size)) * np.exp(-(rest - rest.min()) / 4)
        begin /= np.linalg.norm(begin)
        v, old, w, a, b, seen = begin.copy() if state else begin, np.zeros_like(begin), np.zeros_like(begin), [], [], []
        for k in range(1, most + 1):
            share, length = self.step(v, old, b[-1] if b else 0.0, w)
            a.append(share)
            b.append(length)
            if length < 1e-9 or (k > 8 and k % 4 == 0):
                e, u = eigh_tridiagonal(a, b[:-1], select="i", select_range=(0, 0)) if k > 1 else (np.array(a), np.ones((1, 1)))
                self.miss, self.steps = float(length * abs(u[-1, 0])), k
                seen.append(float(e[0]))
                if self.miss < miss or (len(seen) > 5 and seen[-6] - seen[-1] < still):
                    break
            lib().bi_shrink(ctypes.c_int64(self.size), ctypes.c_double(length), ptr(w), self.threads)
            old, v, w = v, w, old
        else:
            raise RuntimeError("not found in %d steps, miss %g" % (most, self.miss))
        if state:
            v, old, w = begin, np.zeros_like(begin), np.zeros_like(begin)
            self.found = u[0, 0] * v
            for k in range(self.steps - 1):
                self.step(v, old, b[k - 1] if k else 0.0, w)
                lib().bi_shrink(ctypes.c_int64(self.size), ctypes.c_double(b[k]), ptr(w), self.threads)
                old, v, w = v, w, old
                self.found += u[k + 1, 0] * v
        return float(e[0])

    def filled(self, v):
        """How often voxel v is filled in each of the 16 ways, in the state found last."""
        half = self.halves[v in self.halves[1].voxels]
        fill = functools.reduce(lambda a, b: (a[:, None] + b).ravel(), [f if w == v else 0 * f for w, f in zip(half.voxels, half.fill)])[half.order]
        chance = abs(self.found) ** 2
        if half is self.halves[1]:
            return np.bincount(np.repeat(fill, np.diff(self.first)), chance, 16)
        low = np.concatenate([fill[i:i + n] for i, n in zip(self.fits, np.diff(self.first))])
        return np.bincount(low, chance, 16)


def excluding(contacts, V, M, s, n=None):
    """The same lowest level if charges exclude each other everywhere and the rings are at rest: they fill the levels of one charge."""
    return float(np.linalg.eigvalsh(one_charge(contacts, V, np.ones(len(contacts)), M, s))[:2 * V if n is None else n].sum())
