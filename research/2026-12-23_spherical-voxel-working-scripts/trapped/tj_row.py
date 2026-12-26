"""Half turns at the two ends of a row of waves at a port. Lines Q2249 to Q2253 and Q2255. A code of its own, apart from ../stages and ../barrier.

A cubic net, spacing one, levels in beats. At each voxel stand N waves, one behind the other, each with a left and a right part of two spins:

    H(k) = [[ K(k), W(k) ], [ W(k)+, -K(k) ]],   K = sum of sin k_i sigma_i  (a wall turns the spin by half a turn about its own line),
    W(k) = T(k) - a (from n + 1 to n) - b (from n - 1 to n),   T(k) = t sum of (1 - cos k_i)  (the tie at each wall)

Steps of section 9DP's even row, as used in section 9UC: a = 0.6327, b = 0.2582, t = 0.7030 beats.
ends        the leak and the hands at the two ends for rows of several lengths
table       which of the two half turns does what: with and without the flip (open or closed row), with and without the turning of the spin
ways        ways from a row with a light half to one without, drawn at random with complex steps: does the row open?
struck      disturbances at one end that keep charge, or that make and take pairs
rounds      closed rows drawn at random, closed plainly or with a mirror in the joint: how many light halves?
cost        what the two ends cost the filled levels
Writes out/row.json."""
import json
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
from scipy.optimize import minimize                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
HOP = 0.75 * (2 / np.sqrt(3)) / 1.232
A, B, TIE = 0.9 * HOP, 0.9 / 2.45 * HOP, HOP
REACH = A + B
I2, X, Y, Z = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
S = (X, Y, Z)
dB = lambda x: float(20 * np.log10(x))


def steps(N, closed=False, a=A, b=B):
    J = -a * np.eye(N, k=1, dtype=complex) - b * np.eye(N, k=-1)
    if closed:
        J[N - 1, 0] -= a
        J[0, N - 1] -= b
    return J


def cross(k, turn=True):
    """What a wall does to one half; turn=False: the same without turning the spin"""
    return sum(np.sin(k[i]) * (S[i] if turn else I2) for i in range(3))


def H(k, N, closed=False, turn=True):
    W = steps(N, closed) + TIE * sum(1 - np.cos(k)) * np.eye(N)
    K = np.kron(np.eye(N), cross(k, turn))
    W = np.kron(W, I2)
    return np.block([[K, W], [W.conj().T, -K]])


def ends():
    out = []
    for N in (14, 20, 24, 26, 27, 28, 29, 30, 32):
        u, s, vh = np.linalg.svd(steps(N))
        L, R = u[:, -1], vh[-1].conj()                                        # the left part's wave, the right part's
        out.append(dict(waves=N, leak=float(s[-1]), dB_under_a_beat=dB(1 / s[-1]) if s[-1] > 1e-14 else None,
                        left_at=int(np.argmax(abs(L))) + 1, right_at=int(np.argmax(abs(R))) + 1))
    # hands of the light waves in slow motion, taken at one end
    N, k = 40, np.array([0.03, -0.05, 0.02])
    e, V = np.linalg.eigh(H(k, N))
    near = np.argsort(abs(e))[:4]
    hands = []
    for sgn in (1, -1):
        pair = [j for j in near if np.sign(e[j]) == sgn]
        U = V[:, pair]
        first = np.tile(np.repeat(np.arange(N) < N // 2, 2), 2)
        p, C = np.linalg.eigh(U[first].conj().T @ U[first])
        for m in range(2):
            v = U @ C[:, m]
            hands.append([float(p[m]), float((abs(v[:2 * N])**2).sum() - (abs(v[2 * N:])**2).sum()), float(abs(e[pair[0]]) / np.linalg.norm(np.sin(k)))])
    even = {r["waves"]: r["dB_under_a_beat"] for r in out if r["dB_under_a_beat"]}
    each = (even[32] - even[14]) / 18
    return dict(rows=out, dB_a_wave=each, waves_for_110_6_dB_by_the_rate=110.6 / each, by_one_rows_own_leak=26 + (110.6 - even[26]) / each, hands=hands)


def table(N=30, grid=12):
    ks = 2 * np.pi * np.arange(grid) / grid - np.pi
    pts = [np.array([x, y, z]) for x in ks for y in ks for z in ks]
    out = {}
    corners = [np.pi * np.array(c) for c in np.ndindex(2, 2, 2)]
    # closed row, spin turned: least level over all waves, from a grid and a search
    q = 2 * np.pi * np.arange(400) / 400
    loop = A * np.exp(1j * q) + B * np.exp(-1j * q)
    level = lambda k: np.sqrt((np.sin(k)**2).sum() + np.min(abs(TIE * sum(1 - np.cos(k)) - loop))**2)
    best = min(minimize(level, p, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-10)).fun for p in pts[::29] + corners)
    out["turned, no flip: least level, beats"] = float(best)
    # open row, spin turned: light halves at the eight resting points
    out["turned, flip: levels under 1e-3 at the resting points (each end has two spins)"] = [int((abs(np.linalg.eigvalsh(H(c, N))) < 1e-3).sum()) for c in corners]
    # open row, spin not turned: where are the end waves at nought? the share of directions round a small sphere in which the level passes nought
    rng = np.random.default_rng(2250)
    d = rng.normal(size=(300, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    small = 0.3
    lev = lambda k, turn: np.sort(np.linalg.eigvalsh(H(k, N, turn=turn)))[2 * N - 2:2 * N + 2]
    plain, spun = [], []
    for u in d[:60]:
        for store, turn in ((plain, False), (spun, True)):
            store.append([float(abs(x)) for x in lev(small * u, turn)])
    out["not turned, flip: least and largest of the four end levels on a small sphere, over its radius"] = [float(np.min(plain) / small), float(np.max(plain) / small)]
    out["turned, flip: the same"] = [float(np.min(spun) / small), float(np.max(spun) / small)]
    flat = []
    for u in d[:40]:                                                          # directions in the plane where the three crossings add up to nought
        w = u - u.mean()
        w /= np.linalg.norm(w)
        t = np.array([w[0], w[1], -np.arcsin(np.sin(small * w[0]) + np.sin(small * w[1])) / small]) * small
        flat.append(float(np.max(abs(lev(t, False)))))
    out["not turned, flip: largest end level on the surface sum of sin k = 0 (beats)"] = max(flat)
    up = np.kron(np.eye(2 * N), Z)                                            # spin along z in a light wave: free if the wall does not turn it
    e, V = np.linalg.eigh(H(np.array([0.0, 0.2, 0.1]), N, turn=False))
    near = np.argsort(abs(e))[:4]
    out["not turned: spin commutes with the level"] = float(np.linalg.norm(H(np.array([0.1, 0.2, 0.1]), N, turn=False) @ up - up @ H(np.array([0.1, 0.2, 0.1]), N, turn=False)))
    return out


def ways(draws=300):
    """From a loop round nought to one beside it. Each way is a random curve in the shift M and the two steps, all complex; the least size of the row's
    balance |M + a e^(iq) + b e^(-iq)| over the way and over q"""
    rng, worst, rows = np.random.default_rng(2251), 0.0, []
    count = lambda p: int(round(np.angle(np.roll(f(p, qs), -1) / f(p, qs)).sum() / (2 * np.pi)))
    f = lambda p, q: p[0] + p[1] * np.exp(1j * q) + p[2] * np.exp(-1j * q)
    qs = 2 * np.pi * np.arange(720) / 720
    c = lambda s: s * (rng.normal() + 1j * rng.normal())
    made = 0
    while made < draws:
        p0, p1 = np.array([c(0.2), c(1), c(0.3)]), np.array([c(1.2), c(0.6), c(0.6)])
        if min(abs(f(p0, qs)).min(), abs(f(p1, qs)).min()) < 0.05 or abs(count(p0)) != 1 or count(p1) != 0:
            continue
        mid = [np.array([c(0.6), c(0.6), c(0.6)]) for _ in range(2)]
        way = lambda s: (1 - s) * p0 + s * p1 + np.sin(np.pi * s) * mid[0] + np.sin(2 * np.pi * s) * mid[1]
        ss = np.linspace(0, 1, 241)
        size = np.array([abs(f(way(s), qs)) for s in ss])
        i, j = np.unravel_index(np.argmin(size), size.shape)
        starts = [(ss[i], qs[j])] + [(ss[m], qs[int(np.argmin(size[m]))]) for m in np.argsort(size.min(axis=1))[1:4]]
        low = min(minimize(lambda z: abs(f(way(np.clip(z[0], 0, 1)), z[1])), st, method="Nelder-Mead", options=dict(xatol=1e-11, fatol=1e-13, maxiter=2000)).fun
                  for st in starts)
        usual = np.median(size)
        rows.append(float(low / usual))
        made += 1
    return dict(ways=draws, worst=max(rows), closed_all_the_way=int(sum(r > 1e-3 for r in rows)))


def end_states(Hk, N, part, count):
    """The `count` states nearest nought that sit in the first half of the row"""
    e, V = np.linalg.eigh(Hk)
    pick = [j for j in np.argsort(abs(e - part))[:3 * count]]
    U = V[:, pick]
    first = np.tile(np.repeat(np.arange(N) < N // 2, 2), len(e) // (2 * N))
    w = (abs(U[first])**2).sum(axis=0)
    keep = np.array(pick)[np.argsort(-w)[:count]]
    keep = keep[np.argsort(e[keep])]
    return e[keep], V[:, keep]


def struck(draws=100, N=48, deep=3):
    rng = np.random.default_rng(2252)
    where = lambda: np.concatenate([np.arange(2 * deep), 2 * N + np.arange(2 * deep)])     # the first waves of the row, both parts
    n = 4 * deep
    put = lambda M, size: (lambda F: (F.__setitem__(np.ix_(where(), where()), M), F)[1])(np.zeros((size, size), complex))
    herm = lambda: (lambda M: (M + M.conj().T) / 2)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    kept, pairs = [], []
    for _ in range(draws):                                                    # charge kept: any table on the first three waves that goes over into itself, also with the wave number
        V = [herm() for _ in range(4)]
        g = rng.uniform(0, 0.3) * REACH / np.linalg.norm(V[0] + sum(abs(1) * v for v in V[1:]), 2)
        part = lambda k: g * (V[0] + sum(np.sin(k[i]) * V[1 + i] for i in range(3)))
        full = lambda k: H(k, N) + put(part(k), 4 * N)
        k, gap = np.zeros(3), None
        slope = lambda k, i: (np.kron(np.diag([1, -1]), np.kron(np.eye(N), np.cos(k[i]) * S[i])) + np.kron(X, np.kron(TIE * np.sin(k[i]) * np.eye(N), I2))
                              + put(g * np.cos(k[i]) * V[1 + i], 4 * N))
        centre = 0.0
        for it in range(60):                                                  # walk to where the two levels touch
            e, U = end_states(full(k), N, centre, 2)
            centre, gap = e.mean(), e[1] - e[0]
            if gap < 1e-12:
                break
            M = np.array([[np.trace(p @ (U.conj().T @ slope(k, i) @ U)).real / 2 for i in range(3)] for p in S])
            dk = -np.linalg.lstsq(M, np.array([0, 0, -gap / 2]), rcond=None)[0]
            k = k + dk * min(1, 0.3 / np.linalg.norm(dk))
        kept.append([float(gap / REACH), float(np.linalg.norm(k)), float(np.sign(np.linalg.det(M))), float(centre / REACH)])
    N = 30                                                                    # a shorter row is enough here: its ends leak 8e-7 beats
    for _ in range(draws):                                                    # pairs made and taken: a table that goes over into minus itself when turned
        M0 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        M0 = (M0 - M0.T) / 2
        Ms = [(lambda M: (M + M.T) / 2)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) for _ in range(3)]
        g = rng.uniform(0, 0.3) * REACH / np.linalg.norm(M0 + sum(Ms), 2)

        def lowest(k):
            P = put(g * (M0 + sum(np.sin(k[i]) * Ms[i] for i in range(3))), 4 * N)
            D = np.block([[H(k, N), P], [P.conj().T, -H(-k, N).conj()]])
            e, _ = end_states(D, N, 0.0, 4)
            return float(np.min(abs(e)))
        start = np.array([np.zeros(3), *(0.03 * np.eye(3))])
        low = minimize(lowest, np.zeros(3), method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-7, maxiter=45, initial_simplex=start)).fun
        pairs.append([float(g * np.linalg.norm(M0 + sum(Ms), 2) / REACH), float(low / REACH)])
    return dict(kept_worst_gap=max(r[0] for r in kept), kept_hand=sorted(set(r[2] for r in kept)), moved_by_up_to=max(r[1] for r in kept),
                pairs_strength_and_weight=pairs, pairs_over_a_thousandth=int(sum(p > 1e-3 for _, p in pairs)), pairs_median=float(np.median([p for _, p in pairs])),
                pairs_missed=[p for p in pairs if p[1] <= 1e-3])


def rounds(draws=300):
    """At rest, one spin. Closed rows of two to five stretches of 24 waves with loop count +1, -1 or 0"""
    rng, seen = np.random.default_rng(2253), {}
    for mirror in (False, True):
        tally, middle = {}, []
        for _ in range(draws // 2):
            kinds = rng.choice([1, -1, 0], size=rng.integers(2, 6))
            a, b, M = [], [], []
            for c in kinds:
                big, small = rng.uniform(0.7, 1.0), rng.uniform(0.05, 0.25)
                a += [big if c != -1 else small] * 24
                b += [small if c != -1 else big] * 24
                M += [rng.uniform(1.8, 2.5) if c == 0 else rng.uniform(-0.1, 0.1)] * 24
            N = len(a)
            W = np.diag(np.array(M)) - np.diag(a[:-1], 1) - np.diag(b[:-1], -1)
            G = np.zeros((2 * N, 2 * N))
            G[:N, N:], G[N:, :N] = W, W.T
            L, R = np.arange(N), N + np.arange(N)
            if not mirror:                                                    # the last wave's left part goes on to the first wave's right part
                j = [(L[N - 1], R[0], -a[-1]), (R[N - 1], L[0], -b[-1])]
            else:                                                             # and with a mirror in the joint to its left part
                j = [(L[N - 1], L[0], -a[-1]), (R[N - 1], R[0], -b[-1])]
            for x, y, w in j:
                G[x, y] += w
                G[y, x] += w
            e = np.sort(abs(np.linalg.eigvalsh(G)))
            n = int((e < 1e-4).sum())
            tally[n] = tally.get(n, 0) + 1
            middle.append([float(e[n - 1]) if n else 0.0, float(e[n])])
        seen["mirror" if mirror else "plain"] = dict(light_halves_and_how_often={str(k): tally[k] for k in sorted(tally)}, odd=sum(v for k, v in tally.items() if k % 2),
                                                     highest_light=max(m[0] for m in middle), lowest_other=min(m[1] for m in middle))
    return seen


def cost(N=28, grids=(8, 12, 16)):
    out = []
    for g in grids:
        k = 2 * np.pi * (np.arange(g) + 0.5) / g
        x = np.sort(np.array(np.meshgrid(k, k, k, indexing="ij")).reshape(3, -1), axis=0)
        key, times = np.unique(np.round(np.stack([(np.sin(x)**2).sum(axis=0), (1 - np.cos(x)).sum(axis=0)]), 10), axis=1, return_counts=True)
        tot = {}
        for closed in (False, True):
            J, s = steps(N, closed), 0.0
            for (sin2, one), t in zip(key.T, times):
                w = np.linalg.svd(J + TIE * one * np.eye(N), compute_uv=False)
                s += -2 * t * np.sqrt(sin2 + w**2).sum()
            tot[closed] = s / times.sum()
        out.append(dict(grid=g, open_row=float(tot[False]), closed_row=float(tot[True]), cost_of_each_end=float((tot[False] - tot[True]) / 2)))
    return dict(waves=N, rows=out)


def main():
    res = {}
    old = os.path.join(HERE, "out", "row.json")
    if len(sys.argv) > 1 and os.path.exists(old):                             # only the parts named
        res = json.load(open(old))
    for name, f in (("ends", ends), ("table", table), ("ways", ways), ("rounds", rounds), ("cost", cost), ("struck", struck)):
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        res[name] = f()
        print(name, json.dumps(res[name], indent=0)[:2600], flush=True)
        json.dump(res, open(os.path.join(HERE, "out", "row.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
