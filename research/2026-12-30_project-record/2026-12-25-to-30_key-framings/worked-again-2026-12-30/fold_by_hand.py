"""A FOLD ON THE GRID WITH 24 LINKS, worked again by another road (2026-12-30). The one-tile thread's idea and sum: one-tile-order/scripts/after_one_level.py, part D.
The road here: no contour sums and no swings of a repeat for the chances. A stack of layers, the same on both sides of one mirror, is written down as one big law and turned round (inverse).
What a source on one side gives at mirror places on the other side has to be a table without a number under nought. That's asked at a fold, and at a mirror between two layers of the plain 24 links.
Walls: 24-cell: 2 a layer's room, root 2 / 3 each of the 24 walls. Next to a fold a room is a prism there: root 2 / 4 for each of 12 sides, 2 through the fold. A layer's step is 1, a link root 2.
PRICE BY HAND, plain waves: a fold is one slab of straight steps with the 12 links of a layer in it. In it E^2 + E^4/12 = k^2 - S4/12 - S22/4, S4 = sum k_i^4, S22 = sum over pairs k_i^2 k_j^2.
So pace - 1 = -(k^4/12 + S4/12 + S22/4) / (2 k^2) / L: along an edge -1/24, a face's diagonal -3/64, the body's -7/144, times (k link)^2 / L. The 24 links alone miss by the 4th power only.
Borrowed: the electron's step rule (1 - spin along the link) / 2, and reading a fade as a beat. Free waves, no force, small signal, lossless. Energy: nothing in, nothing out.   python3 -I fold_by_hand.py"""
import numpy as np, itertools
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1.0, -1.0]).astype(complex)
g = [np.kron(sy, s) for s in (sx, sy, sz)] + [np.kron(sz, s0)]          # three for space, the last for time
one = np.eye(4); r2 = 2**.5
for a in range(4):
    for b in range(4): assert np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * one)
inl = [(np.array(v), i, j) for i, j in itertools.combinations(range(3), 2) for si in (1, -1) for sj in (1, -1) for v in [[si * (m == i) + sj * (m == j) for m in range(3)]]]
def hop(area, n, phase): return area * (sum(n[m] * g[m] for m in range(4)) - one) / 2 * phase
def inside(k, area): return sum(hop(area, list(v / r2) + [0], np.exp(1j * (v @ k))) + area / 2 * one for v, _, _ in inl)
def slant(k, up):
    M = np.zeros((4, 4), complex)
    for i in range(3):
        for s in (1, -1):
            n = [0, 0, 0, up / r2]; n[i] = s / r2; M += hop(r2 / 3, n, np.exp(1j * s * k[i]))
    return M
def stack(k, joints):
    """layers one above the other. joints[j] = 'f' (fold) or 's' (slantwise) between layer j and j+1; both ends are closed off by a fold's wall with nothing behind it"""
    n = len(joints) + 1; D = np.zeros((4 * n, 4 * n), complex); J = ['f'] + list(joints) + ['f']; b = lambda j: slice(4 * j, 4 * j + 4)
    for j in range(n):
        area = sum(r2 / 4 if x == 'f' else r2 / 6 for x in (J[j], J[j + 1])); D[b(j), b(j)] = inside(k, area) + sum((1.0 if x == 'f' else r2) * one for x in (J[j], J[j + 1]))
        if j < n - 1:
            if joints[j] == 'f': D[b(j), b(j + 1)] = hop(2, [0, 0, 0, 1], 1); D[b(j + 1), b(j)] = hop(2, [0, 0, 0, -1], 1)
            else: D[b(j), b(j + 1)] = slant(k, 1); D[b(j + 1), b(j)] = slant(k, -1)
    return D
def table(k, half, middle):
    """sources below the middle joint, readings at their mirror images above it: lowest and highest number of the table, and how far it is from being its own mirror"""
    joints = list(half)[::-1] + [middle] + list(half); D = stack(k, joints); n = len(joints) + 1; h = n // 2; G = np.linalg.inv(D); T = np.zeros((4 * h, 4 * h), complex)
    for a in range(h):
        for b in range(h): T[4 * a:4 * a + 4, 4 * b:4 * b + 4] = G[4 * (h + a):4 * (h + a) + 4, 4 * (h - 1 - b):4 * (h - 1 - b) + 4] @ g[3]
    off = np.abs(T - T.conj().T).max() / np.abs(T).max(); e = np.linalg.eigvalsh((T + T.conj().T) / 2); return e[0] / np.abs(e).max(), e[-1] / np.abs(e).max(), off
rng = np.random.default_rng(1230); W = rng.uniform(-np.pi, np.pi, (300, 3))
print('chances across one mirror, 300 waves of all lengths: lowest number over the largest one (nought but for rounding = sound)')
for L in (1, 2, 3, 5, 8):
    half = (['s'] * (L - 1) + ['f']) * 3; half = half[:-1]
    q = [table(k, half, 'f') for k in W]; print(f'   a fold every {L} layers, mirror in a fold:            lowest {min(x[0] for x in q):+.1e}, not its own mirror by {max(x[2] for x in q):.0e}')
q = [table(k, ['s'] * 11, 's') for k in W]; print(f'   24 links alike, 24 layers, mirror between two layers: lowest {min(x[0] for x in q):+.1e}; waves with a number under nought: {sum(x[0] < -1e-9 for x in q)} of {len(q)}; not its own mirror by {max(x[2] for x in q):.0e}')
small = [table(0.05 * k / np.linalg.norm(k), ['s'] * 11, 's')[0] for k in W[:50]]; print(f'   the same for long waves (126 layers a wave): lowest {min(small):+.2f} to {max(small):+.2f}')
# pace: the slowest fade of one repeat, from the law in z = fade over one repeat
def repeat(k, L, el):
    n = 2 * L; m = 4 if el else 1; A = np.zeros((3, m * n, m * n), complex); b = lambda j: slice(m * j, m * j + m); f = lambda j: 'f' if j % L == L - 1 else 's'
    for j in range(n):
        two = (f(j - 1), f(j)); area = sum(r2 / 4 if x == 'f' else r2 / 6 for x in two)
        if el: A[1][b(j), b(j)] += inside(k, area) + sum((1.0 if x == 'f' else r2) * one for x in two); up, dn = (hop(2, [0, 0, 0, 1], 1), hop(2, [0, 0, 0, -1], 1)) if f(j) == 'f' else (slant(k, 1), slant(k, -1))
        else:
            A[1][b(j), b(j)] += area / r2 * sum(1 - np.cos(v @ k) for v, _, _ in inl) + sum(2.0 if x == 'f' else 2.0 for x in two); up = dn = -np.array([[2.0 if f(j) == 'f' else 2 / 3 * np.cos(k).sum()]])
        o = (j + 1) // n; A[1 + o][b(j), b((j + 1) % n)] += up; A[1 - o][b((j + 1) % n), b(j)] += dn
    return A
def fades(A):
    n = A.shape[1]; Z, I = np.zeros((n, n)), np.eye(n); from scipy.linalg import eigvals
    w = eigvals(np.block([[Z, I], [-A[0], -A[1]]]), np.block([[I, Z], [Z, A[2]]])); w = w[np.isfinite(w)]; return w[(np.abs(w) < 1 - 1e-9) & (np.abs(w) > 1e-12)]
print('pace less 1, times L, over (wave number x link)^2: along an edge, a face, the body. By hand for plain waves: %.4f %.4f %.4f' % (-1 / 24, -3 / 64, -7 / 144))
for L in (1, 2, 3, 6, 12):
    row = []
    for el in (0, 1):
        for u in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
            k = 0.06 * np.array(u) / np.linalg.norm(u); w = fades(repeat(k, L, el)); E = -np.log(np.abs(w).max()) / (2 * L); row.append((E / 0.06 - 1) * L / (0.06**2 * 2))
    print(f'   L = {L:2d}: plain ' + ' '.join(f'{x:+.4f}' for x in row[:3]) + '   electron ' + ' '.join(f'{x:+.4f}' for x in row[3:]))
