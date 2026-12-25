"""Q2032 once more, with a fair step (added after an independent check of 25 December, which found the fault).

fl_two.py "weighed" moved a point beside ANOTHER point drawn anew, with no factor to make up for it, so its
foams were drawn from the wrong chances. Here the same point is taken for both. The number of rounds is
fixed, so that the seed fixes the run. Beside it, foams strewn anyhow, weighed afterwards by the same weight,
as a second way.

Usage: fl_two_fair.py seed
"""
import sys
import time

import numpy as np

from fl_two import foam, noise, table

L, N, ROUNDS, FIRST = 8, 64, 330, 30
q, d = 2 * np.pi / L, np.pi / 4
ns = np.array([(a, b) for a in range(0, 15) for b in range(0, 15) if 0 < a * a + b * b <= 200])
k = q * np.linalg.norm(ns, axis=1)


def weight(p):
    ij, w, *_ = foam(p, L)
    return -0.5 * np.linalg.slogdet(table(ij, w, N).toarray()[1:, 1:])[1]


def half(R):
    """The wave number, for each spacing, at which R falls to one half."""
    x, b = k * d, np.arange(1, 8, 0.25)
    m = np.array([R[abs(x - y) < 0.2].mean() for y in b])
    i = np.nonzero(m < 0.5)[0][0]
    return b[i - 1] + (m[i - 1] - 0.5) / (m[i - 1] - m[i]) * 0.25


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]))
    t0 = time.time()
    pts = rng.random((N, 2)) * L
    now, heavy, took = weight(pts), [], 0
    for turn in range(ROUNDS):
        for _ in range(N):
            p, i = pts.copy(), rng.integers(N)
            p[i] = rng.random(2) * L if rng.random() < 0.5 else (p[i] + rng.normal(size=2) * 0.3) % L
            try:
                new = weight(p)
            except AssertionError:
                new = -np.inf
            if np.log(rng.random()) < new - now:
                pts, now, took = p, new, took + 1
        if turn >= FIRST:
            heavy.append(k * k * noise(pts, L, q * ns)[0])
    R, W = [], []
    for _ in range(1500):
        p = rng.random((N, 2)) * L
        try:
            W.append(weight(p))
        except AssertionError:
            continue
        R.append(k * k * noise(p, L, q * ns)[0])
    R, W = np.array(R), np.array(W)
    w = np.exp(W - W.max())
    w /= w.sum()
    print(f"seed {sys.argv[1]}: {took / ROUNDS / N:.2f} of the steps taken. One half at, for each spacing:")
    print(f"   strewn anyhow {half(R.mean(0)):.3f}; the same foams weighed afterwards {half(w @ R):.3f} (worth {1 / (w @ w):.0f} of {len(W)}); drawn with the weight by fair steps {half(np.mean(heavy, 0)):.3f}")
    print(f"   {time.time() - t0:.0f} s")
