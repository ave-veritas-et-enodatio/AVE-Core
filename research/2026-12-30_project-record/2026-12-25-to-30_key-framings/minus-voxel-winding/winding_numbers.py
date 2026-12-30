"""Own quick check of test 2b (what winds the minus voxels). Same definitions as the author's note, own code.
A voxel: a bare two-part wave c and inner levels s at +E or -E; at the port that points along o the wave is c + (g cos x + i g sin x o.sigma) s.
A contact: psi1(d)^dagger (i d.sigma) psi2(-d) + h.c., one step. Energy of the filled half: minus half the sum of all |levels|. At rest, nothing in time."""
import itertools, time
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)
t0 = time.time()
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
I2 = np.eye(2, dtype=complex)
sp = lambda d: np.tensordot(np.asarray(d, float), S, 1)
E = lambda H: -np.abs(np.linalg.eigvalsh(H)).sum(-1) / 2

# 1. mirror rule: two random halves joined by one contact of rank m; the partner of A behind the wall is A mirrored with plus and minus traded
bad, gain = 0, []
for t in range(2000):
    n, m = rng.integers(2, 7), rng.integers(1, 3)
    def half():
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        return (a + a.conj().T) / 2
    A, B = half(), half()
    V = np.zeros((n, n), complex); V[:m, :m] = np.diag(rng.uniform(.2, 2, m))
    def e(P, Q):                                        # Q sits behind the wall, coupled part to part
        return E(np.block([[P, V], [V.conj().T, Q]]))
    trade = lambda P: -P                               # mirror image with plus and minus traded: -P in the same basis (V real and diagonal)
    got, mean = e(A, B), (e(A, trade(A)) + e(trade(B), B)) / 2
    bad += got < mean - 1e-9
    gain.append((got - mean) / abs(got))
print(f'1. mirror rule: exceptions {bad} in 2000, gain {min(gain):.1e} to {max(gain):.2f} of the energy, middle {np.median(gain):.3f}')

# 2. and 3. bulk
def P(o, lev):
    return np.concatenate([I2] + [g * np.cos(x) * I2 + 1j * g * np.sin(x) * sp(o) for _, g, x in lev], 1)
def bulk(ways, vA, vB, tA, tB, K, inner=1.):
    n = 2 * (1 + len(vA))
    h = np.zeros((len(K), n, n), complex)
    for d in ways:
        M = P(d, vA).conj().T @ (1j * sp(d)) @ P(-d, vB)
        M[2:, 2:] *= inner
        h += np.exp(1j * K @ d)[:, None, None] * M
    DA = np.diag(np.repeat([tA] + [l[0] for l in vA], 2)); DB = np.diag(np.repeat([tB] + [l[0] for l in vB], 2))
    H = np.zeros((len(K), 2 * n, 2 * n), complex)
    H[:, :n, :n], H[:, n:, n:], H[:, :n, n:], H[:, n:, :n] = DA, DB, h, h.conj().transpose(0, 2, 1)
    return E(H).mean() / 2
cub = np.concatenate([np.eye(3), -np.eye(3)])
D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
def grid(cell, n):
    f = (np.array(list(itertools.product(range(n), repeat=3))) + .5) / n
    return f @ (2 * np.pi * np.linalg.inv(cell).T)
nets = {'cubic': (cub, np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]), 6, .5), 'plain four ports': (D, np.array([D[1] - D[0], D[2] - D[0], D[3] - D[0]]), 4, .75)}
for name, (ways, cell, z, step) in nets.items():
    K = grid(cell, 12); K = K[:len(K) // 2]
    diff, cut, both_ = [], [], []
    for deg, g, E0 in itertools.product((15, 30, 45, 60, 75), (.3, .6, 1., 2.), (1., 2., 4., 8.)):
        x = np.radians(deg); tr = (z * g * np.sin(x)) ** 2 / E0
        one = lambda s, x: [(s * E0, g, x)]
        for inner, out in ((1., diff), (0., cut)):
            opp = bulk(ways, one(1, x), one(-1, -x), -tr, tr, K, inner)
            ali = bulk(ways, one(1, x), one(-1, x), -tr, tr, K, inner)
            out.append((ali - opp) * step * 903.3)
        pm = lambda a, b: [(E0, g, a), (-E0, g, b)]
        both_.append((min(bulk(ways, pm(x, x), pm(-x, -x), 0, 0, K), bulk(ways, pm(x, x), pm(x, x), 0, 0, K)) - bulk(ways, pm(x, -x), pm(x, -x), 0, 0, K)) * step * 903.3)
    diff, cut, both_ = map(np.array, (diff, cut, both_))
    print(f'2. {name}: opposite lies lower in {(diff > 0).sum()} of 80, by {diff.min():.3g}, {np.median(diff):.3g}, {diff.max():.3g} J a voxel (least, middle, most)')
    print(f'   with the inner levels not in touch, as in the first test: opposite lower in {(cut > 0).sum()} of 80, {cut.min():.3g} to {cut.max():.3g} J')
    print(f'3. {name}: a voxel with both levels, plus against minus, lies below both ways of winding it as a whole in {(both_ > 0).sum()} of 80, by {both_.min():.2g} to {both_.max():.3g} J')
print(f'   {time.time() - t0:.0f} s')

# 4. does a voxel wind at all? real space, closed box, half a turn round each way. Kelvin's foam: 14 walls, hexagons and squares
def box(pts, L, reach):
    out = []
    for i, p in enumerate(pts):
        for q, j in ((q, j) for j, q in enumerate(pts)):
            for s in itertools.product((-1, 0, 1), repeat=3):
                d = q + np.array(s) * L - p
                r = np.linalg.norm(d)
                if 1e-9 < r < reach and (i, tuple(np.round(d, 6))) < (j, tuple(np.round(-d, 6))):
                    out.append((i, j, d / r, np.exp(1j * np.pi / L * d.sum()) if True else 1, r))
    return out
def kelvin(n):
    pts = np.array([np.array(c) + o for c in itertools.product(range(n), repeat=3) for o in (0., .5)], float)
    return pts, box(pts, n, 1.01)                      # 8 at 0.866, 6 at 1
def cubic(n):
    pts = np.array(list(itertools.product(range(n), repeat=3)), float)
    return pts, box(pts, n, 1.01)
def energy(x, N, con, g, E0, w):
    """x: windings of the plus and the minus level of each voxel. Returns energy a voxel in steps and its slope."""
    xp, xm = x[:N], x[N:]
    n = 6; H = np.zeros((N * n, N * n), complex)
    for v in range(N):
        H[v * n + 2, v * n + 2] = H[v * n + 3, v * n + 3] = E0; H[v * n + 4, v * n + 4] = H[v * n + 5, v * n + 5] = -E0
    port = lambda v, o: np.concatenate([I2, g * np.cos(xp[v]) * I2 + 1j * g * np.sin(xp[v]) * o, g * np.cos(xm[v]) * I2 + 1j * g * np.sin(xm[v]) * o], 1)
    dport = lambda v, o, m: np.concatenate([0 * I2] + [((-g * np.sin(y) * I2 + 1j * g * np.cos(y) * o) if l == m else 0 * I2) for l, y in enumerate((xp[v], xm[v]))], 1)
    O = [sp(d) for _, _, d, _, _ in con]
    for (i, j, d, ph, r), o in zip(con, O):
        M = w(r) * ph * port(i, o).conj().T @ (1j * o) @ port(j, -o)
        H[i * n:i * n + n, j * n:j * n + n] += M; H[j * n:j * n + n, i * n:i * n + n] += M.conj().T
    l, U = np.linalg.eigh(H)
    rho = -(U * np.sign(l)) @ U.conj().T / 2            # dE = tr(rho dH)
    gr = np.zeros(2 * N)
    for (i, j, d, ph, r), o in zip(con, O):
        R = rho[j * n:j * n + n, i * n:i * n + n]
        for m in (0, 1):
            gr[m * N + i] += 2 * np.real(np.trace(R @ (w(r) * ph * dport(i, o, m).conj().T @ (1j * o) @ port(j, -o))))
            gr[m * N + j] += 2 * np.real(np.trace(R @ (w(r) * ph * port(i, o).conj().T @ (1j * o) @ dport(j, -o, m))))
    return -np.abs(l).sum() / 2 / N, gr / N
hexa, sq = 3 * np.sqrt(3) / 2 / 8, 1 / 8               # wall areas of Kelvin's cell of width 1
laws = {'all walls alike': lambda r: 1., 'by the area of the wall': lambda r: (hexa if r < .9 else sq) / ((8 * hexa + 6 * sq) / 14)}
pc, cc = cubic(4)
for g, E0 in ((.6, 2.), (1., 2.), (2., 4.)):
    N = len(pc); u = np.concatenate([np.ones(N), -np.ones(N)])
    e0, s0 = energy(0 * u, N, cc, g, E0, laws['all walls alike'])
    print(f'4. cubic, evenly stacked, tie {g}: pull at no winding {abs(s0).max() * N:.1e} steps a radian')
pk, ck = kelvin(2)
N = len(pk); u = np.concatenate([np.ones(N), -np.ones(N)])
print(f'   Kelvin box: {N} voxels, {2 * len(ck) / N:.0f} walls each')
for lname, w in laws.items():
    z = 14; step = 3 / 14 * 903.3                      # a bare wave runs at z/3 steps a contact, on the mean
    for g, E0 in ((.3, 1.), (.6, 2.), (1., 2.), (2., 4.)):
        e0, s0 = energy(0 * u, N, ck, g, E0, w)
        ends, lows = [], []
        for run in range(4):
            r = minimize(energy, rng.uniform(-np.pi, np.pi, 2 * N), args=(N, ck, g, E0, w), jac=True, method='L-BFGS-B', options={'maxiter': 250})
            h = np.sign(np.sin(2 * r.x)); size = np.abs(np.sin(r.x))
            same = max((h[:N] == s).sum() + (h[N:] == -s).sum() for s in (1, -1))
            ends.append(int(same)); lows.append(r.fun)
        a = np.linspace(0, np.pi, 25)[1:-1]
        up = [energy(t * u, N, ck, g, E0, w)[0] for t in a]
        print(f'   Kelvin, {lname}, tie {g:g}, level {E0:g}: pull at no winding {s0[0] * N * step:+.3g} J a radian on plus, {s0[N] * N * step:+.3g} on minus; from {len(ends)} random starts {ends} of {2 * N} levels wound one way (minus against plus); lowest {(e0 - min(lows)) * step:.3g} J a voxel below no winding, best common way {(e0 - min(up)) * step:.3g} J at {np.degrees(a[int(np.argmin(up))]):.0f} degrees')
print(f'   {time.time() - t0:.0f} s')

# 5. plain arithmetic
R = 14.5e9 * 9.4607e15; c = 2.99792458e8
rate = 4 * np.pi * R ** 2 * c / (3.5e-29) ** 3
print(f'5. new voxels a second out to 14.5 billion light years {rate:.2e} (cubes of 3.5e-29 m); at 0.2 and 444 J each {rate * .2:.1e} and {rate * 444:.1e} W')
print(f'   least price of a voxel wound wrong, 0.05 J, over 15 thousandths of an electron volt: {.05 / (.015 * 1.602e-19):.1e}')
print(f'   {time.time() - t0:.0f} s')
