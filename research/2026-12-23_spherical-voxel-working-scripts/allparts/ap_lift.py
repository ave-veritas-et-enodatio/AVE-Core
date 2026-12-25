"""Q2050. What it costs to make the second electron heavy: a tie of half steps lifts it, and light's noise
hands part of that weight to the first one. Cubic net, a beat as one more step, light on contacts and seams.

The tie is (M/2) (a half step in time + i times half steps along x, y and time), each half step taken both
ways. A tie's phase runs through the parts in between, as the mean over the orders of its half steps
("one mean phase"), or each order has its own phase and the ties are averaged ("mean of ties").

Usage: ap_lift.py N [N ...]
"""
import itertools
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

import ap_nets as nets
from ap_noise import E2, STEP, Hops, box, hop_of, light

NET = nets.cubic(4)
INDEX = {I: NET.start[p] + i for p in range(5) for i, (_, I) in enumerate(NET.cells[p])}
PATH = {}
for (c, f, off, v), path in zip(NET.hops, NET.paths):
    PATH[c, f, off] = path                                                    # from the part's home, rim part to part


def one(I, n, i, way):
    """A half step along i from the part I at home n: the part it comes from, its home, the sign, the phase."""
    J = tuple(sorted(set(I) ^ {i}))
    e = tuple(int(a == i) for a in range(4))
    s = (-1) ** sum(j > i for j in I)
    if i in I:                                                               # from a rim part: at the far end or the near one
        off = e if way > 0 else (0,) * 4
        m = tuple(a + b for a, b in zip(n, off))
        path = [(a, tuple(x + y for x, y in zip(o, n)), g) for a, o, g in PATH[INDEX[I], INDEX[J], off]]
    else:                                                                    # from the part whose rim it is on
        m = n if way > 0 else tuple(a - b for a, b in zip(n, e))
        off = tuple(a - b for a, b in zip(n, m))
        path = [(a, tuple(x + y for x, y in zip(o, m)), -g) for a, o, g in PATH[INDEX[J], INDEX[I], off]]
    return J, m, s, path


def tie(steps, factor, apart):
    """factor times the product of half steps along `steps`, both ways each, as a list of hops."""
    items = []
    orders = list(itertools.permutations(range(len(steps))))
    for I in INDEX:
        for ways in itertools.product((1, -1), repeat=len(steps)):
            found = {}
            for order in orders:
                J, n, s, path = I, (0,) * 4, 1, []
                for a in order:
                    J, n, t, p = one(J, n, steps[a], ways[a])
                    s, path = s * t, path + p
                # half steps along different directions change sign when they trade places
                inv = sum(order[x] > order[y] for x in range(len(order)) for y in range(x + 1, len(order)))
                found.setdefault((J, n), []).append((s * (-1) ** inv, path))
            assert len(found) == 1
            (J, n), got = found.popitem()
            assert len({s for s, _ in got}) == 1
            val = factor * got[0][0] / 2 ** len(steps)
            if apart:
                items += [(INDEX[I], INDEX[J], n, val / len(got), p) for _, p in got]
            else:
                items.append((INDEX[I], INDEX[J], n, val, [(a, o, g / len(got)) for _, p in got for a, o, g in p]))
    return items


def share(job):
    N, apart, which, part, of = job
    hop = hop_of(NET)
    X = Hops(tie((3,), 0.5, apart) if which == "one" else tie((0, 1, 3), 0.5j, apart) if which == "three" else tie((3,), 0.5, apart) + tie((0, 1, 3), 0.5j, apart), 16, 4)
    q = box(N)[part::of]
    P = NET.even_waves().astype(complex)
    zero = np.zeros(4)
    U, F, UX, FX = hop.left(zero, P), hop.right(zero, P), X.left(zero, P), X.right(zero, P)
    out, tr = 0, 0
    for c in np.array_split(q, max(1, len(q) // 256)):
        D = light(NET, c)
        tr = tr + X.trembling(c, D)
        G = np.linalg.inv(hop.bare(-c))
        x = X.bare(-c)
        mix = lambda f: np.einsum("qba,qacx->qbcx", D, f(-c), optimize=True)
        g1, gx = G[:, None] @ mix(F), G[:, None] @ mix(FX)
        out = out + np.einsum("qbcy,qbcx->yx", U(c), gx - (G @ x)[:, None] @ g1, optimize=True) + np.einsum("qbcy,qbcx->yx", UX(c), g1, optimize=True)
    return out, tr


def check():
    """The tie leaves the hop alone, is alike when turned round, and lifts two of the four copies."""
    hop = hop_of(NET)
    k = np.random.default_rng(3).uniform(-np.pi, np.pi, 4)
    one_ = Hops(tie((3,), 1.0, False), 16, 4)
    three = Hops(tie((0, 1, 3), 1j, False), 16, 4)
    H = hop.bare(k)[0]
    for name, T in (("one half step", one_), ("three half steps", three)):
        t = T.bare(k)[0]
        print(f"tie of {name}: leaves the hop alone within {np.abs(t @ H - H @ t).max():.0e}, alike when turned round within {np.abs(t - t.conj().T).max():.0e}")
    T = 0.5 * (one_.bare(np.zeros(4))[0] + three.bare(np.zeros(4))[0])
    ev = np.round(np.linalg.eigvalsh(T), 9)
    print(f"both together at strength one: weights {dict(zip(*map(list, np.unique(ev + 0.0, return_counts=True))))}, so two of four copies are lifted and two stay at nought")
    odd = NET.degree % 2 == 1
    print(f"   it joins even parts to odd ones only: {np.abs(T[np.ix_(odd, odd)]).max() + np.abs(T[np.ix_(~odd, ~odd)]).max():.0e}")
    return T


if __name__ == "__main__":
    T = check()
    P = NET.even_waves().astype(complex)
    t = P.conj().T @ T @ P
    ev, v = np.linalg.eigh(t)
    first = v[:, np.abs(ev) < 0.5]
    with Pool(4) as pool:
        for apart in (False, True):
            for N in [int(x) for x in sys.argv[1:]]:
                res = pool.map(share, [(N, apart, "both", i, 8) for i in range(8)], chunksize=1)
                tot, tr = sum(r[0] for r in res) / N**4, sum(r[1] for r in res) / N**4
                X = Hops(tie((3,), 0.5, apart) + tie((0, 1, 3), 0.5j, apart), 16, 4)
                G1 = P.conj().T @ X.with_factor(-0.5 * tr).bare(np.zeros(4))[0] @ P + tot
                a = np.linalg.svd(first.conj().T @ G1 @ first, compute_uv=False)
                cross = np.abs(first.conj().T @ G1 @ v[:, np.abs(ev) > 0.5]).max()
                # weight as energy at rest: the first copy's levels where slope times E equals the new tie
                e = STEP * np.array([0, 0, 0, 1.0])
                hop = hop_of(NET)
                slope = first.conj().T @ P.conj().T @ ((hop.bare(e) - hop.bare(-e))[0] / (2j * STEP)) @ P @ first
                rest = np.linalg.eigvals(slope @ (first.conj().T @ G1 @ first))
                rest = rest[np.argsort(rest.real)] * E2
                print(f"{'mean of ties ' if apart else 'one mean phase'}, box of {N}: light's noise gives the first copy {np.abs(rest).min():.6f} to {np.abs(rest).max():.6f} of the second one's weight"
                      f" (levels at rest {np.round(rest.real, 6)}, not real by {np.abs(rest.imag).max():.0e}; as a table {a.min() * E2:.6f} to {a.max() * E2:.6f}); joins the two by {cross * E2:.6f}", flush=True)
