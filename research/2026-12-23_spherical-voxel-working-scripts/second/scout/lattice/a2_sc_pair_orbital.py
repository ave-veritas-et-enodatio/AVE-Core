"""Simple cubic with half a turn through every square.
(1) A level laid not on a sphere but on a 'pair orbital' across the diagonal of a square:
    does it give one copy a rest rate and the other none?  (rank-one in copy space)
(2) Exactness of the two-colour level: with only contact hops, any static pattern of contact
    angles leaves both copies' rest rates equal to m (H^2 = Hhop^2 + m^2).
"""
import itertools
import numpy as np
from a_sc_staggered import (sites, idx, E, eta, sign_of_step, bloch_from_hops, base_hops, k0, G, eps,
                            rest_part, copy_rates, time_reverse)

np.set_printoptions(precision=5, suppress=True, linewidth=160)

print("\n=== (1) pair-orbital levels across a face diagonal ===")
planes = ((0, 1), (1, 2), (0, 2))
results = []
for (i, j) in planes:
    for sj in (1, -1):
        d = E[i] + sj * E[j]
        for path in ("i-then-j", "j-then-i"):
            for chi_name, chi in (("0", 0.0), ("quarter turn", np.pi / 2), ("minus quarter", -np.pi / 2),
                                  ("eighth turn", np.pi / 4)):
                for stag in ("two-colour", "uniform"):
                    hops = []
                    onsite = np.zeros((8, 8), complex)
                    for a in sites:
                        st = [(i, 1), (j, sj)] if path == "i-then-j" else [(j, sj), (i, 1)]
                        s = sign_of_step(a, st)
                        w = (-1.0) ** a.sum() if stag == "two-colour" else 1.0
                        # level w on orbital (|a> + e^{i chi} s |a+d>)/sqrt2 : w/2 (|a><a| + |a+d><a+d| + e^{-i chi} s |a><a+d| + h.c.)
                        onsite[idx[tuple(a)], idx[tuple(a)]] += w / 2
                        b = (a + d) % 2
                        onsite[idx[tuple(b)], idx[tuple(b)]] += w / 2
                        hops.append((tuple(a), d, w * s * np.exp(-1j * chi) / 2))
                    M = onsite + bloch_from_hops(hops, k0)
                    R = rest_part(M)
                    rem = np.abs(M - R).max()
                    rates = np.unique(np.round(copy_rates(R), 6))
                    full = np.unique(np.round(np.linalg.eigvalsh(M), 6))
                    results.append((i, j, sj, path, chi_name, stag, rates, rem, full))
seen = set()
for r in results:
    key = (r[4], r[5], tuple(r[6]), round(r[7], 6))
    if key in seen:
        continue
    seen.add(key)
    print(f"phase {r[4]:14s} sign {r[5]:10s}: copy rest rates {r[6]}, part that is not a rest rate {r[7]:.3f}, all levels at the meeting {r[8]}")

print("\n=== (2) two-colour level with arbitrary static contact angles ===")
rng = np.random.default_rng(3)
worst = 0
for trial in range(20):
    th = rng.normal(size=24) * 0.4
    hops = []
    n = 0
    for a in sites:
        for i in range(3):
            hops.append((tuple(a), E[i], eta(a, i) * np.exp(1j * th[n])))
            n += 1
    m = 0.05
    for _ in range(20):
        k = rng.uniform(-np.pi, np.pi, 3)
        Hh = bloch_from_hops(hops, k)
        e0 = np.linalg.eigvalsh(Hh)
        e1 = np.linalg.eigvalsh(Hh + m * eps)
        worst = max(worst, np.abs(np.sort(np.abs(e1)) - np.sort(np.sqrt(e0 ** 2 + m ** 2))).max())
print("largest miss of |E| = sqrt(E_hop^2 + m^2) over 400 cases with random static contact angles:", f"{worst:.1e}")
