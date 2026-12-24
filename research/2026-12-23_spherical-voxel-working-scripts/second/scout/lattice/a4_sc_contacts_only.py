"""Simple cubic, half a turn through every square: can patterns on the CONTACTS ALONE
(real strengths, T-even, plus static angles of the medium's own light, T-odd), repeating with
the doubled cell, give the two copies different rest rates?  Full 8x8 matrix over the zone;
the copies' rest rates are read as the distinct local minima of the least |E|."""
import itertools, sys
import numpy as np
from a_sc_staggered import sites, idx, E, eta, bloch_from_hops
import io, contextlib

def build(delta, theta):
    hops = []
    n = 0
    for a in sites:
        for i in range(3):
            hops.append((tuple(a), E[i], eta(a, i) * (1 + delta[n]) * np.exp(1j * theta[n])))
            n += 1
    return hops

def gap(hops, k):
    return np.min(np.abs(np.linalg.eigvalsh(bloch_from_hops(hops, k))))

def local_minima(hops, n=14):
    ks = np.linspace(0, np.pi, n, endpoint=False)
    g = np.zeros((n, n, n))
    for i, j, l in itertools.product(range(n), repeat=3):
        g[i, j, l] = gap(hops, np.array([ks[i], ks[j], ks[l]]))
    mins = []
    for i, j, l in itertools.product(range(n), repeat=3):
        v = g[i, j, l]
        nb = [g[(i + a) % n, (j + b) % n, (l + c) % n] for a, b, c in itertools.product((-1, 0, 1), repeat=3) if (a, b, c) != (0, 0, 0)]
        if v <= min(nb):
            mins.append((v, np.array([ks[i], ks[j], ks[l]])))
    out = []
    for v, k in mins:
        step = np.pi / n
        for it in range(60):
            best = (gap(hops, k), k)
            for a, b, c in itertools.product((-1, 0, 1), repeat=3):
                kk = k + step * np.array([a, b, c])
                gv = gap(hops, kk)
                if gv < best[0]:
                    best = (gv, kk)
            if best[1] is k:
                step /= 2
            k = best[1]
            if step < 1e-9:
                break
        out.append((best[0], np.mod(k, np.pi)))
    return out

rng = np.random.default_rng(11)
# z-dimerisation: contacts along z strong and weak by turns along z
def dimer(axis, size):
    d = np.zeros(24); n = 0
    for a in sites:
        for i in range(3):
            if i == axis:
                d[n] = size * (-1.0) ** a[axis]
            n += 1
    return d

cases = []
cases.append(("z-dimerisation 0.05, no angles", dimer(2, 0.05), np.zeros(24)))
for t in range(4):
    cases.append((f"z-dimerisation 0.05, random static contact angles 0.3 (draw {t})", dimer(2, 0.05), 0.3 * rng.normal(size=24)))
for t in range(3):
    cases.append((f"random real contact strengths 0.05 and random angles 0.3 (draw {t})", 0.05 * rng.normal(size=24), 0.3 * rng.normal(size=24)))
for name, d, th in cases:
    mins = local_minima(build(d, th))
    vals = sorted(set(np.round([m[0] for m in mins], 7)))
    print(name, "-> distinct local minima of the least |E|:", vals[:6], " (", len(mins), "minima found )")
