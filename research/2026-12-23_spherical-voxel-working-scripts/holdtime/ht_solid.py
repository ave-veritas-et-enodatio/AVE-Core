"""Added after, for Q1457 and Q1458: does a foam in good order keep its places, if every way of swaying gets its own width?

ht_sway.py takes one width u for every bubble and direction. That is a poor state where some motions are light and loose and others heavy and stiff. Here
the state is the best Gaussian of all (*standard*, the self-consistent harmonic state): the springs H and the looseness K, the mean of M^-1, are averaged
over the sway itself. (The mean of M^-1 and not of M: that is what the energy of motion asks for. Where a motion drags hardly any light along the two
differ by much.) The sway follows from them, C = K^1/2 (K^1/2 H K^1/2)^-1/2 K^1/2 / 2, and so on until it stays. H and K are running means over the
rounds. H comes from the slopes, E[slope shift] C^-1 (*identity*, integration by parts), and both tables are averaged over all turns, mirrors and shifts that bring the order back on itself.
If the sway grows without end, that order does not hold with this mix of waves.
The drag is taken at the sway's own pace, M for a motion of the mean rate, or with "slow" as for slow walls. The first can feed on itself: a quicker sway
drags less and so gets quicker still.
ht_solid.py names orders [rounds,pairs] [processes] [on] [slow]      writes out/solid_<name>_<order>[_slow].json"""
import itertools
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_gravity import order
from ht_swaps import SETTINGS

MIXES = dict({k: v[0] for k, v in SETTINGS.items()}, **{f"{m} like light": dict(light=m) for m in (2, 3, 4, 6, 8, 12)},
             **{f"light and {m} seas": dict(light=1, seas=m, tie=("area", 0.81)) for m in (1, 2, 3)},
             **{f"{m} twelfths": dict(light=m, plain=m / 3, seas=2 * m, tie=("area", 0.3)) for m in (1, 2, 3, 4, 6)})      # of all known kinds
SIZE = dict(C15=1, bcc=2, A15=1, fcc=1)


def symmetry(x, side):
    """every turn or mirror R with a shift that brings the pattern back, as (which goes where, R)"""
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3))
            for a in range(3):
                R[a, perm[a]] = signs[a]
            y = x @ R.T
            for j in range(len(x)):
                z = y + x[j] - y[0]
                d = z[:, None] - x[None]
                d -= side * np.rint(d / side)
                near = (d ** 2).sum(-1)
                to = near.argmin(1)
                if near[np.arange(len(x)), to].max() < 1e-6 and len(set(to)) == len(x):
                    out.append((to, R))
    return out


def even_out(T, ops):
    n = len(T) // 3
    T = T.reshape(n, 3, n, 3)
    out = np.zeros_like(T)
    for to, R in ops:
        out[np.ix_(to, range(3), to, range(3))] += np.einsum("ab,ibjc,dc->iajd", R, T, R)
    out = out.reshape(3 * n, 3 * n) / len(ops)
    return 0.5 * (out + out.T)


def power(A, p, Q, floor=1e-9):
    """A^p in the space of Q, and the lowest eigenvalue. None is taken under `floor`"""
    w, v = np.linalg.eigh(Q.T @ A @ Q)
    low = w.min()
    v = Q @ v
    return (v * np.maximum(w, floor) ** p) @ v.T, low


def job(a):
    name, kind, rounds, pairs, on, slow = a
    t0 = time.time()
    mix = MIXES[name]
    x, side = order(kind, SIZE[kind])
    n = len(x)
    ops = symmetry(x, side)
    w, v = np.linalg.eigh(np.eye(3 * n) - np.kron(np.ones((n, n)) / n, np.eye(3)))
    Q = v[:, w > 0.5]
    rng = np.random.default_rng(5)
    f = ht.Foam(x + 1e-7 * rng.standard_normal(x.shape), side)
    near = float(f.L[f.A > 0.02].min())
    C, pace, rows, springs, loads = 0.07 ** 2 * Q @ Q.T, 3.0, [], None, None
    ways = np.eye(3 * n).reshape(3 * n, n, 3)
    file = os.path.join(ht.OUT, f"solid_{name.replace(' ', '-')}_{kind}{'_slow' if slow else ''}.json")
    if on:                                                                   # from where the last run stopped, with new draws and longer means
        old = json.load(open(file))
        C, pace, rows = np.array(old["C"]), old["rounds"][-1]["pace"], old["rounds"]
        rng = np.random.default_rng(50 + len(rows))
    keep = 0.85 if on else 0.7
    for r in range(rounds):
        L, _ = power(C, 0.5, Q)
        inv, _ = power(C, -1, Q)
        G, e = 0.0, []
        for _ in range(pairs):
            d = (L @ rng.standard_normal(3 * n)).reshape(n, 3)
            two = [ht.total(ht.Foam(x + s * d, side), mix) for s in (1, -1)]
            e.append(0.5 * (two[0][0] + two[1][0]))
            G = G + np.outer(0.5 * (two[0][1] - two[1][1]).ravel(), d.ravel()) / pairs
        H = even_out(G @ inv, ops)                                           # a running mean over the rounds, or the draws' scatter would soften it
        springs = H if springs is None else keep * springs + (1 - keep) * H
        H = springs
        M, K = 0.0, 0.0
        for _ in range(8):
            d = (L @ rng.standard_normal(3 * n)).reshape(n, 3)
            m = sum(ht.drag(ht.Foam(x + d, side), ways, mix, rates=np.array([0.0 if slow else pace])).values())[0]
            m = Q.T @ (0.5 * (m + m.T)) @ Q
            M, K = M + Q @ m @ Q.T / 8, K + Q @ np.linalg.inv(m) @ Q.T / 8
        both = np.array([even_out(M, ops), even_out(K, ops)])
        loads = both if loads is None else keep * loads + (1 - keep) * both
        M, K = loads
        half, _ = power(K, 0.5, Q)
        square = half @ H @ half
        rate, low = power(square, 0.5, Q, floor=0.01 * max(np.trace(square) / (3 * n - 3), 1e-6))      # no motion slower than a tenth of the mean one
        new, _ = power(rate, -1, Q)
        new = 0.5 * half @ new @ half
        w = np.linalg.eigvalsh(Q.T @ rate @ Q)
        pace = float(w.mean())
        moving = float(np.trace(K @ inv) / 8)
        stray = float(np.sqrt(np.trace(C) / n) / near)
        rows.append(dict(stray=stray, noise=float(np.mean(e) / n), noise_error=float(np.std(e) / np.sqrt(pairs) / n), moving=moving / n, energy=float(np.mean(e) + moving) / n, pace=pace,
                         spring_one=float(np.trace(H) / (3 * n - 3)), softest=float(low), inertia=float(np.trace(Q.T @ M @ Q) / len(Q.T)), inertia_felt=float(len(Q.T) / np.trace(Q.T @ K @ Q)),
                         stray_next=float(np.sqrt(np.trace(new) / n) / near)))
        if stray > 0.6:
            break
        C = 0.4 * C + 0.6 * new
    out = dict(name=name, order=kind, bubbles=n, symmetries=len(ops), nearest=near, rounds=rows, seconds=time.time() - t0, C=np.round(C, 8).tolist())
    json.dump(out, open(file, "w"), indent=1)
    q = rows[-1]
    print(f"{name:18s} {kind}{' slow' if slow else ''}: stray by rounds {[round(r['stray'], 3) for r in rows]}; energy {q['energy']:.2f} beats a bubble (noise {q['noise']:.2f}, moving {q['moving']:.2f}), mean rate {q['pace']:.1f}, "
          f"inertia {q['inertia']:.1f} (as felt {q['inertia_felt']:.1f}), one bubble's spring {q['spring_one']:.0f}, softest {q['softest']:.2f}; {time.time()-t0:.0f} s", flush=True)


if __name__ == "__main__":
    names, kinds = sys.argv[1].split(","), sys.argv[2].split(",")
    rounds, pairs = (int(q) for q in (sys.argv[3].split(",") if len(sys.argv) > 3 else (12, 400)))
    procs = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    on, slow = "on" in sys.argv[5:], "slow" in sys.argv[5:]
    with Pool(procs) as pool:
        pool.map(job, [(n, k, rounds, pairs, on, slow) for k in kinds for n in names], chunksize=1)
