"""Lines Q834 to Q837 (section 9HD): the counts of closed lines on the four-port net, their hand in space, how a half unit led along them reads it, and what a notch leaves.
Places in quarters of a repeat. The gaps' net is the voxels' net moved by half a repeat along an axis, that is by 2.  Writes out/count.json.
Run as: python3 ln_count.py PATH_TO_ln_rings (built from ln_rings.c)"""
import collections, itertools, json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
AX = 2 * np.eye(3)
rng = np.random.default_rng(834)
out = {}


def pair(a, b, c, d):
    """Signed share of the directions from which the straight piece a-b is seen to cross c-d, times 2 (Gauss, worked out exactly for straight pieces)."""
    r12, r34, r13, r14, r23, r24 = b - a, d - c, c - a, d - a, c - b, d - b
    n = [np.cross(r13, r14), np.cross(r14, r24), np.cross(r24, r23), np.cross(r23, r13)]
    l = [np.linalg.norm(x, axis=-1) for x in n]
    ok = np.minimum.reduce(l) > 1e-9
    u = [x / np.where(ok, y, 1)[..., None] for x, y in zip(n, l)]
    om = sum(np.arcsin(np.clip((u[i] * u[(i + 1) % 4]).sum(-1), -1, 1)) for i in range(4))
    return np.where(ok, om * np.sign((np.cross(r34, r12) * r13).sum(-1)), 0) / (2 * np.pi)


def link(P, Q, same=False):
    """Link of closed lines P and Q (arrays ..., n, 3); with same=True the hand (writhe) of P."""
    a, b = P[..., :, None, :], np.roll(P, -1, -2)[..., :, None, :]
    c, d = Q[..., None, :, :], np.roll(Q, -1, -2)[..., None, :, :]
    a, b, c, d = np.broadcast_arrays(a, b, c, d)
    w = pair(a, b, c, d)
    if same:
        i = np.arange(P.shape[-2])
        w[..., i, i] = 0
    return w.sum((-1, -2)) / 2


def lines(exe, n):
    """All closed lines of n contacts, as places (m, n, 3) and as directions."""
    txt = subprocess.run([exe, str(n)], capture_output=True, text=True).stdout.split('\n')
    k = txt.index('odd')
    even, odd = txt[:k], [x for x in txt[k + 1:] if x]
    por = np.array([[int(c) for c in x] for x in even + odd])
    sg = np.array([[1 if (i % 2 == 0) == (j < len(even)) else -1 for i in range(n)] for j in range(len(por))])
    step = T[por] * sg[..., None]
    P = np.concatenate([np.zeros((len(por), 1, 3), int), np.cumsum(step, 1)[:, :-1]], 1)
    return P.astype(float), step, por, sg


# ---- Q834: slips on a closed block of L^3 repeats
def block(L):
    """Voxels, contacts (from an even place along a port), and for every contact c of the gaps' net the six voxel contacts of the ring round it, with signs.
    A gaps' contact is named by the voxels' contact that lies half a repeat back along x."""
    ev = [p for p in itertools.product(range(4 * L), repeat=3) if len({x % 2 for x in p}) == 1 and p[0] % 2 == 0 and sum(p) % 4 == 0]
    num = {p: i for i, p in enumerate(ev)}
    od = {tuple((np.array(p) + T[0]) % (4 * L)): i for p, i in num.items()}
    con = lambda p, t: 4 * num[tuple(np.array(p) % (4 * L))] + t
    ring = np.zeros((4 * len(ev), 6), int)
    sign = np.zeros((4 * len(ev), 6), int)
    for p, i in num.items():
        for t in range(4):
            g = np.array(p) + [2, 0, 0]                        # the even end of the gaps' contact; it runs along T[t]
            mid2 = 2 * g + T[t]                                # twice its middle
            o = [s for s in range(4) if s != t]
            # the ring round it: corners at mid +- ...; found as the closed line of six voxels nearest to the contact's middle
            q = []
            for e in ev_near(g, L):
                for s in range(4):
                    m = 2 * e + T[s] - mid2
                    if s != t and m @ T[t] == 0 and m @ m == 8:
                        q.append((tuple(e), s, m))
            assert len(q) == 6
            for j, (e, s, m) in enumerate(q):
                ring[4 * i + t, j] = con(e, s)
                sign[4 * i + t, j] = np.sign(np.cross(m, T[s]) @ T[t])     # right-handed round the direction of the contact
    return ev, num, ring, sign


def ev_near(g, L):
    r = range(-4, 5)
    for x in itertools.product(r, repeat=3):
        e = g + np.array(x)
        if len({v % 2 for v in e}) == 1 and e[0] % 2 == 0 and e.sum() % 4 == 0:
            yield e


def moved(ev, num, L, s):
    """Contact c moved by the vector s from the voxels' net to the gaps' net, in the names used for gaps' contacts."""
    return np.array([4 * num[tuple((np.array(p) + s - [2, 0, 0]) % (4 * L))] + t for p in ev for t in range(4)])


def q834():
    res = {}
    for L in (2, 3):
        ev, num, ring, sign = block(L)
        M = 4 * len(ev)
        lines_of = lambda w: (w[ring] * sign).sum(1)
        shifts = {a + b: moved(ev, num, L, (2 if b == '+' else -2) * np.eye(3, dtype=int)['xyz'.index(a)]) for a in 'xyz' for b in '+-'}
        # a turn of one voxel's angle by a whole turn: +1 on its contacts out of an even voxel, -1 into an odd one
        turn = []
        for v in range(len(ev)):
            a = np.zeros(M, int); a[4 * v:4 * v + 4] = 1
            turn.append(a)
        odd = collections.defaultdict(list)
        for p, i in num.items():
            for t in range(4):
                odd[tuple((np.array(p) + T[t]) % (4 * L))].append(4 * i + t)
        for v, cs in odd.items():
            a = np.zeros(M, int); a[cs] = -1
            turn.append(a)
        turn = np.array(turn)
        assert max(len(c) for c in odd.values()) == 4
        bad = collections.Counter()
        ends = 0
        # ends of lines: the sum of lines at every gap
        gap = np.array([[4 * i + t for t in range(4)] for i in range(len(ev))])
        for _ in range(500):
            w = rng.integers(-2, 3, M)
            n = lines_of(w)
            ends = max(ends, abs(n[gap].sum(1)).max())
            Q = {k: int(w @ n[s]) for k, s in shifts.items()}
            bad['forward and back differ'] += any(Q[a + '+'] != Q[a + '-'] for a in 'xyz')
            k = rng.integers(-3, 4, len(turn))
            w2 = w + k @ turn
            n2 = lines_of(w2)
            bad['lines changed by whole turns'] += (n2 != n).any()
            bad['count changed by whole turns'] += any(int(w2 @ n2[s]) != Q[a] for a, s in shifts.items())
            c = rng.integers(M)
            w3 = w.copy(); w3[c] += 1
            n3 = lines_of(w3)
            for a in 'xyz':
                bad['one slip changes the count by something else'] += int(w3 @ n3[shifts[a + '+']]) - Q[a + '+'] != n[shifts[a + '+'][c]] + n[shifts[a + '-'][c]]
        res[f'{len(ev) * 2} voxels'] = dict(patterns=500, ends=int(ends), **{k: int(v) for k, v in bad.items()})
    return res


def vol(p, q, r, s):
    return np.einsum('...i,...i', np.cross(q - p, r - p), s - p)


TOP = np.array([0.317, 0.213, 40.127])
EVEN = np.array([p for p in itertools.product(range(-18, 19), repeat=3) if len({x % 2 for x in p}) == 1 and p[0] % 2 == 0 and sum(p) % 4 == 0])
ENDS = np.concatenate([EVEN[:, None] + 0 * T[None], EVEN[:, None] + T[None]], -1).reshape(-1, 6).astype(float)      # contact 4 i + t: from EVEN[i] to EVEN[i] + T[t]
WHERE = {tuple(e): i for i, e in enumerate(EVEN)}


def through(P):
    """How often each contact of the voxels' net runs through the cone from TOP over the closed line P (upwards through a right-handed line counts +1)."""
    w = np.zeros(len(ENDS))
    a, b = ENDS[:, :3], ENDS[:, 3:]
    for p, q in zip(P, np.roll(P, -1, 0)):
        va, vb = vol(TOP, p, q, a), vol(TOP, p, q, b)
        s = np.array([vol(a, b, x, y) for x, y in ((TOP, p), (p, q), (q, TOP))])
        off = np.minimum(np.abs(va), np.abs(vb)) > 1e-6        # a contact in line with the piece p-q lies in the plane and does not run through
        hit = off & (va * vb < 0) & ((s > 1e-6).all(0) | (s < -1e-6).all(0))
        w += hit * np.sign(vb - va)
    return w


def on_contacts(P, s):
    """The closed line P moved by -s, as steps along (+1) and against (-1) the voxels' contacts."""
    n = np.zeros(len(ENDS))
    R = np.round(P - s).astype(int)
    for p, q in zip(R, np.roll(R, -1, 0)):
        u, v, g = (p, q, 1) if p[0] % 2 == 0 else (q, p, -1)
        n[4 * WHERE[tuple(u)] + int(np.argmax((T == v - u).all(1)))] += g
    return n


def alike(P):
    """One line of each kind under the net's 24 turns and mirrors that keep even places even, and under moving it."""
    ops = [np.eye(3, dtype=int)[list(p)] * np.array(s) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]
    ops = [o for o in ops if {tuple(x) for x in T @ o} == {tuple(x) for x in T}]
    assert len(ops) == 24
    seen, keep = set(), []
    for i, p in enumerate(P.astype(int)):
        key = []
        for o in ops:
            q = p @ o
            e = q[q[:, 0] % 2 == 0]
            q = q - e[np.lexsort(e.T)[0]]
            key.append(tuple(sorted(map(tuple, q))))
        key = min(key)
        if key not in seen:
            seen.add(key)
            keep.append(i)
    return keep


def partner(P, most):
    """The shortest closed line of the same net that is linked with P and does not touch it; None if it would have more than `most` contacts, 'never' if there is none at all."""
    w = through(P).astype(int)
    taken = {tuple(p) for p in np.round(P).astype(int)}
    odd = {tuple(e + t): None for e in EVEN for t in T}
    place = {**{tuple(e): i for i, e in enumerate(EVEN)}, **{o: len(EVEN) + j for j, o in enumerate(odd)}}
    M = len(place)
    to = -np.ones((M, 4), int)
    up = np.zeros((M, 4), int)
    for i, e in enumerate(EVEN):
        if tuple(e) in taken:
            continue
        for t in range(4):
            o = tuple(e + T[t])
            if o not in taken:
                j = place[o]
                to[i, t], up[i, t] = j, w[4 * i + t]
                to[j, t], up[j, t] = i, -w[4 * i + t]
    names = list(place)
    high = np.full(M, 99)                                      # if every contact left over is a mere step of a height, no closed line whatever is linked with P
    even = True
    for v in range(M):
        if high[v] == 99 and (to[v] >= 0).any():
            high[v], todo = 0, [v]
            while todo:
                x = todo.pop()
                for t in range(4):
                    j = to[x, t]
                    if j >= 0 and high[j] == 99:
                        high[j] = high[x] + up[x, t]
                        todo.append(j)
                    elif j >= 0 and high[j] != high[x] + up[x, t]:
                        even = False
    if even:
        return 'never'
    best = None
    starts = np.unique(np.nonzero(((up != 0) & (to >= 0)).any(1))[0])
    for v in starts:
        came = -np.ones((M, 5), int)                      # 5: how often through, -2..2
        came[v, 2] = -2
        front = np.array([[v, 2]])
        for d in range(1, most + 1):
            f = np.repeat(front, 4, 0)
            t = np.tile(np.arange(4), len(front))
            j, k = to[f[:, 0], t], f[:, 1] + up[f[:, 0], t]
            ok = (j >= 0) & (k >= 0) & (k <= 4)
            j, k, f = j[ok], k[ok], f[ok]
            ok = came[j, k] == -1
            j, k, f = j[ok], k[ok], f[ok]
            came[j, k] = 5 * f[:, 0] + f[:, 1]
            front = np.unique(np.stack([j, k], 1), axis=0)
            if len(front) == 0:
                break
            hit = [x for x in (0, 1, 3, 4) if came[v, x] >= 0]
            if hit:
                most = d - 1
                path, at = [], 5 * v + hit[0]
                while came[at // 5, at % 5] != -2:
                    path.append(names[at // 5])
                    at = came[at // 5, at % 5]
                best = np.array(path)
                break
    return best


def q834_two(exe):
    """Two closed lines of the gaps' net that do not touch: which can be linked at all, and what the counts say of both together."""
    res, pairs = {}, []
    most = 24
    for n in (6, 8, 10, 12, 14, 16):
        P, _, _, sg = lines(exe, n)
        P = P + (sg[:, 0] < 0)[:, None, None] * T[0]           # a line that starts at an odd place starts at (1, 1, 1), not at the corner
        reps = alike(P)
        got = collections.Counter()
        for i in reps:
            Q = partner(P[i], most if n < 16 else 16)
            got['none' if Q is None else Q if isinstance(Q, str) else len(Q)] += 1
            if Q is not None and not isinstance(Q, str):
                if len(P[i]) + len(Q) < sum(map(len, out.get('smallest_linked', [range(99)]))):
                    out['smallest_linked'] = [P[i].astype(int).tolist(), Q.tolist()]
                pairs.append((P[i], Q.astype(float)))
        res[n] = dict(kinds=len(reps), shortest_partner={str(k): v for k, v in sorted(got.items(), key=str)})
        print(n, res[n], flush=True)
    linked = len(pairs)
    pool = [p for n in (6, 8, 10, 12, 14) for p in lines(exe, n)[0][:1]] + [p for p, _ in pairs]
    while len(pairs) < linked + 200:                           # and pairs that are not linked
        i, j = rng.integers(len(pool), size=2)
        m = rng.integers(-1, 2, 3)
        Q = pool[j] + np.array([m[1] + m[2], m[0] + m[2], m[0] + m[1]]) * 2
        if not (np.abs(pool[i][:, None] - Q[None]).sum(-1) < .5).any():
            pairs.append((pool[i], Q))
    wrong, worst, seen = 0, 0., collections.Counter()
    for P, Q in pairs:
        if rng.random() < .5:
            Q = Q[::-1]
        P, Q = P + [2, 0, 0], Q + [2, 0, 0]
        k = float(link(P, Q))
        w1, w2 = through(P), through(Q)
        for a in range(3):
            n1, n2 = on_contacts(P, AX[a]), on_contacts(Q, AX[a])
            both, own = (w1 + w2) @ (n1 + n2), w1 @ n1 + w2 @ n2
            wrong += abs(both - own - 2 * k) > 1e-6
            worst = max(worst, abs(w1 @ n1 - link(P, P - AX[a])), abs(w2 @ n2 - link(Q, Q - AX[a])))
        seen[round(k)] += 1
    return dict(shortest=res, pairs=len(pairs), links_seen={str(k): v for k, v in sorted(seen.items())}, wrong=int(wrong), own_count_against_link_with_the_moved_line=float(worst))


# ---- Q836, Q837
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def along(d, s):
    """Half unit that points along d (s = 1) or against it (s = -1)."""
    d = s * d / np.linalg.norm(d)
    v = np.array([1 + d[2], d[0] + 1j * d[1]]) if d[2] > -.999 else np.array([0, 1.])
    return v / np.linalg.norm(v)


def led_round(step, s):
    v = [along(d, s) for d in step]
    return np.prod([v[(i + 1) % len(v)].conj() @ v[i] for i in range(len(v))])


def notch(step, hand):
    q = np.eye(2, dtype=complex)
    for d in step:
        e = d / np.linalg.norm(d)
        q = (np.cos(np.pi / 3) * np.eye(2) - 1j * hand * np.sin(np.pi / 3) * np.tensordot(e, S, 1)) @ q
    return q


if __name__ == '__main__':
    exe = sys.argv[1]
    out['Q834_slips'] = q834()
    print(out['Q834_slips'])
    out['Q834_two_lines'] = q834_two(exe)
    print(out['Q834_two_lines'])
    tab, worst, phase, size, notches = {}, 0., 0., 0., 0.
    for n in (6, 8, 10, 12, 14, 16, 18):
        P, step, por, sg = lines(exe, n)
        hand = np.concatenate([link(p, p, True) for p in np.array_split(P, max(1, len(P) // 2000))])
        Q = np.stack([np.concatenate([link(p, p - AX[a]) for p in np.array_split(P, max(1, len(P) // 2000))]) for a in range(3)], 1)
        q = np.round(Q).astype(int)
        assert abs(Q - q).max() < 1e-7
        worst = max(worst, float(abs(hand - q.mean(1)).max()))
        kinds = collections.Counter(tuple(sorted(x)) for x in q.tolist())
        third = collections.Counter(q.sum(1).tolist())
        tab[n] = dict(lines=len(P), hand_in_thirds={str(k): v for k, v in sorted(third.items())}, counts={str(k): v for k, v in sorted(kinds.items())},
                      whole_on_all_axes=int((q == 1).all(1).sum() + (q == -1).all(1).sum()))
        if (q == 1).all(1).any() and 'smallest_whole' not in out:
            i = int(np.argmax((q == 1).all(1)))
            out['smallest_whole'] = dict(contacts=n, ports=por[i].tolist(), signs=sg[i].tolist(), places=P[i].astype(int).tolist())
        if (q.sum(1) != 0).any() and 'smallest_handed' not in out:
            i = int(np.argmax(q.sum(1) > 0))
            out['smallest_handed'] = dict(contacts=n, counts=q[i].tolist(), places=P[i].astype(int).tolist())
        if n == 8:
            i = int(np.argmax(abs(q).sum(1)))
            out['ring_of_eight'] = dict(counts=q[i].tolist(), places=P[i].astype(int).tolist())
        if n <= 14:
            for i in range(len(P)):
                for s in (1, -1):
                    z = led_round(step[i], s)
                    phase = max(phase, abs(z / abs(z) + np.exp(-1j * np.pi * s * hand[i])))
                    size = max(size, abs(abs(z) - (2 / 3)**(n / 2)))
                    m = notch(step[i], s)
                    notches = max(notches, min(abs(m - np.eye(2)).max(), abs(m + np.eye(2)).max()))
        print(n, tab[n], flush=True)
    out['Q835'] = dict(table=tab, hand_against_mean_of_counts=worst)
    out['Q836'] = dict(phase_against_minus_exp_of_half_turn_times_hand=float(phase), size_against_root_two_thirds=float(size), up_to=14)
    out['Q837'] = dict(notch_against_plus_or_minus_nothing=float(notches), up_to=14)
    print(out['Q836'], out['Q837'], worst)
    json.dump(out, open(os.path.join(HERE, 'out', 'count.json'), 'w'), indent=1)
