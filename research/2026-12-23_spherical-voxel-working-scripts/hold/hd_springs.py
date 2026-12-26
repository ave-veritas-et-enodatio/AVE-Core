"""Usage: hd_springs.py 2 | 3 | 4 [kinds]. Place and size apart, for a foam in good order (Kelvin's cells), small changes. All second slopes of a voxel's four numbers: its middle (3) and its room.
For every pattern that fits a box: place with all rooms kept, size with all middles kept, and both free. How many electron-like waves 12 light-like and 4 plain ones bear.
These counts are for the patterns that FIT THE BOX and fall with a larger box: hd_long.py has them for an endless foam. Corrected 2026-12-26: a pattern of the larger box was kept as 0.333 and is now 1/3; and where all rooms are kept the wave of the rooms ran
the wrong way (a sign), which made those springs too large, light's mean 47 and not 38 a kind. The counts borne in the boxes of 16 and 54 did not move at the ties in use."""
from hd_lib import *
import sys, time
m = int(sys.argv[1]) if len(sys.argv) > 1 else 2
P, L = bcc(m); n = len(P); ks = grid(2, L) if m == 2 else np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]]) * np.pi / 2 / L[0, 0]
kinds = {'light': lambda F: F.light(ks, grad=True)[1], 'plain': lambda F: F.plain(ks, grad=True)[1]}
if m == 2: kinds['light, whole lines'] = lambda F: F.lightw(ks, grad=True, tol=1e-13)[1]
for name, kd, r, row in (('row A.81', 'A', .812, ROW), ('row G.70', 'G', .703, ROW), ('A.81', 'A', .812, None), ('A.5', 'A', .5, None), ('A.3', 'A', .3, None), ('A1', 'A', 1., None),
                         ('G.70', 'G', .703, None), ('G.5', 'G', .5, None), ('G.3', 'G', .3, None), ('G1', 'G', 1., None)):
    kinds[name] = lambda F, kd=kd, r=r, row=row: F.sea(ks, kd, r, row, grad=True)[1]
more = sys.argv[2].split(',') if len(sys.argv) > 2 else ('row A.81', 'row G.70', 'A.81', 'G.70', 'G1')       # for the larger box, to split the work
if m >= 3: kinds = {k: v for k, v in kinds.items() if k in ('light', 'plain') or k in more}
if m == 2:
    for q in (.5, 1, 2, 4, 8, 16): kinds['light weighing %g' % q] = lambda F, q=q: F.light(ks, q, grad=True)[1]; kinds['plain weighing %g' % q] = lambda F, q=q: F.plain(ks, q, grad=True)[1]
d = .004; z = np.zeros(n); F0 = Foam(P, z, L); Vx, Vw = F0.dV()
H = {k: np.zeros((4, n, 4)) for k in kinds}
for b in range(4):
    g = []
    for sg in (1, -1):
        X, w = P.copy(), z.copy()
        if b < 3: X[0, b] += sg * d
        else: w[0] += sg * d
        F = Foam(X, w, L); g.append({k: f(F) for k, f in kinds.items()})
    for k in kinds: H[k][b] = np.c_[(g[0][k][0] - g[1][k][0]) / (2 * d), (g[0][k][1] - g[1][k][1]) / (2 * d)]
print('one voxel moved, middles of the others kept: spring with rooms as they come'); print({k: round(float(H[k][0, 0, 0]), 2) for k in kinds})
# all patterns that fit the box
a = 2 ** (1 / 3); G = [np.array(x) for x in itertools.product(range(-4, 5), repeat=3) if sum(x) % 2 == 0]; stars = {}
for h in itertools.product(range(2 * m), repeat=3):
    x = np.array(h) / m; x = min((x - g for g in G), key=lambda y: round((y ** 2).sum(), 9)); key = tuple(np.round(np.sort(abs(x))[::-1], 12).tolist()); stars[key] = stars.get(key, 0) + 1
Q = {k: np.array(k) * 2 * np.pi / a for k in sorted(stars, key=lambda t: sum(y * y for y in t))}
def bloch(M, q):  # M[b, j, c] with voxel 0 in front
    ph = np.exp(1j * (P - P[0]) @ q); return np.einsum('bjc,j->bc', M, ph)
res = {}; free = {}                                   # free: with w alike, every wall halfway between two middles, so that a voxel's room follows from the middles
for key, q in Q.items():
    if sum(key) == 0: continue
    ph = np.exp(1j * (P - P[0]) @ q); vx = np.einsum('jb,j->b', Vx[:, 0, :], ph); vw = (Vw[:, 0] * ph).sum()      # these are the rooms of the others by voxel 0, so the sign is turned against the sums of bloch
    T = np.eye(4, dtype=complex); T[3, :3] = -vx / vw; T[3, 3] = 1 / vw
    for k in kinds:
        D = bloch(H[k], q).conj(); D = (D + D.conj().T) / 2; res[(k, key)] = T.conj().T @ D @ T; free[(k, key)] = D[:3, :3]
def tip(blk, k, res=res):
    best = (1e9, None)
    for key in Q:
        if sum(key) == 0: continue
        A = 12 * res[('light', key)][blk, blk] + 4 * res[('plain', key)][blk, blk]; B = res[(k, key)][blk, blk]
        Li = np.linalg.inv(np.linalg.cholesky(np.atleast_2d(A))); x = np.linalg.eigvalsh(Li @ np.atleast_2d(B) @ Li.conj().T)[0]
        if x < 0: best = min(best, (-1 / x, key))
    return best
place, size, both = slice(0, 3), slice(3, 4), slice(0, 4)
sh = lambda key: tuple(round(x, 3) for x in key)
print('\nvoxels in the box %d, patterns:' % n, {sh(k): v for k, v in stars.items()})
print('second slopes a voxel. place: least and greatest over the patterns; size: the same, for room as a number (1 = a voxel\'s mean room)')
for k in kinds:
    pl = np.concatenate([np.linalg.eigvalsh(res[(k, key)][place, place]) for key in Q if sum(key)]); si = np.array([res[(k, key)][3, 3].real for key in Q if sum(key)])
    print('%-20s place %8.2f to %8.2f    size, middles kept %7.2f to %7.2f' % (k, pl.min(), pl.max(), si.min(), si.max()))
H0 = {key: 12 * res[('light', key)] + 4 * res[('plain', key)] for key in Q if sum(key)}
print('hold of 12 light-like and 4 plain waves: softest place %.0f, softest size %.0f' % (min(np.linalg.eigvalsh(h[:3, :3])[0] for h in H0.values()), min(h[3, 3].real for h in H0.values())))
print('\nelectron-like waves borne   place, rooms kept        size, middles kept       both free                each wall halfway (added after the check)')
for k in kinds:
    if k.startswith(('light', 'plain')): continue
    t = [tip(b, k) for b in (place, size, both)] + [tip(place, k, free)]
    print('%-20s' % k, '   '.join('%6.1f at %-16s' % (x[0], sh(x[1])) for x in t))
print('\nknown list, 24 tied directly: softest second slopes (place with rooms kept; size with middles kept; both free)')
for k in ('A.81', 'A.5', 'A.3', 'A1', 'G.70', 'G.5', 'G.3', 'G1', 'row A.81', 'row G.70'):
    if k not in kinds: continue
    x = 24 * (28 if k.startswith('row') else 1); M = {key: H0[key] + x * res[(k, key)] for key in H0}
    print('%-10s x%4d  %9.1f %9.1f %9.1f' % (k, x, min(np.linalg.eigvalsh(h[:3, :3])[0] for h in M.values()), min(h[3, 3].real for h in M.values()), min(np.linalg.eigvalsh(h)[0] for h in M.values())))
np.save('out/springs_%d%s.npy' % (n, '_weaker' if len(sys.argv) > 2 else ''), {str(k): v for k, v in res.items()}, allow_pickle=True)
