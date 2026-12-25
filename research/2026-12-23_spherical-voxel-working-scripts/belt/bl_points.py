"""Q2057, closer: with signs or quarters only, do a left and a right half meet at one place, as a light electron needs?

On each foam the waves are looked for at which the lower and the upper half of the levels touch, with the three speeds there and the hand.
Usage: bl_points.py kind seed voxels
"""
import sys

import bl_common as bl
import numpy as np


def slopes(net, u, k, v):
    """The three speeds of a pair of states at one wave, as a 3 x 3 table (waves by the three sigmas)."""
    x = -net.hop * u * np.exp(1j * net.way @ k)
    V = np.zeros((3, 3))
    for a in range(3):
        M = np.einsum("wx,w,wy->xy", v[net.ends[:, 1]].conj(), 1j * net.way[:, a] * x, v[net.ends[:, 0]])
        V[a] = np.einsum("xy,syx->s", M + M.conj().T, bl.PAULI).real / 2
    return V


def points(net, u, starts, rng):
    h, box, out = net.n // 2, 2 * np.pi / net.side, []
    k0 = rng.random((starts * 12, 3)) * box
    e = np.linalg.eigvalsh(bl.table(net, u, k0))
    k0 = k0[np.argsort(e[:, h] - e[:, h - 1])[:starts]]          # begin where the gap is small
    for k in k0:
        for _ in range(40):
            e, v = np.linalg.eigh(bl.table(net, u, k[None])[0])
            gap = (e[h] - e[h - 1]) / 2
            if gap < 1e-9:
                break
            V = slopes(net, u, k, v[:, h - 1:h + 1])
            step = np.linalg.pinv(V.T, rcond=1e-6) @ np.array([0, 0, gap])
            k = k + step * min(1, .1 * box / max(np.linalg.norm(step), 1e-300))
        if gap < 1e-7:
            V = slopes(net, u, k, v[:, h - 1:h + 1])
            if not any(np.abs(np.angle(np.exp(1j * (k - o[0]) * net.side))).max() < 1e-4 for o in out):
                out.append((k, np.sign(np.linalg.det(V)), np.linalg.svd(V, compute_uv=False), e[h]))
    return out


if __name__ == "__main__":
    kind, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    net = bl.foam(n, seed)
    x = min((np.load(f) for f in (bl.HERE / "out" / ("%s%s_%d.npz" % (l, kind, seed)) for l in ("", "long")) if f.exists()), key=lambda z: float(z["value"]))["x"]
    u = np.exp(1j * x)
    k = rng.random((1500, 3)) * 2 * np.pi / net.side
    e = np.sort(np.concatenate([np.linalg.eigvalsh(bl.table(net, u, k[a:a + 50])) for a in range(0, 1500, 50)]), axis=None)
    h = len(e) // 2
    mu = (e[h - 1] + e[h]) / 2
    share = [(np.abs(e - mu) < c * net.width).mean() for c in (.025, .05, .1)]
    got = points(net, u, 60, rng)
    together = sum(any(o[1] != p[1] and np.abs(np.angle(np.exp(1j * (o[0] - p[0]) * net.side))).max() < 1e-2 for p in got) for o in got)
    v = np.array([o[2] for o in got]).reshape(-1, 3)
    line = "foam %d, %d voxels, %-8s share of levels within .025, .05, .1 widths of the middle %.5f %.5f %.5f | light halves: %d of one hand, %d of the other, %d at one place with one of the other hand" % (
        seed, n, kind, *share, sum(o[1] > 0 for o in got), sum(o[1] < 0 for o in got), together)
    if got:
        level = [np.mean([o[3] for o in got if o[1] == c]) if any(o[1] == c for o in got) else np.nan for c in (1, -1)]
        line += "; levels of the two hands %.3f hops apart; speeds the fastest way %.2f to %.2f, the slowest %.2f to %.2f hops, where light electrons on squares have 2" % (abs(level[0] - level[1]), v[:, 0].min(), v[:, 0].max(), v[:, 2].min(), v[:, 2].max())
    print(line, flush=True)
