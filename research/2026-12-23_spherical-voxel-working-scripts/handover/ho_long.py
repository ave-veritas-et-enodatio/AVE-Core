"""Q2006. Does long light notice a swap? In boxes of 50 to 800 bubbles: what one swap does between
the twelve slowest waves, beside a plain dent in one contact.

Usage: ho_long.py part of
"""
import sys
import time

import numpy as np
import scipy.sparse as sp

import ho_common as h

part, of = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()


def slow(net, want=12):
    """The slowest waves: rates, shapes over the contacts in the measure of the lines' cost."""
    ec, k = h.contact_ring(net)
    C = net["ring"]
    root = sp.diags(np.sqrt(2 * ec))
    D = root @ C @ sp.diags(k) @ C.T @ root
    guess = (2 * np.pi / net["side"]) ** 2
    w2, u = h.fn.lowest(D.tocsc(), sp.identity(D.shape[0], format="csc"), guess, want, extra=6)
    return np.sqrt(w2), u, ec, k


def stir(w, u, a, b, C, ec):
    """(b - a) between the waves, for relative changes a of the lines' costs and changes b of the
    rings' grips."""
    A = u.T @ (a[:, None] * u) * np.sqrt(np.outer(w, w))
    F = C.T @ (np.sqrt(2 * ec)[:, None] * u)
    B = F.T @ (b[:, None] * F) / np.sqrt(np.outer(w, w))
    return B - A, A, B


rows = []
jobs = [(N, seed) for N in (50, 100, 200, 400, 800) for seed in (1, 2, 3, 4)]
for N, seed in jobs[part::of]:
    pts, side = h.fn.throw(N, 700 + seed)
    rng = np.random.default_rng(seed)
    to = pts + 0.04 * min(1, 200 / N) * rng.normal(size=pts.shape)
    evs = h.moments(pts, to, side, 2, 4, seed)
    for ev in evs:
        for tau in (-0.08, 0.08):
            d = 1e-5
            n0, n1, n2 = (h.foam(h.nearer(ev, side, tau + x), side) for x in (0, -d, d))
            if not (n0["contacts"] == n1["contacts"] == n2["contacts"] and n0["rings"] == n1["rings"] == n2["rings"]):
                continue
            w, u, ec, k = slow(n0)
            (e1, k1), (e2, k2) = h.contact_ring(n1), h.contact_ring(n2)
            S, A, B = stir(w, u, (e2 - e1) / (2 * d) / ec, (k2 - k1) / (2 * d), n0["ring"], ec)
            c = rng.integers(len(ec))
            one = np.zeros(len(ec))
            one[c] = 1
            P = stir(w, u, one, np.zeros(len(k)), n0["ring"], ec)[0]
            rows.append((N, seed, tau, np.sqrt((S**2).mean()) / w.mean(), np.sqrt((A**2).mean()) / w.mean(),
                         np.sqrt((P**2).mean()) / w.mean()))
    print(N, seed, len(evs), f"{time.time() - t0:.0f} s", flush=True)
h.save(f"ho_long_{part}.json", rows)
