"""Q1729: one electron on a ring of ten places; on the way between two places sits a swap that can lie two ways, s = +1 or -1.

The hop is t (1 + 0.2 s). Frozen: every s is what it is, by chance. Trembling: each swap turns over with the strength J, so that its two even
ways, both at once with one sign or the other, lie 2J apart. Seen from the electron the ring is the same after each step, so for each whole
run k there is one block of 1,024 states, and all is worked exactly. Writes out/ring.json."""
import json
import os

import numpy as np
import scipy.linalg as sla

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
L, A = 10, 0.2
BITS = np.arange(2 ** L)
SPIN = 1 - 2 * ((BITS[:, None] >> np.arange(L)) & 1)                         # s of the link from place j to j+1, j seen from the electron


def shifted(b, by):
    """the swaps as seen after the electron has gone `by` places on: link j becomes link j - by"""
    by %= L
    return ((b >> by) | (b << (L - by))) & (2 ** L - 1)


def frozen(rng, n=100):
    got = []
    for _ in range(n):
        s = rng.choice([-1, 1], L)
        while abs(s.sum()) == L:
            s = rng.choice([-1, 1], L)
        H = np.zeros((L, L))
        for j in range(L):
            H[j, (j + 1) % L] = H[(j + 1) % L, j] = -(1 + A * s[j])
        e = np.linalg.eigvalsh(H)
        got.append([e[2] - e[1], e[4] - e[3], e[6] - e[5], e[8] - e[7]])     # the pairs of runs to the left and to the right
    return np.array(got)


def block(k, J):
    """H for the whole run k: hopping on takes the electron one place on and the swaps, seen from it, one place back"""
    n = 2 ** L
    H = np.zeros((n, n), complex)
    on = shifted(BITS, 1)
    amp = -(1 + A * SPIN[:, 0])                                              # across link 0, just ahead
    H[on, BITS] += amp * np.exp(-1j * k)
    H[BITS, on] += amp * np.exp(1j * k)
    for j in range(L):
        H[BITS ^ (1 << j), BITS] -= J
    return H


if __name__ == "__main__":
    rng = np.random.default_rng(1729)
    f = frozen(rng)
    out = dict(frozen=dict(rings=len(f), least=f.min(0).tolist(), mean=f.mean(0).tolist(), overall_mean=float(f.mean()), any_nought=bool((f < 1e-9).any())))
    print(json.dumps(out["frozen"]))
    even = np.ones(2 ** L) / 2 ** (L / 2)                                    # all swaps in their lowest state
    rows = []
    for J in (0.02, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 5.0, 10.0):
        row = dict(J=J, runs=[])
        lowest = None
        for m in range(L // 2 + 1):
            k = 2 * np.pi * m / L
            w, v = sla.eigh(block(k, J))
            z = abs(v.conj().T @ even) ** 2
            split = 0.0
            if 0 < m < L // 2:
                split = float(abs(w - sla.eigvalsh(block(-k, J))).max())
            lowest = w[0] if m == 0 else lowest
            energy = 2 * (1 - np.cos(k))
            best = int(np.argmax(z))
            row["runs"].append(dict(m=m, energy=float(energy), over_quantum=float(energy / (2 * J)), in_one_level=float(z[best]),
                                    levels_shared=float(1 / (z ** 2).sum()), split_left_right=split, lowest_of_run=float(w[0] - lowest),
                                    best_is_lowest=best == 0))
        rows.append(row)
        print(J, [(r["m"], round(r["over_quantum"], 2), round(r["in_one_level"], 4), round(r["levels_shared"], 2), f"{r['split_left_right']:.0e}") for r in row["runs"]],
              flush=True)
    runs = [r for row in rows for r in row["runs"] if r["m"] > 0]
    under = [r for r in runs if r["over_quantum"] < 1]
    over = [r for r in runs if r["over_quantum"] > 1]
    out["trembling"] = rows
    out["summary"] = dict(worst_split=max(r["split_left_right"] for r in runs), under=len(under), least_in_one_level_under=min(r["in_one_level"] for r in under),
                          over=len(over), in_one_level_over=[min(r["in_one_level"] for r in over), max(r["in_one_level"] for r in over)],
                          shared_over=[min(r["levels_shared"] for r in over), max(r["levels_shared"] for r in over)])
    print(json.dumps(out["summary"], indent=1))
    json.dump(out, open(os.path.join(OUT, "ring.json"), "w"), indent=1)
