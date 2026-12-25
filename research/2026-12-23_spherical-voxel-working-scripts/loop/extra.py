"""Second half of Q1644 (patterns drawn at random), Q1654 (even in the offset, all four sponges), and Q1642 again for the three-port sponge.
usage: extra.py random | even | trim"""
import sys, time
import numpy as np
from walls import Sponge, sponge
sys.path.insert(0, '../sponge')
from sea import H
what = sys.argv[1]; rng = np.random.default_rng(4)
if what == 'random':
    A, _, _ = sponge('K1'); B = 2 * np.pi * np.linalg.inv(A).T; bends = []
    fill = lambda M, k: -np.abs(np.linalg.eigvalsh(H(A, M, k)[0])).sum() / 2
    for i in range(200):
        M = rng.normal(size=(5, 5, 5)) * 10 ** rng.uniform(-0.5, 1.3); M += rng.normal() * 3; k = rng.uniform(-.5, .5, 3) @ B; d = 10 ** rng.uniform(-1, .7)
        shape = np.ones_like(M) if i % 2 else rng.normal(size=M.shape)       # a uniform offset, or a push of any other shape
        bends.append((fill(M + d * shape, k) + fill(M - d * shape, k) - 2 * fill(M, k)) / (d * d * (shape ** 2).mean()))
    print(f"200 patterns drawn at random, pushed evenly (100) or in a random shape (100): second difference of the filled waves' energy per push squared, largest {max(bends):.3f}, smallest {min(bends):.3f}: never upward: {max(bends) < 0}")
if what == 'even':
    for name in ('D', 'K1', 'K2', 'G'):
        S = Sponge(name, 7, wall=2.5); B = 2 * np.pi * np.linalg.inv(S.A).T; k = np.array([.25, .25, .25]) @ B; s = S.sign(); r = []
        fill = lambda M: -np.abs(np.linalg.eigvalsh(H(S.A, M, k)[0])).sum() / 2 / S.voxels
        e0 = fill(3 * s)
        for d in (.1, .5): r.append((fill(3 * s + d) - e0, fill(3 * s - d) - e0))
        print(f"sponge {name}, 3 depths: offset +0.1 and -0.1 beats: {r[0][0]:+.6f}, {r[0][1]:+.6f}; +0.5 and -0.5: {r[1][0]:+.6f}, {r[1][1]:+.6f} beats a voxel; differ by {max(abs(a - b) for a, b in r):.0e}", flush=True)
if what == 'trim':
    for name, m in (('G', 2.), ('G', 6.), ('D', 6.)):
        S = Sponge(name); S.balanced(m); d = .05 * m; c, w = {('G', 2.): -.0167, ('G', 6.): -.0104, ('D', 6.): -.00734}[name, m], .002
        for _ in range(4):                                                   # the weight squared is a parabola in the move near its zero
            x = np.array([c - w, c, c + w]); y = np.array([S.weight(offset=d, move=q)[0] ** 2 for q in x]); a, b, _ = np.polyfit(x - c, y, 2); c = c - b / (2 * a); w /= 8
        print(f"sponge {name}, {m:g} depths: 5 % offset, walls moved by {c:+.7f} s: weight {abs(S.weight(offset=d, move=c)[0]):.1e} beats", flush=True)
