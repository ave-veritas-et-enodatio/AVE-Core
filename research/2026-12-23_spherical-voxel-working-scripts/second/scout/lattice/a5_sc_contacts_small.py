"""As a4 but with the static contact angles small against the link, and a fine search near the meeting.
Reports the distinct local minima of the least |E| (the copies' rest rates)."""
import itertools
import numpy as np
from a_sc_staggered import sites, idx, E, eta, bloch_from_hops, k0
from a4_sc_contacts_only import build, gap, dimer

def minima_near(hops, R=0.12, n=13):
    ks = np.linspace(-R, R, n)
    g = np.zeros((n, n, n))
    for i, j, l in itertools.product(range(n), repeat=3):
        g[i, j, l] = gap(hops, k0 + np.array([ks[i], ks[j], ks[l]]))
    out = []
    for i, j, l in itertools.product(range(1, n - 1), repeat=3):
        v = g[i, j, l]
        nb = [g[i + a, j + b, l + c] for a, b, c in itertools.product((-1, 0, 1), repeat=3) if (a, b, c) != (0, 0, 0)]
        if v <= min(nb):
            k = k0 + np.array([ks[i], ks[j], ks[l]])
            step = ks[1] - ks[0]
            for it in range(200):
                best = (gap(hops, k), None)
                for a, b, c in itertools.product((-1, 0, 1), repeat=3):
                    kk = k + step * np.array([a, b, c])
                    gv = gap(hops, kk)
                    if gv < best[0] - 1e-15:
                        best = (gv, kk)
                if best[1] is None:
                    step /= 2
                else:
                    k = best[1]
                if step < 1e-10:
                    break
            out.append((gap(hops, k), k - k0))
    return out

rng = np.random.default_rng(5)
for name, d, th in [("z-dimerisation 0.05 alone", dimer(2, 0.05), np.zeros(24))] + \
        [(f"z-dimerisation 0.05 + random static contact angles of size 0.01 (draw {t})", dimer(2, 0.05), 0.01 * rng.normal(size=24)) for t in range(5)] + \
        [(f"random real strengths 0.05 + random angles 0.01 (draw {t})", 0.05 * rng.normal(size=24), 0.01 * rng.normal(size=24)) for t in range(3)] + \
        [(f"random real strengths 0.05, no angles (draw {t})", 0.05 * rng.normal(size=24), np.zeros(24)) for t in range(2)]:
    m = minima_near(build(d, th))
    vals = sorted(set(np.round([x[0] for x in m], 8)))
    print(name, "->", vals)
