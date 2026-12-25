"""Added after Q2006 had failed: the same question with waves that are really long. The waves in the
boxes of ho_long.py are only 4 to 9 bubbles long. Here a foam of 60 bubbles is repeated without end
and carries waves of any length, by a phase from box to box.

What one swap does (or a plain dent does) between the two waves of light with wave number q.
"""
import itertools
import time

import numpy as np

import ho_common as h

t0 = time.time()


def twisted(net, q):
    """The incidence of contacts and rings for waves exp(i q x): each entry with the phase from the
    ring's middle to the contact's middle."""
    first = np.unique(net["f_of_t"].ravel(), return_index=True)[1]
    C = np.zeros((net["ne"], net["nf"]), complex)
    ring = net["ring"].tocsc()
    for r, i in enumerate(first):
        t, f = i // 4, net["ftrip"][i % 4]
        p = net["x"][t][list(f)]
        g = p.mean(0)
        for a, b in itertools.combinations(range(3), 2):
            c = net["e_of_t"][t, net["epairs"].index((f[a], f[b]))]
            C[c, r] += ring[c, r] * np.exp(1j * q @ (0.5 * (p[a] + p[b]) - g))
    return C


def two(net, q):
    ec, k = h.contact_ring(net)
    C = twisted(net, q)
    F = np.sqrt(2 * ec)[:, None] * C
    w2, u = np.linalg.eigh((F * k) @ F.conj().T)
    n = net["n"]                                                    # a charge at each bubble: no wave
    return np.sqrt(w2[n:n + 2]), u[:, n:n + 2], ec, k, C


rows = []
rng = np.random.default_rng(5)
for seed in (1, 2):
    pts, side = h.fn.throw(60, 900 + seed)
    to = pts + 0.04 * rng.normal(size=pts.shape)
    for ev in h.moments(pts, to, side, 2, 4, seed):
        for tau in (-0.08, 0.08):
            d = 1e-5
            n0, n1, n2 = (h.foam(h.nearer(ev, side, tau + x), side) for x in (0, -d, d))
            if not (n0["contacts"] == n1["contacts"] == n2["contacts"] and n0["rings"] == n1["rings"] == n2["rings"]):
                continue
            (e1, k1), (e2, k2) = h.contact_ring(n1), h.contact_ring(n2)
            way = rng.normal(size=3)
            way /= np.linalg.norm(way)
            c = rng.integers(n0["ne"])
            for q in (0.05, 0.1, 0.2, 0.4, 0.8):
                w, u, ec, k, C = two(n0, q * way)
                a, b = (e2 - e1) / (2 * d) / ec, (k2 - k1) / (2 * d)
                A = u.conj().T @ (a[:, None] * u)
                F = C.conj().T @ (np.sqrt(2 * ec)[:, None] * u)
                B = F.conj().T @ (b[:, None] * F) / np.outer(w, w)
                P = np.outer(u[c].conj(), u[c])
                rows.append((q, *(np.sqrt((abs(x) ** 2).mean()) * 60 for x in (B - A, A, B, P)), w.mean() / q))
print("wave number (1/d), over one bubble's share: a swap, its lines, its rings, a plain dent; speed")
r = np.array(rows)
tab = []
for q in np.unique(r[:, 0]):
    x = r[r[:, 0] == q]
    tab.append((q, *np.sqrt((x[:, 1:5] ** 2).mean(0)), x[:, 5].mean()))
    print("  " + "  ".join(f"{v:10.4g}" for v in tab[-1]))
tab = np.array(tab)
p = [np.polyfit(np.log(tab[:3, 0]), np.log(tab[:3, j]), 1)[0] for j in (1, 2, 3, 4)]
print(f"power of the wave number below 0.2: a swap {p[0]:.3f}, its lines {p[1]:.3f}, its rings {p[2]:.3f}, a plain dent {p[3]:.3f}"
      f"   ({len(r) // 5} places, {time.time() - t0:.0f} s)")
h.save("ho_bloch.json", dict(table=tab, powers=p))
