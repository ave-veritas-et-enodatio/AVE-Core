"""A voxel with four fixed ports that turns one notch, a third of a turn, each time a charge crosses a contact: do the charges on such voxels exclude each other?

Usage: nt_voxel.py <command> [arguments] <folder for the output>
  swap                  how far two charges that trade places by way of a voxel turn it (Q453)
  ports                 how many ports a voxel may have so that every swap turns it once all the way round (Q454)
  levels <case>         all levels of closed blocks against those of charges that exclude; case: four, six, own (four voxels, charges with half a unit
                        of their own) or light (a ring of four with a branch, light's lines on the contacts) (Q455)
  fill                  the lowest level of the closed block of 8 for every number of charges, with the notch, without it, and with a whole unit (Q456)
  net                   the endless four-port net half filled: rest, half a turn through every six-ring, one contact flipped, 100 random patterns (Q457)
  straight <L>          a long straight odd-even string on a net of L x L cells across (Q457)
  medium <points>       half turns through the squares of the medium of ../single/sg_ends.py, and one contact flipped there (Q457)
  angle <degrees>       another turn than 120 degrees at each crossing (Q458)
  hold <J>              neighbors that hold each other's seats (Q459)
  stranger              one voxel of another kind in the block of 8 (Q460)
  seats                 voxels of both hands, other seats, and a notch that is a little off (added after the lines were fixed)
  many <size>           the block of 4 or 8 with no limit to the charges on a voxel, and with a plain screw thread (added after the lines were fixed)
  sky                   what a long string would weigh (Q461); reads net.json and straight_*.json from the folder
Energies are in units of the hop strength t; for `medium` in units of hbar v/a, as in ../single/sg_ends.py.

Every voxel has a count of charges and a seat. The seat is kept as a state with half a unit of turning (or S units). When a charge crosses a contact, the seat of
each of the two voxels is turned about that contact by one notch: to the right if the crossing makes the voxel's count odd, to the left if it makes it even.
Operators of different voxels are multiplied as plain parts, so no sign is put on orders, swaps, lines or twists. The charges that exclude are worked
apart from this, from the levels of one charge on the same contacts with a sign plus or minus on each."""
import glob, itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)                  # the ways out through the four ports; a voxel of the second kind has them reversed
NOTCH = 120.0


# ---------------------------------------------------------------- turns

def units(S):
    """The three directions of a seat with S units of turning."""
    m = np.arange(S, -S - 1, -1)
    up = np.diag(np.sqrt(S * (S + 1) - m[1:] * (m[1:] + 1)), 1)
    return [(up + up.T) / 2 + 0j, (up - up.T) / 2j, np.diag(m) + 0j]


def turned(S, axis, degrees):
    """What a turn to the right about an axis, seen along it, does to a seat with S units."""
    w, v = np.linalg.eigh(sum(a * s for a, s in zip(axis, units(S))))
    return (v * np.exp(-1j * math.radians(degrees) * w)) @ v.conj().T


def solid(axis, degrees):
    """The same turn as it acts on directions in space; for a seat with a whole unit it does as well, and has only one entry in each row for a notch."""
    a, (x, y, z) = math.radians(degrees), axis
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    R = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
    return np.where(abs(R) < 1e-12, 0, R)


def seat_turn(S, axis, degrees):
    return solid(axis, degrees) + 0j if S == 1 else turned(S, axis, degrees)


# ---------------------------------------------------------------- Q453, Q454

def run_swap(folder):
    """Two charges on neighbors a and b of a voxel trade places by way of it and of its empty neighbor c. Every crossing turns the two voxels at the contact."""
    out = {}
    for degrees in (120, 60, 90, 180):
        for S in (0, 0.5, 1, 1.5, 2, 2.5):
            plus, minus, back = [], [], []
            for hand, more in itertools.product((1, -1), (0, 1)):                                 # which way a notch goes; whether all voxels hold one more charge, which stays
                for a, b, c in itertools.permutations(range(4), 3):
                    count = {"voxel": more, a: 1 + more, b: 1 + more, c: more}
                    done = {v: np.eye(int(2 * S + 1), dtype=complex) for v in count}
                    for start, end in ((a, c), (b, a), (c, b)):
                        for v, axis, change in ((start, -PORTS[start], -1), ("voxel", PORTS[start], 1), ("voxel", PORTS[end], -1), (end, -PORTS[end], 1)):
                            count[v] += change
                            done[v] = turned(S, axis, hand * degrees * (1 if count[v] % 2 else -1)) @ done[v]
                    one = np.eye(int(2 * S + 1))
                    plus.append(abs(done["voxel"] - one).max())
                    minus.append(abs(done["voxel"] + one).max())
                    back += [abs(done[v] - one).max() for v in (a, b, c)]
            out["%g degrees, %g units" % (degrees, S)] = {"ways": len(plus), "farthest from plus": max(plus), "farthest from minus": max(minus), "nearest to plus": min(plus), "nearest to minus": min(minus), "neighbors, farthest from as before": max(back)}
    save(folder, "swap", out)


def port_sets():
    s, g = math.sqrt, (1 + math.sqrt(5)) / 2
    signs = [np.array(q) for q in itertools.product((1, -1), repeat=3)]
    sets = {"3 in a plane": [(math.cos(2 * math.pi * i / 3), math.sin(2 * math.pi * i / 3), 0) for i in range(3)], "4": PORTS,
            "6": [s_ * np.eye(3)[i] for i in range(3) for s_ in (1, -1)], "8": signs,
            "12, icosahedron": [np.roll((0, p, q * g), r) for p in (1, -1) for q in (1, -1) for r in range(3)],
            "12, as in close packing": [np.roll((0, p, q), r) for p in (1, -1) for q in (1, -1) for r in range(3)],
            "4 in a plane (added)": [s_ * np.eye(3)[i] for i in range(2) for s_ in (1, -1)]}
    return {k: np.array([np.array(p, float) / np.linalg.norm(p) for p in v]) for k, v in sets.items()}


def run_ports(folder):
    """Every way of giving each port one of the turns about its contact that put ports back on places of ports, and how many of these ways make every swap one full turn."""
    out = {}
    for name, ports in port_sets().items():
        allowed = []
        for p in ports:
            fits = [0.0]
            for q in range(2, 13):
                for k in range(1, q):
                    x = ports @ solid(p, 360 * k / q).T
                    if all(abs(ports - y).sum(1).min() < 1e-9 for y in x) and not any(abs(360 * k / q - f) < 1e-9 for f in fits):
                        fits.append(360 * k / q)
            allowed.append(sorted(fits))
        turns = [[turned(0.5, p, f) for f in fits] for p, fits in zip(ports, allowed)]
        found, looked = [], 0

        def good(chosen):                                                                          # all swaps that use the port chosen last; the earlier ones have been seen
            last = len(chosen) - 1
            for a, b, c in itertools.permutations(range(len(chosen)), 3):
                if last in (a, b, c):
                    A, B, C = chosen[a], chosen[b], chosen[c]
                    if abs(B.conj().T @ C @ A.conj().T @ B @ C.conj().T @ A + np.eye(2)).max() > 1e-9:
                        return False
            return True

        todo = [()]
        while todo:
            picks = todo.pop()
            if len(picks) == len(ports):
                found.append([allowed[i][k] for i, k in enumerate(picks)])
                continue
            for k in range(len(turns[len(picks)])):
                looked += 1
                if good([turns[i][q] for i, q in enumerate(picks + (k,))]):
                    todo.append(picks + (k,))
        out[name] = {"turns that a port allows": allowed[0], "ways to choose": math.prod(len(f) for f in allowed), "ways that make every swap one full turn": len(found), "these": found[:4], "steps of the search": looked}
    save(folder, "ports", out)


# ---------------------------------------------------------------- closed blocks

BLOCKS = {4: ((2, 1), ((0, 0), (0, 0), (1, 0), (1, 0))), 6: ((3, 1), ((0, 0), (0, 0), (1, 0), (2, 0))), 8: ((2, 2), ((0, 0), (1, 0), (0, 1), (1, 1)))}


def block(size):
    """The contacts of a closed block: (voxel of the first kind, voxel of the second kind, port). The first kind comes first."""
    (p, q), go = BLOCKS[size]
    cells = [(x, y) for x in range(p) for y in range(q)]
    n = len(cells)
    return [(i, n + cells.index(((x + go[k][0]) % p, (y + go[k][1]) % q)), k) for i, (x, y) in enumerate(cells) for k in range(4)]


def at_places(ops, dims):
    """Operators at some voxels, nothing at the others."""
    out = sp.identity(1, format="csr", dtype=complex)
    for v, d in enumerate(dims):
        out = sp.kron(out, sp.csr_matrix(ops[v]) if v in ops else sp.identity(d, format="csr"), format="csr")
    return out


def rate(contacts, seats, n, degrees=NOTCH, hold=0.0, hands=None):
    """The medium with n charges, at most one on a voxel. seats: the units of turning of every voxel, 0 for one that does not turn."""
    V = len(seats)
    dims = [int(2 * S + 1) for S in seats]
    hands = hands or [1] * V
    places = [set(c) for c in itertools.combinations(range(V), n)]
    number = {frozenset(c): i for i, c in enumerate(places)}
    H = sp.csr_matrix((len(places) * math.prod(dims),) * 2, dtype=complex)
    for a, b, k in contacts:                                                                      # the charge goes from b to a: a opens and turns right, b shuts and turns left
        pairs = [(number[frozenset(c - {b} | {a})], i) for i, c in enumerate(places) if b in c and a not in c]
        if pairs:
            hop = sp.csr_matrix((np.ones(len(pairs)), np.array(pairs).T), shape=(len(places),) * 2)
            H = H - sp.kron(hop, at_places({a: seat_turn(seats[a], PORTS[k], hands[a] * degrees), b: seat_turn(seats[b], -PORTS[k], -hands[b] * degrees)}, dims), format="csr")
    H = H + H.conj().T
    if hold:
        for a, b, _ in contacts:
            for s in range(3):
                H = H - hold * sp.kron(sp.identity(len(places)), at_places({a: 2 * units(seats[a])[s], b: 2 * units(seats[b])[s]}, dims), format="csr")
    H.eliminate_zeros()
    return H.real.tocsr() if abs(H.imag).max() < 1e-13 else H


def patterns(contacts, V):
    """One choice of signs for every pattern of half turns through the rings: the contacts of a tree that reaches every voxel keep plus."""
    reached, tree = {contacts[0][0]}, set()
    while len(reached) < V:
        for i, (a, b, *_) in enumerate(contacts):
            if (a in reached) != (b in reached):
                reached |= {a, b}
                tree.add(i)
    free = [i for i in range(len(contacts)) if i not in tree]
    for bits in itertools.product((1, -1), repeat=len(free)):
        u = np.ones(len(contacts))
        u[free] = bits
        yield u


def one_charge(contacts, V, u, own=None):
    """What one charge does on contacts with signs u: a matrix. own: how far its own half unit is turned about the contact at each hop, in degrees."""
    d = 1 if own is None else 2
    H = np.zeros((V * d, V * d), complex)
    for (a, b, k), s in zip(contacts, u):
        W = np.eye(1) if own is None else turned(0.5, PORTS[k], own)
        H[a * d:a * d + d, b * d:b * d + d] -= s * W
        H[b * d:b * d + d, a * d:a * d + d] -= s * W.conj().T
    return H


def excluding(contacts, V, n, own=None):
    """The levels of n charges that exclude each other, for the patterns whose signs multiply to plus and to minus."""
    out = {1: [], -1: []}
    for u in patterns(contacts, V):
        e = np.linalg.eigvalsh(one_charge(contacts, V, u, own))
        out[int(round(u.prod()))] += [sum(c) for c in itertools.combinations(e, n)]
    return {s: np.sort(np.array(v, float)) for s, v in out.items()}


# ---------------------------------------------------------------- Q455

def run_levels(case, folder):
    out = {}
    if case in ("four", "six", "own"):
        size = 6 if case == "six" else 4
        contacts = block(size)
        whole = own_rate(contacts, size, 50.0) if case == "own" else None
        for n in range((2 if case == "own" else 1) * size + 1):
            H = whole[n] if case == "own" else rate(contacts, [0.5] * size, n)
            e = np.linalg.eigvalsh(H.toarray())
            other = excluding(contacts, size, n, 50.0 if case == "own" else None)
            miss = {s: float(abs(e - v).max()) if len(v) == len(e) else None for s, v in other.items()}
            out[n] = {"levels": len(e), "lowest": e[0], "largest difference, signs that multiply to plus": miss[1], "to minus": miss[-1]}
    else:
        out = with_light()
    save(folder, "levels_" + case, out)


def own_rate(contacts, V, degrees, thread=False):
    """The same medium for charges with half a unit of their own, at most two on a voxel, and then with their half units opposite. By number of charges.
    thread: every charge that goes in turns the voxel right and every one that goes out turns it left, whatever the count."""
    up, down = np.zeros((4, 4)), np.zeros((4, 4))                                               # the voxel holds nothing, one up, one down, or both; taking one off
    up[0, 1] = up[2, 3] = 1
    down[0, 2], down[1, 3] = 1, -1                                                                # the pair is (up down - down up), the one that no turn changes
    odd, even = np.diag([0, 1, 1, 0]), np.diag([1, 0, 0, 1])
    dims, H = [8] * V, sp.csr_matrix((8 ** V,) * 2, dtype=complex)

    def off(way, s):                                                                              # a charge goes: the count becomes even (left) if it was odd, and odd (right) if it was even
        b = (up, down)[s]
        return np.kron(b @ odd, turned(0.5, way, -NOTCH)) + np.kron(b @ even, turned(0.5, way, -NOTCH if thread else NOTCH))

    for a, b, k in contacts:
        W = turned(0.5, PORTS[k], degrees)
        for s, r in itertools.product(range(2), repeat=2):
            H = H - W[s, r] * at_places({a: off(PORTS[k], s).conj().T, b: off(-PORTS[k], r)}, dims)
    H = H + H.conj().T
    count = np.kron([0, 1, 1, 2], [1, 1])
    total = sum(np.kron(np.kron(np.ones(8 ** v), count), np.ones(8 ** (V - 1 - v))) for v in range(V))
    return [H[total == n][:, total == n] for n in range(2 * V + 1)]


def with_light(line=0.3, closing=0.2):
    """A ring of four voxels with a fifth on a branch. Each contact carries -1, 0 or 1 of light's lines, and at each voxel the lines out are the charges less what stands there."""
    contacts, ring, still = [(0, 2, 0), (1, 2, 1), (1, 3, 2), (0, 3, 3), (0, 4, 1)], (1, -1, 1, -1, 0), (0, 0, 1, 1, 0)
    V, E, out = 5, 5, {}
    for n in range(V + 1):
        states = []
        for c in itertools.combinations(range(V), n):
            for l in itertools.product((-1, 0, 1), repeat=E):
                flow = [0] * V
                for (a, b, _), x in zip(contacts, l):
                    flow[a] += x
                    flow[b] -= x
                if all(flow[v] == (v in c) - still[v] + (n - sum(still) and v == 4) * (sum(still) - n) for v in range(V)):  # what is left over stands on the branch
                    states.append((c, l))
        number, D = {s: i for i, s in enumerate(states)}, len(states)
        if not D:
            out[n] = {"levels": 0}
            continue
        cost = sp.diags([line * sum(x * x for x in l) for _, l in states], format="csr", dtype=complex)
        for i, (c, l) in enumerate(states):
            m = tuple(x + r for x, r in zip(l, ring))
            if (c, m) in number:
                cost = cost + sp.csr_matrix(([-closing, -closing], ([number[c, m], i], [i, number[c, m]])), shape=(D, D))
        turnstile, plain_sum = sp.kron(cost, sp.identity(2 ** V), format="csr"), {}
        hops = []
        for q, (a, b, k) in enumerate(contacts):
            rows = []
            for i, (c, l) in enumerate(states):
                if b in c and a not in c:
                    new = (tuple(sorted(set(c) - {b} | {a})), tuple(x + (j == q) for j, x in enumerate(l)))
                    if new in number:
                        rows.append((number[new], i, (-1) ** sum(min(a, b) < v < max(a, b) for v in c)))        # the last entry is the sign by order of the charges that exclude
            r = np.array(rows).reshape(-1, 3)
            hops.append([sp.csr_matrix((w, (r[:, 0], r[:, 1])), shape=(D, D), dtype=complex) for w in (np.ones(len(r)), r[:, 2])])
            part = sp.kron(hops[-1][0], at_places({a: turned(0.5, PORTS[k], NOTCH), b: turned(0.5, -PORTS[k], -NOTCH)}, [2] * V), format="csr")
            turnstile = turnstile - part - part.conj().T
        e = np.linalg.eigvalsh(turnstile.toarray())
        for s in (1, -1):
            H = cost.toarray()
            for q, h in enumerate(hops):
                H = H - (s if q == 0 else 1) * (h[1] + h[1].conj().T).toarray()
            plain_sum[s] = np.linalg.eigvalsh(H)
        other = np.sort(np.repeat(np.concatenate([plain_sum[1], plain_sum[-1]]), 2 ** (2 * V - E - 1)))
        out[n] = {"levels": len(e), "lowest": e[0], "largest difference": float(abs(e - other).max()) if len(e) == len(other) else None, "states of charges and lines": D}
    return out


# ---------------------------------------------------------------- added after the lines were fixed

def run_seats(folder):
    """The same block with voxels of both hands, with 3/2 units on the seats, with a notch that is a little off as a control, and with voxels that simply sit in
    one of their twelve ways, where a full turn of a voxel counts minus or plus."""
    out, contacts = {}, block(4)
    for name, seats, more in (("one voxel turns the other way", 0.5, dict(hands=[1, -1, 1, 1])), ("two turn the other way", 0.5, dict(hands=[1, -1, -1, 1])), ("3/2 units on each seat", 1.5, {}), ("control: 110 degrees", 0.5, dict(degrees=110))):
        out[name] = {}
        for n in (1, 2, 3):
            e = np.linalg.eigvalsh(rate(contacts, [seats] * 4, n, **more).toarray())
            other, times = excluding(contacts, 4, n), int((2 * seats + 1) ** 4 / 16)
            out[name][n] = {"levels": len(e), "largest difference, signs that multiply to plus": float(abs(e - np.repeat(other[1], times)).max()), "to minus": float(abs(e - np.repeat(other[-1], times)).max())}
    ways = twelve()
    for sign in (-1, 1):
        name = "twelve ways to sit, a full turn of a voxel counts %s" % ("minus" if sign < 0 else "plus")
        N = [sitting(ways, turned(0.5, p, NOTCH), sign) for p in PORTS]
        out[name] = {}
        for size, some in ((2, [(0, 1, k) for k in range(4)]), (4, contacts)):
            for n in range(1, size):
                places = list(itertools.combinations(range(size), n))
                H = sp.csr_matrix((len(places) * 12 ** size,) * 2)
                for a, b, k in some:
                    pairs = [(places.index(tuple(sorted(set(c) - {b} | {a}))), i) for i, c in enumerate(places) if b in c and a not in c]
                    hop = sp.csr_matrix((np.ones(len(pairs)), np.array(pairs).T), shape=(len(places),) * 2)
                    H = H - sp.kron(hop, at_places({a: N[k], b: N[k]}, [12] * size).real, format="csr")                # the second kind of voxel has its ports reversed and turns back: twice reversed
                H = H + H.T
                low = float(eigsh(H, k=1, which="SA", v0=np.random.default_rng(n).normal(size=H.shape[0]), tol=1e-11, ncv=30, return_eigenvectors=False)[0])
                least = {s: float(v[0]) for s, v in excluding(some, size, n).items()}
                out[name]["%d voxels, %d charges" % (size, n)] = {"lowest": low, "excluding, plus": least[1], "excluding, minus": least[-1], "plain": lowest(rate(some, [0] * size, n))["level"]}
    save(folder, "seats", out)


def many(contacts, V, n, S, thread=False):
    """The lowest level of n charges when any number of them may stand on a voxel and nothing is paid for it."""
    places = [c for c in itertools.product(range(n + 1), repeat=V) if sum(c) == n]
    number = {c: i for i, c in enumerate(places)}
    H = sp.csr_matrix((len(places) * int(2 * S + 1) ** V,) * 2, dtype=complex)
    for a, b, k in contacts:
        for x, y in itertools.product((0, 1), repeat=2):                                              # whether the count is odd afterwards, on a and on b
            rows = [(number[tuple(q + (v == a) - (v == b) for v, q in enumerate(c))], i, math.sqrt(c[b] * (c[a] + 1))) for i, c in enumerate(places) if c[b] and (c[a] + 1) % 2 == x and (c[b] - 1) % 2 == y]
            if rows:
                r = np.array(rows)
                hop = sp.csr_matrix((r[:, 2], (r[:, 0].astype(int), r[:, 1].astype(int))), shape=(len(places),) * 2)
                come, go = (1, -1) if thread else (1 if x else -1, 1 if y else -1)
                H = H - sp.kron(hop, at_places({a: turned(S, PORTS[k], come * NOTCH), b: turned(S, -PORTS[k], go * NOTCH)}, [int(2 * S + 1)] * V), format="csr")
    H = H + H.conj().T
    return float(eigsh(H, k=1, which="SA", v0=np.random.default_rng(n).normal(size=H.shape[0]), tol=1e-10, ncv=30, return_eigenvectors=False)[0])


def run_many(size, folder):
    """The same closed block with no limit to how many charges stand on a voxel, and nothing that it costs: does the notch alone keep them from sharing one wave?
    Then the plain screw thread, which turns the voxel right for every charge that goes in, also where one is in already."""
    V, contacts, out = int(size), block(int(size)), {}
    for n in (2, 3, 4):
        other = excluding(contacts, V, n)
        out[n] = {"notch": many(contacts, V, n, 0.5), "plain": many(contacts, V, n, 0), "screw thread": many(contacts, V, n, 0.5, True), "excluding, plus": float(other[1][0]), "excluding, minus": float(other[-1][0])}
    if V == 4:
        for n, H in enumerate(own_rate(contacts, V, 50.0, thread=True)[:5]):
            e, other = np.linalg.eigvalsh(H.toarray()), excluding(contacts, V, n, 50.0)
            out["screw thread, charges with half a unit of their own, at most two on a voxel: %d" % n] = {"lowest": e[0], "largest difference from excluding, plus": float(abs(e - other[1]).max()), "minus": float(abs(e - other[-1]).max())}
    save(folder, "many_" + size, out)


def twelve():
    """One matrix for each of the twelve ways a voxel with four fixed ports can sit, out of the 24 of the turns taken twice."""
    todo, found = [np.eye(2, dtype=complex)], [np.eye(2, dtype=complex)]
    while todo:
        g = todo.pop()
        for p in PORTS:
            h = turned(0.5, p, NOTCH) @ g
            if not any(abs(h - f).max() < 1e-9 for f in found):
                found.append(h)
                todo.append(h)
    assert len(found) == 24
    keep = []
    for g in found:
        if not any(abs(g + f).max() < 1e-9 for f in keep):
            keep.append(g)
    return keep


def sitting(ways, notch, sign):
    """Which way a voxel sits after a notch; a full turn on the way counts `sign`."""
    N = np.zeros((12, 12))
    for i, g in enumerate(ways):
        for j, h in enumerate(ways):
            if abs(notch @ g - h).max() < 1e-9:
                N[j, i] = 1
            elif abs(notch @ g + h).max() < 1e-9:
                N[j, i] = sign
    return N


# ---------------------------------------------------------------- Q456

def lowest(H, wide=14, degree=40, seed=1, tol=1e-8):
    """The lowest level, every state that has it, and the next level: a block of random starts, filtered again and again by a Chebyshev polynomial of H that
    lets through what lies low. Only the lowest level is worked to `tol`; the next one is good to a few digits."""
    n = H.shape[0]
    if n <= 1500:
        w, X = np.linalg.eigh(H.toarray())
        miss = 0.0
    else:
        rng = np.random.default_rng(seed)
        top = float(eigsh(H, k=1, which="LA", v0=rng.normal(size=n), tol=1e-3, return_eigenvectors=False)[0]) + 0.05   # nothing may lie above this
        X = np.linalg.qr(rng.normal(size=(n, wide)) + (1j * rng.normal(size=(n, wide)) if np.iscomplexobj(H.data) else 0))[0]
        cut = 0.0
        for _ in range(60):
            half, middle = (top - cut) / 2, (top + cut) / 2
            old, now = X, (H @ X - middle * X) / half
            for _ in range(degree - 1):
                old, now = now, 2 * (H @ now - middle * now) / half - old
                size = abs(now).max()
                old, now = old / size, now / size
            X = np.linalg.qr(now)[0]
            HX = H @ X
            w, v = np.linalg.eigh(X.conj().T @ HX)
            X, HX = X @ v, HX @ v
            cut = w[-1] if w[-1] > w[0] + 1e-3 else w[0] + 0.02 * (top - w[0])                       # the block may hold nothing but the lowest level, when many states have it
            near = w < w[0] + 1e-3                                                                 # levels that lie very close are worked as well, so that they are told apart
            miss = float(np.linalg.norm(HX[:, near] - X[:, near] * w[near], axis=0).max())
            if miss < tol:
                break
        assert miss < tol, miss
    same = w < w[0] + 1e-6
    return {"level": float(w[0]), "states": X[:, same], "how often": int(same.sum()), "all found": bool(not same[-1]), "next": float(w[~same][0]) if (~same).any() else None, "miss": miss}


def run_fill(folder):
    contacts, out = block(8), {}
    for n in range(9):
        two = excluding(contacts, 8, n)
        half = lowest(rate(contacts, [0.5] * 8, n))
        plain = lowest(rate(contacts, [0] * 8, n))
        H = rate(contacts, [1] * 8, n)
        whole = np.sort(eigsh(H, k=1, which="SA", v0=np.random.default_rng(n).normal(size=H.shape[0]), tol=1e-11, ncv=40)[0]) if n not in (0, 8) else [0.0]
        out[n] = {"notch, half a unit": half["level"], "how often": half["how often"] if half["all found"] else "%d or more" % half["how often"], "plain": plain["level"], "notch, a whole unit": float(whole[0]),
                  "excluding, signs that multiply to plus": two[1][0], "to minus": two[-1][0], "miss": half["miss"]}
    save(folder, "fill", out)


# ---------------------------------------------------------------- Q457

def across(L, signs):
    """What takes a charge from the second kind of voxel to the first, on L x L x L cells; signs[port][cell] on the contact of the first voxel of the cell."""
    n = np.arange(L ** 3).reshape(L, L, L)
    M = np.zeros((L ** 3, L ** 3))
    for k in range(4):
        there = n if k == 0 else np.roll(n, -1, axis=k - 1)
        np.add.at(M, (n.ravel(), there.ravel()), np.broadcast_to(signs[k], (L, L, L)).ravel())
    return M


def all_half(L=2):
    """Signs on a repeating block of L^3 cells that put half a turn through every six-ring; solved with numbers that are only odd or even."""
    e = np.vstack([np.zeros(3, int), np.eye(3, dtype=int)])
    name = lambda cell, k: 4 * int(np.ravel_multi_index(np.mod(cell, L), (L, L, L))) + k
    rows = set()
    for r in itertools.product(range(L), repeat=3):
        for i, j, k in itertools.permutations(range(4), 3):
            r_ = np.array(r)
            ring = [name(r_, i), name(r_ + e[i] - e[j], j), name(r_ + e[i] - e[j], k), name(r_ - e[j] + e[k], i), name(r_ - e[j] + e[k], j), name(r_, k)]
            rows.add(sum((1 << c) for c in set(c for c in ring if ring.count(c) % 2)) | 1 << 4 * L ** 3)
    pivots = {}
    for row in rows:
        for p, q in pivots.items():
            if row >> p & 1:
                row ^= q
        body = row & ((1 << 4 * L ** 3) - 1)
        assert body or not row, "no such pattern"
        if body:
            p = body.bit_length() - 1
            pivots = {a: (b ^ row if b >> p & 1 else b) for a, b in pivots.items()}
            pivots[p] = row
    u = np.ones(4 * L ** 3)
    for p, q in pivots.items():
        if q >> 4 * L ** 3 & 1:
            u[p] = -1
    return u.reshape(L, L, L, 4).transpose(3, 0, 1, 2), len(rows)


def endless(signs, points):
    """Energy for each voxel of the half-filled endless net whose signs repeat after L cells, on a grid of wave numbers."""
    L = signs.shape[1]
    n = np.arange(L ** 3).reshape(L, L, L)
    grid = (np.arange(points) + 0.5) * 2 * math.pi / points
    total = 0.0
    for q in itertools.product(grid, repeat=3):
        M = np.zeros((L ** 3, L ** 3), complex)
        for k in range(4):
            there = n if k == 0 else np.roll(n, -1, axis=k - 1)
            wraps = np.zeros((L, L, L)) if k == 0 else (np.arange(L) == L - 1).reshape([L if a == k - 1 else 1 for a in range(3)]) * np.ones((L, L, L))
            np.add.at(M, (n.ravel(), there.ravel()), (signs[k] * np.exp(1j * wraps * (q[k - 1] if k else 0))).ravel())
        total -= np.linalg.svd(M, compute_uv=False).sum()
    return total / points ** 3 / (2 * L ** 3)


def one_flipped(points, spread=60):
    """What it costs to flip the sign of one contact of the endless net: a sum over imaginary rates."""
    k = (np.arange(points) + 0.5) * 2 * math.pi / points
    one = np.exp(1j * k)[:, None, None]
    s_ = 1 + one + np.exp(1j * k)[None, :, None] + np.exp(1j * k)[None, None, :]
    g, along = (abs(s_) ** 2).ravel(), (s_.conj() * one).real.ravel()                             # along: what of the hop goes over the one contact; on average a quarter of g
    x, w = np.polynomial.legendre.leggauss(spread)
    total = 0.0
    for s, ws in zip((x + 1) / 2, w / 2):                                                        # the rate runs from nought to endless as s/(1 - s)
        r = 2 * s / (1 - s)
        inv = 1 / (r * r + g)
        here, there = r * inv.mean(), (along * inv).mean()
        total -= ws * 2 / (1 - s) ** 2 * math.log((1 - 2 * there) ** 2 + (2 * here) ** 2) / math.pi
    return total


def flipped_in(L):
    """The same for a closed block of L^3 cells, joined to itself with half a turn of phase along each of the three ways."""
    n = np.arange(L ** 3).reshape(L, L, L)
    E = []
    for s in (1, -1):
        M = np.zeros((L ** 3, L ** 3), complex)
        for k in range(4):
            u = np.ones((L, L, L), complex)
            if k == 1:
                u[0, 0, 0] = s
            if k:
                u *= np.exp(1j * math.pi / L)
            np.add.at(M, (n.ravel(), (n if k == 0 else np.roll(n, -1, axis=k - 1)).ravel()), u.ravel())
        E.append(-np.linalg.svd(M, compute_uv=False).sum())
    return E[1] - E[0]


def fuller(signs, points, shares):
    """Energy for each voxel at other shares of filled levels."""
    L, e = signs.shape[1], []
    n = np.arange(L ** 3).reshape(L, L, L)
    for q in itertools.product((np.arange(points) + 0.5) * 2 * math.pi / points, repeat=3):
        M = np.zeros((L ** 3, L ** 3), complex)
        for k in range(4):
            u = signs[k].astype(complex) * (np.exp(1j * (np.arange(L) == L - 1) * q[k - 1]).reshape([L if a == k - 1 else 1 for a in range(3)]) if k else 1)
            np.add.at(M, (n.ravel(), (n if k == 0 else np.roll(n, -1, axis=k - 1)).ravel()), u.ravel())
        s = np.linalg.svd(M, compute_uv=False)
        e += [-s, s]
    e = np.sort(np.concatenate(e))
    return {x: float(e[:int(round(x * len(e)))].sum() / len(e)) for x in shares}


def run_net(folder):
    out = {}
    rest = np.ones((4, 1, 1, 1))
    half, rings = all_half()
    out["energy for each voxel, rest"] = {p: endless(rest, p) for p in (16, 24)}
    out["energy for each voxel, half a turn through every six-ring"] = {p: endless(half, p) for p in (8, 12)}
    out["different rings in the block solved"] = rings
    out["one contact flipped, endless net, by grid of wave numbers"] = {p: one_flipped(p) for p in (32, 64, 96)}
    out["the same with more rates"] = one_flipped(64, 120)
    out["one contact flipped, by the sum on a grid of 6^3 and by all levels of a block of 6^3 cells with the same wave numbers"] = [one_flipped(6, 200), flipped_in(6)]
    blocks = {}
    for L in (6, 8, 10):
        u = np.ones((4, L, L, L))
        a = np.linalg.svd(across(L, u), compute_uv=False).sum()
        u[1, 0, 0, 0] = -1
        blocks[L] = a - np.linalg.svd(across(L, u), compute_uv=False).sum()
    out["one contact flipped, closed block of L^3 cells"] = blocks
    shares = (0.05, 0.1, 0.2, 0.3, 0.4, 0.5)
    out["added: other shares of filled levels, energy for each voxel with half a turn through every six-ring, less that at rest"] = {x: b - a for (x, b), a in zip(fuller(half, 10, shares).items(), fuller(np.ones((4, 2, 2, 2)), 10, shares).values())}
    L, rng = 8, np.random.default_rng(457)
    a = -np.linalg.svd(across(L, np.ones((4, L, L, L))), compute_uv=False).sum() / (2 * L ** 3)
    b = [-np.linalg.svd(across(L, rng.choice((1.0, -1.0), size=(4, L, L, L))), compute_uv=False).sum() / (2 * L ** 3) for _ in range(100)]
    out["1024 voxels, energy for each voxel"] = {"rest": a, "random signs, lowest of 100": min(b), "highest": max(b)}
    k = (np.arange(48) + 0.5) * 2 * math.pi / 48
    top, way = 0.0, np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 / math.sqrt(3)                 # the three steps from cell to cell, in contact lengths
    for q in itertools.product(k, repeat=3):
        z = np.exp(1j * np.array(q))
        s = 1 + z.sum()
        top = max(top, np.linalg.norm(way.T @ ((s.conjugate() * 1j * z).real / abs(s))))
    out["top speed of a charge, in t d/hbar"] = top
    save(folder, "net", out)


def run_straight(L, points, folder):
    """Two straight strings along the third way of the cells, L/2 cells apart, the edges of a strip of contacts with minus signs. Energy for each contact length of string."""
    n, long = np.arange(L * L).reshape(L, L), math.sqrt(8 / 3)
    u = np.ones((L, L))
    u[0, :L // 2] = -1
    total = 0.0
    for q in (np.arange(points) + 0.5) * math.pi / points:                                       # the other half of the wave numbers gives the same
        base = np.zeros((L * L, L * L), complex)
        np.add.at(base, (n.ravel(), n.ravel()), 1 + np.exp(1j * q))
        np.add.at(base, (n.ravel(), np.roll(n, -1, axis=1).ravel()), 1)
        E = []
        for s in (np.ones((L, L)), u):
            M = base.copy()
            np.add.at(M, (n.ravel(), np.roll(n, -1, axis=0).ravel()), s.ravel())
            E.append(-np.linalg.svd(M, compute_uv=False).sum())
        total += E[1] - E[0]
    save(folder, "straight_%d_%d" % (L, points), {"cells across": L, "wave numbers along": points, "energy for each contact length of one string": total / points / 2 / long})


def run_medium(points, folder):
    """The medium of section 9CD on one side of its surface: half a turn through all squares that face some of the three directions, and one contact flipped."""
    sys.path.insert(0, os.path.join(HERE, "..", "single"))
    from sg_ends import PLAIN, SPOTS, STEPS, at, bottom, crossings, pieces
    P = pieces(PLAIN, "short")
    zero = bottom(PLAIN)
    nothing = float(crossings(P, SPOTS["at rest"], zero)[0])
    grid = (np.arange(points) + 0.5) * 2 * math.pi / points
    out = {"cost at which an end costs just nothing": nothing}
    for side in (0.5, -0.5):
        cost, found = zero + nothing + side, {}
        stay = np.kron(np.diag([1, -1]), np.eye(4)) * cost
        for face in itertools.product((0, 1), repeat=3):
            cells = [(x, y) for x in range(2) for y in range(2)]
            total, least = 0.0, 9.0
            k = np.array(list(itertools.product(grid[:points // 2], grid[:points // 2], grid)))
            H = np.zeros((len(k), 32, 32), complex)
            for i, (x, y) in enumerate(cells):
                H[:, 8 * i:8 * i + 8, 8 * i:8 * i + 8] += P[(0, 0, 0)] + stay
                for d in STEPS[1:]:
                    lo = (x + min(d[0], 0), y + min(d[1], 0))                                     # the contact belongs to the lower of its two grains
                    sign = 1 if d[0] else (-1) ** (face[2] * lo[0]) if d[1] else (-1) ** (face[1] * lo[0] + face[0] * lo[1])
                    j = cells.index(((x + d[0]) % 2, (y + d[1]) % 2))
                    H[:, 8 * j:8 * j + 8, 8 * i:8 * i + 8] += sign * np.exp(-1j * (k @ np.array(d)))[:, None, None] * P[d]
            e = np.linalg.eigvalsh(H)
            found[str(face)] = {"energy for each grain": float(e[e < 0].sum() / len(k) / 4), "level nearest nought": float(abs(e).min()), "share of levels below nought": float((e < 0).mean())}
        rest = found["(0, 0, 0)"]["energy for each grain"]
        out["cost %+g" % side] = {"half turns through squares that face x, y, z: energy above rest for each grain": {f: dict(v, above=v["energy for each grain"] - rest) for f, v in found.items()},
                                  "one contact flipped": {g: flipped_there(P, cost, g) for g in (6, points)}, "the same, closed block of 6^3 grains": flipped_block(P, cost)}
    save(folder, "medium_%d" % points, out)


def flipped_there(P, cost, points, spread=40):
    from sg_ends import at
    grid = np.arange(points) * 2 * math.pi / points
    k = np.array(list(itertools.product(grid, repeat=3)))
    e, v = np.linalg.eigh(np.array([at(P, q, cost) for q in k]))
    wave = np.exp(1j * k[:, 0])
    V = np.zeros((16, 16), complex)
    V[8:, :8] = -2 * P[(1, 0, 0)]
    V[:8, 8:] = V[8:, :8].conj().T
    x, w = np.polynomial.legendre.leggauss(spread)
    total = 0.0
    for s, ws in zip((x + 1) / 2, w / 2):
        r = 4 * s / (1 - s)
        G = np.einsum("kab,kb,kcb->kac", v, 1 / (1j * r - e), v.conj(), optimize=True)
        here, fro = G.mean(0), (G * wave[:, None, None]).mean(0)                                   # fro: from the grain at nought to the next one
        back = (G * wave.conj()[:, None, None]).mean(0)
        total -= ws * 4 / (1 - s) ** 2 * math.log(abs(np.linalg.det(np.eye(16) - np.block([[here, back], [fro, here]]) @ V))) / math.pi
    return total


def flipped_block(P, cost, L=6):
    n = np.arange(L ** 3).reshape(L, L, L)
    H = np.kron(np.eye(L ** 3), P[(0, 0, 0)] + np.kron(np.diag([1, -1]), np.eye(4)) * cost)
    for d in list(P)[1:]:
        there = np.roll(n, tuple(-x for x in d), axis=(0, 1, 2))
        for a, b in zip(n.ravel(), there.ravel()):
            H[8 * b:8 * b + 8, 8 * a:8 * a + 8] += P[d]
    e = np.linalg.eigvalsh(H)
    b = n[1, 0, 0]
    H[8 * b:8 * b + 8, :8] *= -1
    H[:8, 8 * b:8 * b + 8] *= -1
    f = np.linalg.eigvalsh(H)
    return {"with half of all levels filled": float(f[:len(f) // 2].sum() - e[:len(e) // 2].sum()), "with all levels below nought filled": float(f[f < 0].sum() - e[e < 0].sum())}


# ---------------------------------------------------------------- Q458, Q459, Q460

def share_in(exact, H):
    """How much of the lowest level's states lies in the given states."""
    at_ = lowest(H, seed=2)
    assert at_.pop("all found")
    X = at_.pop("states")
    return dict(at_, share=float((abs(exact.conj().T @ X) ** 2).sum() / X.shape[1]))


def exact_states(contacts):
    at_ = lowest(rate(contacts, [0.5] * 8, 4))
    assert at_["how often"] == 6 and at_["all found"] and abs(at_["level"] + 8) < 1e-9, at_["level"]
    return at_["states"]


def run_angle(degrees, folder):
    """The share for one angle; for 0 the most that any way for the seats to stand could give."""
    contacts = block(8)
    exact = exact_states(contacts)
    if float(degrees) == 0:
        g = lowest(rate(contacts, [0] * 8, 4))["states"][:, 0]
        part = np.tensordot(g.conj(), exact.reshape(70, 256, 6), axes=1)
        out = {"share, at most": float(np.linalg.svd(part, compute_uv=False)[0] ** 2), "share, with the seats anyhow": float((abs(part) ** 2).sum() / 256)}
    else:
        out = share_in(exact, rate(contacts, [0.5] * 8, 4, degrees=float(degrees)))
    save(folder, "angle_" + degrees, dict({"degrees": float(degrees)}, **out))


def run_hold(J, folder):
    contacts = block(8)
    save(folder, "hold_" + J, dict({"J": float(J)}, **share_in(exact_states(contacts), rate(contacts, [0.5] * 8, 4, hold=float(J)))))


def run_stranger(folder):
    contacts, half, out = block(8), [0.5] * 7, {}
    cases = {"eight turnstiles": [0.5] * 8, "one that does not turn, among turnstiles": [0] + half, "one with a whole unit, among turnstiles": [1] + half, "one turnstile among voxels that do not turn": [0.5] + [0] * 7, "none turns": [0] * 8}
    for name, seats in cases.items():
        out[name] = {n: lowest(rate(contacts, seats, n))["level"] for n in (3, 4, 5)}
    cut = [c for c in contacts if c[0] != 0]
    e = min(-np.linalg.svd(one_charge(cut, 8, np.append(u, []))[:4, 4:], compute_uv=False).sum() for u in patterns_of(cut))
    out["excluding charges, one voxel cut out"] = e
    save(folder, "stranger", out)


def patterns_of(contacts):
    """All signs on the contacts, for a small block, without leaving out the ones that differ in name only at the first contact of each voxel of the first kind."""
    free = [i for i, c in enumerate(contacts) if c[2] != 0]
    for bits in itertools.product((1, -1), repeat=len(free)):
        u = np.ones(len(contacts))
        u[free] = bits
        yield u


# ---------------------------------------------------------------- Q461

def run_sky(folder):
    """A long string's weight for each length, in units of c^2/G, for charges with two states of spin whose top speed is light's."""
    planck, out = 1.616255e-35, {}
    with open(os.path.join(folder, "net.json")) as f:
        top = json.load(f)["top speed of a charge, in t d/hbar"]
    rows = [json.load(open(f)) for f in glob.glob(os.path.join(folder, "straight_*.json"))]
    rows = sorted((1 / r["cells across"], r["energy for each contact length of one string"]) for r in rows)
    slope, far = np.polyfit(*zip(*rows[:3]), 1)                                                      # two strings L/2 apart pull on each other about as 1/L; read off for endless L from the three largest nets
    tension = 2 * far / top                                                                          # in hbar c/d^2, two spin states
    out["string's energy for each contact length, in t, one spin state, by cells across"] = {"%d" % round(1 / x): y for x, y in rows}
    out["the same for strings far apart"] = far
    out["hop strength, in hbar c/d"] = 1 / top
    out["G mu/c^2 by contact length in m"] = {"%g" % d: tension * (planck / d) ** 2 for d in (5e-28, 1e-28, 1e-29, 1e-30, 1e-31, 1e-32)}
    out["in units of (Planck length/contact length)^2"] = tension
    out["contact length in m at which it is 1e-10"] = planck * math.sqrt(tension / 1e-10)
    out["at which it is 1e-17"] = planck * math.sqrt(tension / 1e-17)
    save(folder, "sky", out)


# ----------------------------------------------------------------

def save(folder, name, data):
    os.makedirs(folder, exist_ok=True)
    data = json.loads(json.dumps(data, default=float))
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(data, f, indent=1)
    print(name, json.dumps(data)[:3000])


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    command, rest, folder = a[0], a[1:-1], a[-1]
    {"swap": run_swap, "ports": run_ports, "levels": run_levels, "fill": run_fill, "net": run_net, "straight": lambda L, p, f: run_straight(int(L), int(p), f), "medium": lambda p, f: run_medium(int(p), f),
     "angle": run_angle, "hold": run_hold, "stranger": run_stranger, "seats": run_seats, "many": run_many, "sky": run_sky}[command](*rest, folder)
