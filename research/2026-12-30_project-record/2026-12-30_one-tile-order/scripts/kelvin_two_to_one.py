"""Counter-case to my expectation E4 ("a repeating order keeps a skew at (ks)^2 whatever its links"), found by the thread
"Review the sphere packing proofs" and checked here on my own reader: Kelvin's cells with the links through the six-sided walls
twice as strong as those through the squares, all coils alike. Also the voltage wave on Kelvin's corners joined by seams."""
import sys; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
import itertools
def kelvin(ratio, coils='alike'):
    n = crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'); d = np.linalg.norm(n.vec, axis=1); n.C = np.where(d < 1.17, ratio, 1.0)
    if coils == 'alike': n.L = np.ones(len(n.L))
    return n
out = [study(kelvin(r), f"Kelvin's cells, walls {r} to 1, coils alike", qs=np.array([.1, .2, .3])) for r in (2.0, 3.0, 1.0)]
# where does the 2 to 1 case show a direction: fourth power
b = Bench(kelvin(2.0)); b.pace2(); q = np.array([.15, .3, .45, .6]); U = np.array([(1, 0, 0), (1, 1, 0), (1, 1, 1)], float); U /= np.linalg.norm(U, axis=1)[:, None]
for u in U:
    m = [read(b.waves(u, x / b.s)[0], x / b.s, b.s)[0] for x in q]; co = np.linalg.solve(np.vander(q**2, 4, increasing=True), m); print('along', np.round(u, 3), 'pace^2', round(co[0], 9), 'at (ks)^2', round(co[1] / co[0], 7), 'at (ks)^4', round(co[2] / co[0], 7), flush=True)
# voltage wave on the seams' net: twelve corners a cube, four links each, all alike
P = np.array(sorted({tuple(np.mod(np.array(p), 1)) for x in ((0, .25, .5), (0, -.25, .5), (0, .25, -.5), (0, -.25, -.5)) for p in itertools.permutations(x)})); N0 = len(P); H = []
for i in range(N0):
    for j in range(N0):
        for s in itertools.product((-1, 0, 1), repeat=3):
            v = P[j] + s - P[i]
            if abs(np.linalg.norm(v) - np.sqrt(2) / 4) < 1e-9: H.append((i, j, v))
print('corners a cube', N0, 'links a corner', len(H) / N0)
def beat2(k):
    M = np.zeros((N0, N0), complex); np.fill_diagonal(M, 4.0)
    for i, j, v in H: M[i, j] -= np.exp(1j * v @ k)
    return np.linalg.eigvalsh(M)[0]

for u in list(U) + list(dirs(3)):
    x = np.array([.4, .8, 1.2, 1.6]); y = [beat2(u * t) / t**2 for t in x]; co = np.linalg.solve(np.vander(x**2, 4, increasing=True), y); print('voltage wave along', np.round(u, 3), 'k^2 term', round(co[0], 9), 'k^4 term', round(co[1], 9), ' 1/1728 =', round(1 / 1728, 9), flush=True)
json.dump(out, open('/tmp/work/out/kelvin_two_to_one.json', 'w'), indent=1)
