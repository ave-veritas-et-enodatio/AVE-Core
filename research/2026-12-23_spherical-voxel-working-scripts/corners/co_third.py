"""Does a third sort of vacuum lie lower than the two that were compared? (Added after the lines, a closer look at Q1875 to Q1877.)

Usage: co_third.py patterns <foam> <start>  is there a pattern of ring signs that lies lower than all even? Start 0: whole patterns, all walls with
                                            so many corners odd. Start 1, 2, ...: downhill from signs at random, seam by seam (16 voxels)
       co_third.py unlocked                 how much of itself does the sea keep if the sign of one seam turns over at once? That times half of what
                                            a lit seam costs is what a vacuum can win at first by going over from one pattern of signs to the next
       co_third.py sums                     what halves win by turning against each other, in all three vacua; corners that never turn; some
                                            seams strong and the others dark
Energies in pairs for each corner, steps at light's cap, 24 kinds, as in co_balance.py.

Turning against each other: the state gets a factor g(J) for the turning J of one corner. That lowers the mean of F(J) and costs steps and pairs:
each of them swaps a half at the corner for another one, or brings two in, or takes two out. If halves stand at random, J before and J after hang
together only through the halves that stay. The best g is the lowest state of a small table in J. One corner at a time, and the gains added up.
In the seas the same is done a second way, by adding up all rounds of the pull between the halves of the ends (random phases).
Corners that never turn: of a step or pair only the part is left that turns no corner. With tied footprints that is a quarter of a step in the sea,
and half of a pair on one seam by itself.
"""
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import convolve2d

import co_balance as cb
from co_common import KINDS, load, net, save
from fp_common import Sea

E = 4 * cb.STEP


# ---------------------------------------------------------------- ring signs

def small_sea(which):
    x = net(which, 16)
    sea = Sea(x, False, ratio=cb.STEP)
    sea.phase = sea.phase[:2]
    return x, sea


def pattern(x, odd):
    """Seam signs with which just the walls in `odd` multiply to -1, by elimination over yes and no; None if a voxel or the box forbids it."""
    A = np.zeros((x.ns, x.nw + 1), bool)
    for w, ring in enumerate(x.rings):
        for _, e in ring:
            A[w, e] ^= True
        A[w, -1] = w in odd
    row, lead = 0, []
    for e in range(x.nw):
        hit = np.flatnonzero(A[row:, e])
        if len(hit):
            A[[row, row + hit[0]]] = A[[row + hit[0], row]]
            others = np.flatnonzero(A[:, e])
            A[others[others != row]] ^= A[row]
            lead.append(e)
            row += 1
            if row == x.ns:
                break
    if A[row:, -1].any():
        return None
    u = np.ones(x.nw)
    u[np.array(lead)[A[:row, -1]]] = -1
    assert all((ring_sign(u, ring) < 0) == (w in odd) for w, ring in enumerate(x.rings))
    return u


def ring_sign(u, ring):
    return np.prod([u[e] for _, e in ring])


def patterns(which, start):
    x, sea = small_sea(which)
    level = lambda u: sea.level(E, u) / x.n
    even = level(np.ones(x.nw))
    if start == 0:
        size = np.array([len(r) for r in x.rings])
        sets = {f"walls with {s} corners": set(np.flatnonzero(size == s)) for s in np.unique(size)}
        sets["all walls"] = set(range(x.ns))
        out = dict(even=even, odd={k: None if (u := pattern(x, v)) is None else level(u) for k, v in sets.items()})
        print(f"  {which:7s} all even {even:.4f}; odd:", {k: "not allowed" if v is None else round(v, 4) for k, v in out["odd"].items()})
    else:
        rng = np.random.default_rng(start)
        u = rng.choice((-1., 1.), x.nw)
        first = now = level(u)
        while True:
            before = now
            for e in rng.permutation(x.nw):
                u[e] *= -1
                new = level(u)
                if new < now - 1e-12:
                    now = new
                else:
                    u[e] *= -1
            if before - now < 1e-9:
                break
        odd = np.mean([ring_sign(u, ring) < 0 for ring in x.rings])
        out = dict(even=even, first=first, last=now, odd=float(odd))
        print(f"  {which:7s} all even {even:.4f}; from random signs {first:.4f} downhill to {now:.4f}, with {odd:.2f} of the rings still odd")
    save(f"third_patterns_{which}_{start}.json", out)


def unlocked():
    out = {}
    for which in ("kelvin", "1"):
        x, sea = small_sea(which)
        rng = np.random.default_rng(6)
        for name, u in (("even", np.ones(x.nw)), ("at random", rng.choice((-1., 1.), x.nw))):
            keep = []
            for e in rng.choice(x.nw, 12, replace=False):
                v, logs = u.copy(), []
                v[e] *= -1
                for ph in sea.phase:
                    W, _, Vh = np.linalg.svd(sea.table(E, u, ph))
                    W1, _, Vh1 = np.linalg.svd(sea.table(E, v, ph))
                    logs.append(np.linalg.slogdet((W1.conj().T @ W + Vh1 @ Vh.conj().T) / 2)[1])
                keep.append(float(np.exp(np.mean(logs))))
            out[f"{which}, {name}"] = dict(one_kind=float(np.mean(keep)), all_kinds=float(np.mean(np.array(keep) ** KINDS)))
            print(f"  {which:7s} ring signs {name}: one kind keeps {np.mean(keep):.3f} of itself ({min(keep):.3f} to {max(keep):.3f}), {KINDS} kinds {np.mean(np.array(keep) ** KINDS):.1e}", flush=True)
    save("third_unlocked.json", out)


# ---------------------------------------------------------------- halves that turn against each other

MOST = 140                                              # more halves than this never stand at one corner


def ways():
    """For K halves at random: the distribution of J (in halves), K by K."""
    w = np.zeros((MOST + 3, MOST + 3))
    w[0, 0] = 1
    for K in range(1, MOST + 3):
        w[K] = one_more(w[K - 1])
    return w


def one_more(v):
    """One more half at random: from J (index 2 J) up with (J + 1) / (2 J + 1), down with J / (2 J + 1)."""
    a = np.arange(len(v))
    out = np.zeros(len(v))
    out[1:] += (v * (a + 2) / (2 * (a + 1)))[:-1]
    out[:-1] += (v * a / (2 * (a + 1)))[1:]
    return out


WAYS = ways()
UP = np.array([one_more(row) for row in np.eye(MOST + 3)])  # UP[a, b]: from 2 J = a to b with one half more


def best_factor(corner, swaps, adds, m, an_end_more=0.):
    """corner[n, l]: chance of n halves of ends and l of seams at the corner. swaps[K], adds[K]: how much of the energy of steps and pairs, all
    four seams, is in moves that swap one of K + 1 halves for another, or bring two to K halves (and back). Returns what the best g(J) wins."""
    J = np.arange(MOST + 3) / 2
    w, ends = np.zeros(MOST + 3), np.zeros(MOST + 3)
    for (n, l), p in np.ndenumerate(corner):
        w += p * WAYS[n + l]
        ends += p * n * WAYS[n + l]
    use = w > 1e-14
    cost = cb.F(J, m)[use] - an_end_more * ends[use] / w[use]
    move = np.zeros((MOST + 3, MOST + 3))
    for K in np.flatnonzero(swaps):
        move += swaps[K] * (UP.T * WAYS[K]) @ UP
    for K in np.flatnonzero(adds):
        half = adds[K] / 2 * WAYS[K][:, None] * (UP @ UP)
        move += half + half.T
    move = move[np.ix_(use, use)]
    root = np.sqrt(w[use])
    table = (np.diag(move.sum(1)) - move) / root / root[:, None] + np.diag(cost)
    return float(w[use] @ cost - np.linalg.eigvalsh(table)[0])


def sea_corner(n, places):
    """Ends at a corner at random over the places there, seams lit half of the time, an even number of halves in all."""
    p = n / places
    x = np.array([1.])
    for _ in range(places):
        x = np.convolve(x, [1 - p, p])
    out = np.outer(x, np.array([1, 4, 6, 4, 1]) / 16)
    out[(np.add.outer(np.arange(len(x)), np.arange(5)) % 2) == 1] = 0
    return out / out.sum()


def rest_of_sea(n, places, odd):
    """Number of halves that stay when one end and one seam move: all other places and three seams, odd or even in number."""
    p = n / places
    x = np.array([1.])
    for _ in range(places - 1):
        x = np.convolve(x, [1 - p, p])
    x = np.convolve(x, np.array([1, 3, 3, 1]) / 8)
    x[np.arange(len(x)) % 2 != odd] = 0
    out = np.zeros(MOST + 1)
    out[:len(x)] = x
    return out / out.sum()


def in_a_sea(level, m, more):
    """Half of the moves swap, half of them add two or take two."""
    each_level, each = level(E)
    n, moving = KINDS * each, 2 * KINDS * (E * each - each_level)       # steps and pairs of all kinds on the four seams of a corner
    return best_factor(sea_corner(n, 4 * KINDS), moving / 2 * rest_of_sea(n, 4 * KINDS, 1), moving / 2 * rest_of_sea(n, 4 * KINDS, 0), m, more)


def in_seams(state, m):
    """From the empty side: four seams, each in the same state over its number of pairs."""
    phi, T = np.array(state["phi"]), np.array(state["moving"])          # T[k]: energy in the moves between k and k + 1 pairs
    k = np.arange(len(phi))
    h = k + k % 2
    one = np.zeros((h.max() + 1, 2))
    np.add.at(one, (k, k % 2), phi ** 2)                                # ends and footprint halves of one seam at one corner
    corner, three = np.ones((1, 1)), None
    for _ in range(4):
        three = corner
        corner = convolve2d(corner, one)
    others = np.zeros(MOST + 1)
    for (n, l), p in np.ndenumerate(three):
        others[n + l] += p
    swaps, adds = np.zeros(MOST + 1), np.zeros(MOST + 1)
    for a, t in enumerate(T):
        to = np.zeros(MOST + 1)
        to[a:] = others[:MOST + 1 - a]                                  # beside the moving halves this seam has a others: a even adds, a odd swaps
        (swaps if a % 2 else adds)[:] += 4 * t * to
    return best_factor(corner, swaps, adds, m)


def by_seams(N, m, E0, strong=4, part=1., most=10):
    """As cb.by_seams, with `strong` seams at a corner and the others dark; `part` of a pair or step; F left out if m is None."""
    k = np.arange(most + 1)
    h = k + k % 2
    make = -part * np.sqrt(np.arange(1, most + 1) * np.maximum(4 * N - np.arange(most), 0))
    T = np.diag(make, 1) + np.diag(make, -1)
    G = np.array([0. if m is None else cb.halves(K, m) for K in range(strong * h.max() + 1)])
    phi = np.exp(-k / 1.)
    phi /= np.linalg.norm(phi)
    last = np.inf
    for _ in range(400):
        q = np.bincount(h, phi ** 2, minlength=h.max() + 1)
        rest = np.ones(1)
        for _ in range(strong - 1):
            rest = np.convolve(rest, q)
        corner = np.array([rest @ G[a:a + len(rest)] for a in h])
        phi = phi + np.abs(np.linalg.eigh(np.diag(2 * k * E0 + 2 * corner) + T)[1][:, 0])
        phi /= np.linalg.norm(phi)
        q = np.bincount(h, phi ** 2, minlength=h.max() + 1)
        now = strong / 2 * phi @ (np.diag(2. * k * E0) + T) @ phi + np.convolve(rest_of(q, strong - 1), q) @ G
        if abs(now - last) < 1e-10:
            break
        last = now
    return dict(energy=float(now), phi=phi.tolist(), moving=(-2 * phi[1:] * phi[:-1] * make).tolist())


def rest_of(q, times):
    out = np.ones(1)
    for _ in range(times):
        out = np.convolve(out, q)
    return out


def rounds(u, x, sea, taus):
    """<M(tau) M(0)> of the ends' halves at one corner, one kind and one of three parts, mean over every third corner."""
    out, sz, at_ = np.zeros(len(taus)), np.tile([1., -1.], x.n), range(0, x.n, 3)
    for ph in sea.phase:
        W, s, Vh = np.linalg.svd(sea.table(E, u, ph))
        V = Vh.conj().T
        for v in at_:
            at = slice(2 * v, 2 * v + 2)
            M = (W[at].conj().T * sz[at]) @ W[at] - (V[at].conj().T * sz[at]) @ V[at]
            for k, tau in enumerate(taus):
                d = np.exp(-tau * s)
                out[k] += (np.abs(M) ** 2 * d[:, None] * d[None]).sum() / 16
    return out / len(sea.phase) / len(at_)


def by_rounds(u, x, sea, ms):
    taus = np.r_[0., np.geomspace(5e-3, 3., 18)]
    g = CubicSpline(taus, np.log(rounds(u, x, sea, taus)))
    t = np.r_[0., np.geomspace(1e-4, 3., 400)]
    y, w = np.exp(g(t)), np.linspace(0, 300, 4001)
    p = KINDS * 2 * np.array([np.trapezoid(y * np.cos(a * t), t) for a in w])
    out = []
    for m in ms:
        A = 2 / np.sqrt(m * m + 4 * (3 * KINDS * y[0] + 1.5)) / cb.PAIR     # slope of F over J (J + 1), at the mean of J (J + 1)
        out.append(float(-3 * np.trapezoid(np.log1p(2 * A * p) - 2 * A * p, w) / (2 * np.pi)))
    return out


def sums():
    stored, ms, out = load("sea_kelvin.json"), (0, 4, 8), []
    even, rand = cb.Level(stored["prices"], stored["even"]), cb.Level(stored["prices"], stored["random"])
    x, sea = small_sea("kelvin")
    way = dict(full=by_rounds(np.ones(x.nw), x, sea, ms), signs=by_rounds(np.random.default_rng(1).choice((-1., 1.), x.nw), x, sea, ms))
    for i, m in enumerate(ms):
        r = cb.both(stored, KINDS, m)
        E0, full = r["full_bare_price"], r["full_energy"]
        seams = by_seams(KINDS, m, E0)
        assert abs(seams["energy"] - r["seams_bare"]) < 1e-6
        wins = dict(full=in_a_sea(even, m, r["full_an_end_more"]), signs=in_a_sea(rand, m, r["full_an_end_more"]), seams=in_seams(seams, m))
        row = dict(m=m, wins=wins, rounds={k: v[i] for k, v in way.items()}, lead={k: r["lead"][k] - wins[k] + wins["full"] for k in ("signs", "seams")},
                   lead_before={k: r["lead"][k] for k in ("signs", "seams")})
        still = dict(sea=KINDS / 4 * cb.one_by_one(4 * E0), seams=by_seams(KINDS, None, E0, part=.5)["energy"])
        row["never_turn"] = {k: v - full for k, v in still.items()}
        row["strong_seams"] = {z: by_seams(KINDS, m, E0, z)["energy"] - full for z in (1, 2, 3)}
        out.append(row)
        show = lambda d: {k: round(float(v), 2) for k, v in d.items()}
        print(f"  m {m}: halves that turn against each other win", show(wins), "(adding up rounds:", show(row["rounds"]), "); the other vacuum then lies higher by", show(row["lead"]), "instead of", show(row["lead_before"]))
        print(f"       corners that never turn lie higher by", show(row["never_turn"]), "; so many strong seams at a corner, the others dark:", show(row["strong_seams"]))
    save("third_sums.json", out)


if __name__ == "__main__":
    if sys.argv[1] == "patterns":
        patterns(sys.argv[2], int(sys.argv[3]))
    else:
        {"unlocked": unlocked, "sums": sums}[sys.argv[1]]()
