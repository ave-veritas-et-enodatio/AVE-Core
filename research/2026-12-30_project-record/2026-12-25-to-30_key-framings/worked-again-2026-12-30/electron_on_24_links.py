"""Does an electron keep its books on the densest grid of four like directions (24 links)?  Framings thread, 2026-12-30, by hand, read by nobody. It works again what the note of
December 26 found (/mnt/project-files/own-beat/can-a-voxel-tell-its-own-next-beat_note.md, sections 4 and 7; framing 71), with time along a cube's axis and not along a link.
Step rule on every link e: (1 - spin along e)/2, the usual one that gets rid of the unwanted copies (borrowed from computing on grids). Links (+-1,+-1,0,0).
For a wave with angles k per step and a fade E per step the levels are where  G = F.F/2 + W^2 = 0,  F = sum e sin(K.e), W = M + sum (1 - cos(K.e)) over 12 links (one of each pair), K = (iE, k).
With c = cosh E, A = sum cos k_i, B = sum of cos k_i cos k_j:   G = -2 A^2 (c^2 - 1) + 2 sum sin^2 k_i (c + A - cos k_i)^2 + (M + 12 - 2 A c - 2 B)^2.  That's a QUADRATIC in c.
So each wave has two levels. If both are real, their chances have opposite signs, because the chance goes as A / (dG/dc) and a quadratic's slopes at its two roots are opposite. If not, neither beat is real.
Plain grid, 8 links: G = -(c^2 - 1) + sum sin^2 k_i + (M + 1 - c + sum(1 - cos k_i))^2, the c^2 drops out, one level, books kept (Luscher 1977)."""
import numpy as np
def dense(k, M=1e-3):
    C, S = np.cos(k), np.sin(k)
    if C.sum() < 0: C, S = -C, -S                                    # the same wave seen half a turn off in every direction
    A, B = C.sum(), C[0]*C[1]+C[0]*C[2]+C[1]*C[2]; h = M + 12 - 2*B
    g = np.array([-2*A*A, 0, 2*A*A]) + sum(2*s*s*np.array([1, 2*(A-c), (A-c)**2]) for s, c in zip(S, C)) + np.array([4*A*A, -4*A*h, h*h])
    r = np.roots(g); r = r[np.argsort(r.real)]; return r, A/(2*g[0]*r + g[1])
r, _ = dense(np.zeros(3), 1e-6); print('a wave at rest: cosh E =', r.real.round(4), ' second level: E =', round(float(np.arccosh(3)), 3), 'a step. A link is 1.414 steps long')
rng = np.random.default_rng(3); N = 20000; two = pair = 0; low = 9
for _ in range(N):
    r, w = dense(rng.uniform(-np.pi, np.pi, 3))
    if abs(r.imag).max() > 1e-9: pair += 1
    else: assert w[0].real*w[1].real < 0 and r.real.min() >= 1; two += 1; low = min(low, float(np.arccosh(r.real.max())))
print(f'{N} waves of all lengths: {two} have two real levels, one with a chance under nought (the lowest at {low:.2f} a step). {pair} have no real beat at all')
for d in ((1,0,0), (1,1,0), (1,1,1)):
    u = np.array(d)/np.linalg.norm(d); q = next((q for q in np.arange(0.02, 3.1, 0.01) if abs(dense(q*u)[0].imag).max() > 1e-9), None)
    print(d, 'the two levels meet, and stop being real,', 'never' if q is None else f'for waves under {2*np.pi/q/2**.5:.1f} links long')
u = np.array([1,1,1])/3**.5
for q in (0.3, 0.1): print('pace of the light level less 1, wave', q, 'a step along the body\'s diagonal:', f'{np.arccosh(dense(q*u, 0.0)[0].real.min())/q - 1:+.2e}')
print('Energy: a level with a chance under nought, or a beat that isn\'t real, is a wave that could come out of nothing, with nobody paying.')
print('Not said: that no other step rule can do without it. Two doors named on December 26 are still unworked.')
