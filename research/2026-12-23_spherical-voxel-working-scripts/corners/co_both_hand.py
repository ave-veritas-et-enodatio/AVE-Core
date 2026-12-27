"""Question 157y, the small sums beside co_both.py: seams between unlike corners, new voxels, the minus coming in bit by bit, and ports that don't hand an end on straight.

Usage: co_both_hand.py seams                          24 kinds, 1, 2, 3 kinds: what a seam between a finished and a plain corner costs, how a new corner fares while its own seams grow, a first patch
       co_both_hand.py patches                        how large a finished patch in a plain vacuum, or a plain one in a finished vacuum, must be before it spreads; with the part and without
       co_both_hand.py stars                          the same seams in full, at most two pairs, on five corners: do pairs of different kinds on one seam shut each other out there?
       co_both_hand.py slant net pairs degrees ...    one corner among finished ones, ports at these angles: a trade of two unlike ends there counts e^{i th}, th from 0 to 180 degrees
       co_both_hand.py free net what starts           a finished vacuum whose ports may turn a passing spin any way (what: spin) and add phases as well (both): how low does it go?
       co_both_hand.py signs starts                   Kelvin's voxel, finished, mean over closings, if each port may count a plus or minus, one for electrons and another for positrons
       co_both_hand.py product sort starts            plain switches in Kelvin's foam without end, each corner in a state of its own, alike from voxel to voxel: a limit from above.
                                                      sort: what a port may add, as in co_both.py even. The best mounts are kept, as starts for the sums in full
Unit: a pair, 619 kJ at a voxel distance of 1e-31 m.
"""
import heapq
import itertools
import sys
from types import SimpleNamespace

import numpy as np
import scipy.optimize

from co_both import PRICE, STEP, Mixed, Mounts, best_signs, turned_by
from co_common import OUT, load, save
from co_odd import grid, phases, vacuum
from co_settle import corner, near
from co_switch import ALL_FLIP, PLAIN, Switches, closed, flip_rule, tables
from co_wind import places


def alike(K, g=1.):
    """Level of one seam between two finished corners or two plain ones, K kinds, no ring: 4 K ways to make a pair, none in the way of another. g: the seam's pull."""
    return 4 * K * (PRICE - np.sqrt(PRICE ** 2 + g * g))


def unlike(K, g=1.):
    """The same between a finished and a plain corner: a trade counts a minus at one end and a plus at the other, so all pairs of the seam shut each other out."""
    return PRICE - np.sqrt(PRICE ** 2 + 4 * K * g * g)


def seams():
    rows = []
    for K in (1, 2, 3, 24):
        wall = unlike(K) - alike(K)
        own = scipy.optimize.brentq(lambda g: 3 * (unlike(K, g) - alike(K, g)) - wall, .05, 1.)
        rows.append(dict(kinds=K, alike=alike(K), unlike=unlike(K), wall=wall, own=own))
        print(f"{K} kinds: a seam between like corners {alike(K):.3f}, between a finished and a plain one {unlike(K):.3f}, so it costs {wall:.3f} pairs ({wall * 619:.0f} kJ); a corner among four finished ones "
              f"{4 * wall:.1f} pairs; a new corner with one finished neighbor goes over as long as its own three seams pull less than {own:.2f} of a full one, if all three lead to plain corners")
    side = (1 / (8 * np.sqrt(2))) ** (1 / 3)
    cut = 12 * side / 2                                 # seams through a square of one voxel distance, by lot: half their length for each volume
    for lead in (.032 * 24, .091 * 24):
        wall = cut * rows[3]["wall"]
        far = 2 * wall / (6 * lead)
        print(f"24 kinds, Kelvin's foam, {cut:.2f} seams through a square, lead {lead:.2f} pairs a corner, the part not counted: a round patch grows by itself from {far:.1f} voxel distances on, "
              f"{4 / 3 * np.pi * far ** 3:.0f} voxels, and costs {4 / 3 * np.pi * far ** 2 * wall:.0f} pairs until then")
        rows.append(dict(lead=lead, radius=far, cost=4 / 3 * np.pi * far ** 2 * wall))
    save("both_hand_seams.json", rows)


def grown(center, most):
    """A patch on Kelvin's foam, corner by corner, always the one with most neighbors in the patch and then the one nearest to the middle: how many seams lead out of it."""
    first = min((p for p in itertools.product(range(-3, 8), repeat=3) if corner(p)), key=lambda p: (sum((np.array(p) - center) ** 2), p))
    inside, out, heap, many, new = {first}, {}, [], [4], first
    while len(inside) < most:
        for q in near(new):
            if q not in inside:
                out[q] = out.get(q, 0) + 1
                heapq.heappush(heap, (-out[q], int(sum((np.array(q) - center) ** 2)), q))
        while True:
            k, _, new = heapq.heappop(heap)
            if new not in inside and -k == out[new]:
                break
        inside.add(new)
        many.append(many[-1] + 4 - 2 * out[new])
    return many


def patches(most=3000):
    """How large a patch of the other sort must be before it spreads by itself, if all its seams outward cost what they do by hand and each of its corners wins the rest."""
    where = [p for p in itertools.product(range(4), repeat=3) if sum(corner(np.array(p) + d) for d in itertools.product(range(-2, 3), repeat=3) if sum(np.square(d)) == 5) == 24][0]       # the middle of a voxel
    low = np.min([grown(np.array(c), most) for c in (where, np.array(where) + (2, 0, 0), next(p for p in itertools.product(range(4), repeat=3) if corner(p)))], 0)
    side = (1 / (8 * np.sqrt(2))) ** (1 / 3)
    cut, rows = 12 * side / 2, []                       # seams through a square of one voxel distance, by lot: half their length for each volume
    print("seams that lead out of a patch of 1, 2, 4, 6, 12, 24, 48 corners:", [int(low[n - 1]) for n in (1, 2, 4, 6, 12, 24, 48)])
    for K, parts in ((1, (0., .111)), (24, (0., 1., 1.5))):
        wall = unlike(K) - alike(K)
        for lead, part in itertools.product((.032 * K, .091 * K), parts):
            win = abs(lead - part)
            E, far = wall * low - win * np.arange(1, most + 1), 2 * cut * wall / (6 * win)
            top, ball = int(np.argmax(E)), 4 / 3 * np.pi * far ** 2 * cut * wall
            small = top < .8 * most
            rows.append(dict(kinds=K, lead=lead, part=part, patch="finished" if lead > part else "plain", corners=top + 1 if small else 8 * np.pi * far ** 3, hump=float(E[top]) if small else ball, radius=far))
            r = rows[-1]
            print(f"{K} kinds, lead {lead:.3f} and part {part:.3f} pairs a corner: a {r['patch']} patch in the other vacuum spreads by itself from {r['corners']:.0f} corners on; until then it costs {r['hump']:.2f} pairs, "
                  f"{r['hump'] * .619:.2f} MJ (as a ball: {far:.1f} voxel distances)")
    save("both_hand_patches.json", rows)


def stars(name="whole"):
    """Corner 0 with its four seams, the others off, next corners finished."""
    n, rows = closed(name)[0].n, []
    for kinds, (way, degrees) in itertools.product((1, 2, 3), ((1, 0.), (-1, 0.), (-1, 120.))):
        t = Mixed(name, [way] + [-1] * (n - 1), [degrees > 0] + [True] * (n - 1), 2, kinds)
        s = best_signs(name) * np.array([0 in ab for ab in t.net.seams], float)
        E = t.ground(Mounts(t, [0], s, 0, "none").amps(), t.turns(np.array([degrees] + [120.] * (n - 1))), None, 1e-7)[0]
        many = [c for c in itertools.product(range(3), repeat=4) if sum(c) <= 2 and (way < 0 or max(c) < 2)]       # by hand: four seams that hold any number of pairs, or one each
        at, H = {c: i for i, c in enumerate(many)}, np.diag([2 * PRICE * sum(c) for c in many])
        for c, p in itertools.product(many, range(4)):
            d = c[:p] + (c[p] + 1,) + c[p + 1:]
            if d in at:
                H[at[c], at[d]] = H[at[d], at[c]] = 2 * np.sqrt(kinds * d[p])
        hand = np.linalg.eigvalsh(H)[0] if (way, degrees) != (-1, 0.) else None
        rows.append(dict(kinds=kinds, way=way, degrees=degrees, level=E, hand=hand))
        print(f"{kinds} kinds, at most two pairs, four seams only, next corners finished, {way:+d}, {degrees:g} degrees: {E:.4f}", "" if hand is None else f"by hand {hand:.4f}", flush=True)
    save("both_hand_stars.json", rows)


def slant(name, pairs, degrees, steps=(0, 30, 60, 90, 120, 150, 180)):
    n = closed(name)[0].n
    t = Mixed(name, [1] + [-1] * (n - 1), [True] * n, pairs)
    st = Switches(n, t.net.seams, pairs or None, way=[PLAIN] + [ALL_FLIP] * (n - 1)).state
    here = sum(1 << k + 2 * n * q for k in (0, 1) for q in (0, 1))       # the four switches of corner 0
    sign, over = [x[3].copy() for x in t.lists], []
    for start, place, _, _ in t.lists:                  # how many ends at corner 0 a move jumps over, and which way
        row = np.repeat(np.arange(t.rows), np.diff(start))
        d = (st[row] ^ st[place]) & here
        jumped = np.where(d > 0, np.bitwise_count(st[place] & here & (d - 1)), 0).astype(int)
        over.append(np.where((st[row] & d) > 0, jumped, -jumped))
    mounts = [Mounts(t, [0], best_signs(name), 0)]
    known = [x for f in OUT.glob(f"both_corner_{name}_finished-straight_+_0_2_*.json") for x in load(f.name) if "frame" in x]
    if known:
        mounts.append(Mounts(t, [0], best_signs(name), min(known, key=lambda x: x["level"]), "none"))
    rows = []
    for d in degrees:
        levels = []
        for th in steps:
            t.lists = [(a, p, k, (g * np.exp(1j * np.radians(th) * e)).astype(np.complex64)) for (a, p, k, _), g, e in zip(t.lists, sign, over)]
            levels.append(min(t.ground(m.amps(), t.turns(np.array([d] + [120.] * (n - 1))), None, 2e-6)[0] for m in mounts))
        rows.append(dict(net=name, pairs=pairs, degrees=d, trade=list(steps), level=levels))
        print(f"{name}, at most {pairs or 'all'} pairs, ports at {d:g} degrees; a trade counts {list(steps)} degrees: {np.round(levels, 4).tolist()}", flush=True)
    save(f"both_hand_slant_{name}_{pairs}_{'_'.join(f'{d:g}' for d in degrees)}.json", rows)


def finished(name):
    """The finished vacuum's level by what its ports do: a turn for what passes each port, what electrons and positrons count there, and the seams' signs. Exact, since ends that exclude run free.
    mirror: -1 if positrons step against the electrons at every seam."""
    net, straight = closed(name)
    (X1, X2, T), at, n = tables(net.way, straight), places(net)[0], net.n

    def level(R, fe, fp, s, mirror=1):
        e_, p_, D = PRICE * np.eye(2 * n, dtype=complex), PRICE * np.eye(2 * n, dtype=complex), np.zeros((2 * n, 2 * n), complex)
        for e, (a, b) in enumerate(net.seams):
            (ca, pa), (cb, pb) = at[e]
            Ra, Rb, A, B = R[ca][pa], R[cb][pb], slice(2 * a, 2 * a + 2), slice(2 * b, 2 * b + 2)
            hop = -STEP * s[e] * Rb.T @ T[e] @ Ra.conj()
            for h, f, sign in ((e_, fe, 1), (p_, fp, mirror)):
                h[B, A] += sign * hop * f[cb, pb] * np.conj(f[ca, pa])
                h[A, B] += sign * (hop * f[cb, pb] * np.conj(f[ca, pa])).conj().T
            D[A, B] += s[e] * fe[ca, pa] * fp[cb, pb] * Ra.T @ X1[e] @ Rb
            D[B, A] -= s[e] * fe[cb, pb] * fp[ca, pa] * Rb.T @ X2[e] @ Ra
        w = np.linalg.eigvalsh(np.block([[e_, D], [D.conj().T, -p_.T]]))
        return (2 * n * PRICE + w[w < 0].sum()) / n
    return level, net, at


def free(name, what, starts):
    """The finished vacuum's level if each port turns what passes by any turn, and adds a phase, one for electrons and one for positrons."""
    of_ports, net, _ = finished(name)
    level0, s0, _, sets = flip_rule(*closed(name), PRICE)
    n, wide, rng = net.n, 5 if what == "both" else 3, np.random.default_rng(7)

    def level(y, s):
        y = y.reshape(n, 4, wide)
        phases = [np.exp(1j * y[:, :, 3 + q]) if what == "both" else np.ones((n, 4)) for q in (0, 1)]
        return of_ports([[turned_by(y[c, p, :3]) for p in range(4)] for c in range(n)], *phases, s)
    got = []
    for k in range(starts):                             # from nearly straight, from a little off, then any turn and any signs
        s, y = s0 if k < 2 else sets[rng.integers(len(sets))], rng.normal(size=n * 4 * wide) * (.01, .3, 2.)[min(k, 2)]
        got.append(float(scipy.optimize.minimize(level, y, args=(s,), method="L-BFGS-B", options=dict(maxiter=120, maxfun=12000)).fun))
    print(f"{name}, finished, ports free ({what}): straight {level(np.zeros(n * 4 * wide), s0):.5f} (co_switch.py {level0:.5f}), from nearly straight {got[0]:.5f}, lowest of {starts} starts {min(got):.5f}; "
          f"no turn and no phase can bring ends that exclude below {2 * PRICE - 2 * np.sqrt(PRICE ** 2 + 4 * STEP ** 2 + 4):.4f}", flush=True)
    save(f"both_hand_free_{name}_{what}_{starts}.json", dict(net=name, what=what, straight=level0, levels=got))


def own_signs(starts):
    """Kelvin's voxel, finished, mean over eight ways to close it, if each port may count a plus or minus, one for electrons and another for positrons: seam by seam the best of all signs, again and again."""
    level, net, at = finished("kelvin")
    straight, rng, rows = [[np.eye(2)] * 4] * net.n, np.random.default_rng([157, 5]), []
    waves = [z[:, 0] for z in phases(net, grid(2, half=False))]
    options = [x for x in itertools.product((1, -1), repeat=4) if x[2] == 1]    # electron and positron at the seam's one end, then at the other; all four turned over is no change

    def mean(x, mirror):
        out = []
        for z in waves:
            fe, fp = np.ones((net.n, 4), complex), np.ones((net.n, 4), complex)
            for ((ca, pa), (cb, pb)), (ea, qa, eb, qb), turn in zip(at, x, z):
                fe[ca, pa], fp[ca, pa], fe[cb, pb], fp[cb, pb] = ea, qa, eb * turn, qb * turn.conj()
            out.append(level(straight, fe, fp, np.ones(len(x)), mirror))
        return float(np.mean(out))
    for mirror in (1, -1):
        for start in range(starts):
            x = [(int(-g), int(-g), 1, 1) for g in vacuum("kelvin")] if not start else [options[i] for i in rng.integers(len(options), size=len(at))]
            first = now = mean(x, mirror)
            while True:
                last = now
                for e in rng.permutation(len(x)):
                    got = [mean(x[:e] + [o] + x[e + 1:], mirror) for o in options]
                    if min(got) < now - 1e-9:
                        now, x = min(got), x[:e] + [options[int(np.argmin(got))]] + x[e + 1:]
                if now > last - 1e-9:
                    break
            rows.append(dict(mirror=mirror, start=start, first=first, level=now, signs=x))
        these = [r for r in rows if r["mirror"] == mirror]
        print(f"kelvin, finished, positrons step {'like' if mirror > 0 else 'against'} electrons, ports may add signs: the flip rule's own signs {these[0]['first']:.5f}, from there {these[0]['level']:.5f}, "
              f"lowest of {starts} starts {min(r['level'] for r in these):.5f}", flush=True)
    save(f"both_hand_signs_{starts}.json", rows)


def product(sort, starts, rounds=600):
    kind, _, rule = sort.partition(".")
    P = np.array([[0, 1], [0, 0]], complex)
    ops = []
    for i in range(4):
        o = np.eye(1)
        for k in range(4):
            o = np.kron(o, P if k == i else np.eye(2))
        ops.append(o)
    count = sum(o.conj().T @ o for o in ops)
    net, straight = closed("kelvin")
    t = SimpleNamespace(net=net, n=net.n, at=places(net)[0])
    t.X1, t.X2, t.T = tables(net.way, straight)
    t.amps, rows = lambda s, U, V: Mixed.amps(t, s, U, V), []

    def moves(O):
        e, p = O[:, :2], O[:, 2:]
        return np.array([[np.outer(e[b].conj(), e[a]), np.outer(p[b].conj(), p[a]), np.outer(e[a].conj(), p[b].conj()), np.outer(e[b].conj(), p[a].conj())] for a, b in net.seams])
    for start in range(starts):
        rng, m, last = np.random.default_rng([5, start]), Mounts(t, list(range(t.n)), best_signs("kelvin"), start + 1, kind, [rule or "q+"] * len(net.seams)), 9.
        psi = rng.normal(size=(t.n, 16)) + 1j * rng.normal(size=(t.n, 16))
        psi /= np.linalg.norm(psi, axis=1)[:, None]
        for k in range(rounds):
            O = np.array([[np.vdot(x, o @ x) for o in ops] for x in psi])
            if k % 3 == 0:
                m.fit(moves(O), 20)
            A = m.amps()
            for c in range(t.n):                        # one corner after the other in the field of the others
                f, e, p = np.zeros(4, complex), O[:, :2], O[:, 2:]
                for i, (a, b) in enumerate(net.seams):
                    if a == c:
                        f[:2] += A[i, 0].T @ e[b].conj() + (A[i, 2] @ p[b].conj()).conj()
                        f[2:] += A[i, 1].T @ p[b].conj() + (A[i, 3].T @ e[b].conj()).conj()
                    if b == c:
                        f[:2] += (A[i, 0] @ e[a]).conj() + (A[i, 3] @ p[a].conj()).conj()
                        f[2:] += (A[i, 1] @ p[a]).conj() + (A[i, 2].T @ e[a].conj()).conj()
                h = sum(z * o for z, o in zip(f, ops))
                psi[c] = np.linalg.eigh(PRICE * count + h + h.conj().T)[1][:, 0]
                O[c] = [np.vdot(psi[c], o @ psi[c]) for o in ops]
            E = PRICE * sum(np.vdot(x, count @ x).real for x in psi) + m.energy(moves(O)).sum()
            if k > 30 and abs(last - E) < 1e-9:
                break
            last = E
        rows.append(dict(level=float(E / t.n), signs=m.s.tolist(), frame=np.stack([m.frame.real, m.frame.imag]).tolist(), phase=np.angle(m.phase).tolist()))
    rows.sort(key=lambda x: x["level"])
    best, rows = [x for i, x in enumerate(rows) if not i or x["level"] > rows[i - 1]["level"] + 1e-4][:5], [x["level"] for x in rows]
    print(f"Kelvin's foam without end, plain switches, ports may add {sort}, each corner in a state of its own: lowest of {starts} starts {rows[0]:.4f} a corner; then {np.round(rows[1:5], 4).tolist()}", flush=True)
    save(f"both_hand_product_{sort}_{starts}.json", dict(sort=sort, levels=rows, best=best))


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "slant":
        slant(arg[0], int(arg[1]), [float(x) for x in arg[2:]])
    elif what == "free":
        free(arg[0], arg[1], int(arg[2]))
    elif what == "signs":
        own_signs(int(arg[0]))
    elif what == "product":
        product(arg[0], int(arg[1]))
    else:
        dict(seams=seams, stars=stars, patches=patches)[what]()
