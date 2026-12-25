"""Q2013, second half. Real swaps in foams of 100 bubbles: light's rest noise of the whole foam and
light's own inertia along the way, and the exponent for passing the hump.

The two end bubbles move along their line, all others stay. Each contact is put right for whole
lines by the difference between its exact level and its level as a plain spring.

Usage: ho_inertia.py part of
"""
import sys
import time

import numpy as np

import ho_common as h

part, of = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
WAY = np.array([-0.3, -0.2, -0.12, -0.06, -0.02, -0.005, 0.004, 0.012, 0.022, 0.033, 0.045, 0.06, 0.08,
                0.105, 0.135, 0.17, 0.22, 0.28, 0.35])


def one_exact(ec, k, dec, dk):
    """Level and inertia of one contact with whole lines, less the same as a plain spring."""
    n, e, v = h.one(ec, k, extra=12)
    dH = dec * n * n * v[:, 0] + dk * v[:, 0]
    dH[1:] -= 0.5 * dk * v[:-1, 0]
    dH[:-1] -= 0.5 * dk * v[1:, 0]
    c = v[:, 1:].T @ dH
    m = 2 * (c**2 / (e[1:] - e[0]) ** 3).sum()
    w = np.sqrt(2 * ec * k)
    turn = 0.5 * (dk / k - dec / ec)
    return e[0] - 0.5 * w, m - turn**2 / (8 * w)


def along(ev, side, tau):
    d = 2e-6
    n0 = h.foam(h.nearer(ev, side, tau), side)
    n1, n2 = (h.foam(h.nearer(ev, side, tau + x), side) for x in (-d, d))
    if not (n0["contacts"] == n1["contacts"] == n2["contacts"] and n0["rings"] == n1["rings"] == n2["rings"]):
        return None
    w, u, ec, k = h.modes(n0)
    w, u = w[3:], u[:, 3:]                                          # the three even turns cost nothing
    (e1, k1), (e2, k2) = h.contact_ring(n1), h.contact_ring(n2)
    dec, dk = (e2 - e1) / (2 * d), (k2 - k1) / (2 * d)
    C = n0["ring"].tocsr()
    A = (u.T @ ((dec / ec)[:, None] * u)) * np.sqrt(np.outer(w, w))
    F = C.T @ (np.sqrt(2 * ec)[:, None] * u)
    moved = abs(dk) > 1e-9
    B = (F[moved].T @ (dk[moved][:, None] * F[moved])) / np.sqrt(np.outer(w, w))
    M = 0.25 * ((B - A) ** 2 / (w[:, None] + w[None, :]) ** 3).sum()
    hold = abs(C)
    grip, dgrip = hold @ k, hold @ dk
    E = 0.5 * w.sum()
    e_put = m_put = 0.0
    for i in np.nonzero((abs(dec) > 1e-9) | (abs(dgrip) > 1e-9))[0]:
        de, dm = one_exact(ec[i], grip[i], dec[i], dgrip[i])
        e_put, m_put = e_put + de, m_put + dm
    a, b = sorted(ev["ends"])
    pair = [i for i, nm in enumerate(n0["contacts"]) if (nm[0][0], nm[1][0]) == (a, b)]
    s = np.sqrt(n0["dual_area"][pair[0]] / h.TRI) if pair else 0.0
    return tau, E, e_put, M, m_put, s


out = []
jobs = [(seed, i) for seed in (1, 2, 3) for i in range(10)]
evs = {}
for seed, i in jobs[part::of]:
    if seed not in evs:
        pts, side = h.fn.throw(100, 300 + seed)
        to = pts + 0.08 * np.random.default_rng(seed).normal(size=pts.shape)
        evs[seed] = (h.moments(pts, to, side, 40, 10, seed), side)
    if i >= len(evs[seed][0]):
        continue
    ev, side = evs[seed][0][i], evs[seed][1]
    rows = [r for r in (along(ev, side, t) for t in WAY) if r is not None]
    r = np.array(rows)
    t, E, M = r[:, 0], r[:, 1] + r[:, 2], np.maximum(r[:, 3] + r[:, 4], 0)
    base = E[t < 0][-1]
    near = np.nonzero((t > 0) & (t <= 0.14))[0]
    top = near[E[near].argmax()]
    low = max(E[:top].min(), E[top + 1:].min()) if top + 1 < len(E) else E[:top].min()
    x = np.linspace(t[0], t[-1], 4000)
    f = np.interp(x, t, E) - low
    j = np.argmin(abs(x - t[top]))
    lo = j
    while lo > 0 and f[lo] > 0:
        lo -= 1
    hi = j
    while hi < len(x) - 1 and f[hi] > 0:
        hi += 1
    S = np.trapezoid(np.sqrt(np.maximum(2 * np.interp(x, t, M) * f, 0))[lo:hi + 1], x[lo:hi + 1])
    out.append(dict(seed=seed, i=i, S=S, hump=E[top] - base, barrier=E[top] - low, at=r[top, 5], M=M[top],
                    Mmid=np.median(M), rows=rows))
    print(f"foam {seed} swap {i}: hump {E[top] - base:6.2f} over the shut foam, at a side of {r[top, 5]:.3f}; over the "
          f"higher of the two sides {E[top] - low:6.2f}; light's inertia there {M[top]:6.1f}; S = {S:.2f}; "
          f"{time.time() - t0:.0f} s", flush=True)
h.save(f"ho_inertia_{part}.json", out)
