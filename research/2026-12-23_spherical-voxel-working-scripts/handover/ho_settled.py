"""Looked at after Q2013 had failed, with no line on it: on each of the 30 ways of ho_inertia.py the
swap as one shared movement, with light's rest noise as the hill and light's own inertia as the
only mass. How much of the lowest state is on the less likely side of the hump."""
import json

import numpy as np
from scipy.linalg import eigh_tridiagonal

import ho_common as h

rows = [x for p in range(3) for x in json.loads((h.HERE / f"ho_inertia_{p}.json").read_text())]
share, tilt, quiver = [], [], []
for r in rows:
    a = np.array(r["rows"])
    t, E, M = a[:, 0], a[:, 1] + a[:, 2], np.maximum(a[:, 3] + a[:, 4], 0.3)
    x = np.linspace(t[0], t[-1], 1500)
    d = x[1] - x[0]
    V, m = np.interp(x, t, E), np.interp(x, t, M)
    k = 1 / (2 * 0.5 * (m[1:] + m[:-1]) * d * d)                    # hbar^2 / 2M between two places
    diag = V.copy()
    diag[1:] += k
    diag[:-1] += k
    diag[[0, -1]] += k[[0, -1]]
    e, v = eigh_tridiagonal(diag, -k, select="i", select_range=(0, 1))
    p = v[:, 0] ** 2
    near = np.nonzero((t > 0) & (t <= 0.14))[0]
    top = t[near[E[near].argmax()]]
    left = p[x < top].sum()
    share.append(min(left, 1 - left))
    tilt.append(abs(V[x < top].min() - V[x >= top].min()))
    quiver.append(np.sqrt((p * x * x).sum() - (p * x).sum() ** 2))
share, tilt, quiver = map(np.array, (share, tilt, quiver))
print("share of the lowest state on the less likely side, 30 swaps, sorted:")
print("  " + " ".join(f"{s:.1e}" for s in np.sort(share)[::-1]))
print(f"both sides hold more than a tenth in {np.sum(share > .1)} of {len(share)}, more than a thousandth in {np.sum(share > 1e-3)}")
print(f"the two sides differ in level by {np.median(tilt):.1f} beats in the middle (from {tilt.min():.1f} to {tilt.max():.1f})")
print(f"the pair of bubbles quivers by {np.median(quiver):.3f} of the spacing in the middle")
h.save("ho_settled.json", dict(share=share, tilt=tilt, quiver=quiver))
