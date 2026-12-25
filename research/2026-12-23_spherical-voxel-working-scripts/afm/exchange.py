"""Q1671, Q1672: what may be left over when neighbors are opposite?  Size rest (plus and minus differ in size) and tilt (not quite 180 degrees apart).

1. The exchange of plus and minus on the wave equation: which offset does it turn round?
2. Laws drawn at random, with and without the exchange, on the real lists of neighbors: where do two unlike sets come to rest?
3. The force that makes hematite lean: what is left of it in the four orders?"""
import itertools, os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sponge'))
from waves import sponge                                                      # noqa: E402

# ---------------------------------------------------------------- 1. the matrices
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex)
kron = np.kron; al = [kron(sz, s) for s in (sx, sy, sz)]; beta = kron(sx, s0); g5 = kron(sz, s0); quarter = 1j * beta @ g5
def acts(U, X, conj=False): return U @ (X.conj() if conj else X) @ np.linalg.inv(U)
def sign(a, b): return '+' if np.allclose(a, b) else '-' if np.allclose(a, -b) else '?'
moves = {'shift by a voxel (g5)': (g5, False, +1), 'turning inside out (g5 beta, r -> -r)': (g5 @ beta, False, -1), 'time run backward': (kron(s0, 1j * sy), True, -1)}
print("1. what each move does to the parts of H = alpha.p + beta M + (i beta g5) N; p turns round where r does and when time runs backward")
for n, (U, c, p) in moves.items():
    run = all(np.allclose(acts(U, a, c) * p, a) for a in al)
    print(f"   {n}: the running part stays: {run}; in-phase offset {sign(acts(U, beta, c), beta)}; quarter-turn offset {sign(acts(U, quarter, c), quarter)}")
print("   the pattern itself changes sign under r -> r + shift (K1, K2) or r -> -r (D, G), so the first two moves put it back; an offset with '-' is forbidden by that move")

# ---------------------------------------------------------------- 2. random laws on the real nets
def net(name):
    """voxels of one repeat, kinds, windows to neighbors with the direction, and the exchange as a list of places"""
    A, P, Q = sponge(name); R = np.vstack([P, Q]); kind = np.r_[np.ones(len(P)), -np.ones(len(Q))]; reach = {'D': 1.01, 'K1': 1.16, 'K2': 1.16, 'G': 1.01}[name]
    T = np.array(list(itertools.product(range(-5, 6), repeat=3))) @ A; win = []
    for i in range(len(R)):
        for j in range(len(R)):
            for t in T:
                d = R[j] + t - R[i]; l = np.linalg.norm(d)
                if 1e-6 < l < reach: win.append((i, j, d))
    def place(x):
        f = np.linalg.norm(((x - R) @ np.linalg.inv(A) + .5) % 1 - .5, axis=1); k = int(np.argmin(f)); return k if f[k] < 1e-6 else -1
    if name in ('D', 'G'): how = 'inside out'; ex = [place(-r) for r in R]
    else:
        how = 'shift'
        for t in ([R[len(P)] - R[0]] if name == 'K1' else [R[2] - R[0]]): ex = [place(r + t) for r in R]
    assert min(ex) >= 0 and all(kind[ex[i]] == -kind[i] for i in range(len(R)))
    return A, R, kind, win, how, ex

rng = np.random.default_rng(5)
def law(n, win, kind, size):
    """each voxel holds a number of size and angle, z.  A preference for opposite signs across unlike windows and equal ones across like windows, a depth per voxel, and everything else drawn at random"""
    pairs = np.array([(i, j) for i, j, _ in win]); like = kind[pairs[:, 0]] == kind[pairs[:, 1]]; J = np.where(like, -1., 1.)
    c = lambda k: size * (rng.normal(size=k) + 1j * rng.normal(size=k)); a, b, e, h, q, w = c(len(win)), c(len(win)), c(n), c(n), c(n), c(len(win)); r = size * rng.normal(size=n)
    def E(z):
        zi, zj = z[pairs[:, 0]], z[pairs[:, 1]]
        return ((J * zi * zj.conj()).real / 2 + (a * zi * zj.conj() + b * zi * zj + w * zi * np.abs(zi)**2 * zj.conj()).real / 4).sum() + ((r - 1) * np.abs(z)**2 + np.abs(z)**4 + (h * z + e * z * z + q * z * np.abs(z)**2).real).sum()
    return E
print("\n2. laws drawn at random (contact terms of every angle, a pull along any angle, squares and cubes), their size 0.05 of the neighbors' preference; 40 laws each")
for name in ('K1', 'K2', 'D', 'G'):
    A, R, kind, win, how, ex = net(name); n = len(R); un = sum(kind[i] != kind[j] for i, j, _ in win) / n
    for keep in ('nothing', 'the exchange', 'the exchange and time run backward'):
        size_rest, tilt, off = [], [], []
        for _ in range(40):
            E = law(n, win, kind, .05)
            def X(z):
                y = np.empty_like(z); y[ex] = -(z if how == 'shift' else z.conj()); return y
            maps = [lambda z: z] + ([X] if keep != 'nothing' else []); maps = maps + ([lambda z, m=m: m(z).conj() for m in list(maps)] if 'time' in keep else [])
            F = lambda x: sum(E(m(x[:n] + 1j * x[n:])) for m in maps) / len(maps)
            x = np.r_[kind * 1.5, np.zeros(n)]
            for _ in range(6):                                                # start again where it stopped, until it stays
                y = minimize(F, x, method='BFGS', options=dict(gtol=1e-11, maxiter=800)).x; done = np.abs(y - x).max() < 1e-7; x = y
                if done: break
            z = x[:n] + 1j * x[n:]
            sw = np.abs(z).mean(); size_rest.append(abs(z.mean().real) / sw); tilt.append(abs(z.mean().imag) / sw); off.append(np.degrees(np.abs(np.angle((z*kind).mean()))))
        f = lambda v: f"{np.median(v):.0e} (most {max(v):.0e})"
        print(f"   {name}, {un:.0f} unlike windows a voxel, exchange = {how}; law keeps {keep}: size rest {f(size_rest)}, tilt {f(tilt)} of the swing" + (f"; in {sum(v > 1e-6 for v in size_rest)} of 40 the size rest is not zero, the swing itself stands there at {', '.join(f'{o:.0f}' for v, o in zip(size_rest, off) if v > 1e-6)} degrees" if keep != 'nothing' and max(size_rest) > 1e-6 else ''), flush=True)

# ---------------------------------------------------------------- 3. the leaning force of hematite
print("\n3. the leaning force: every window from a plus voxel to a minus voxel adds D sin(angle of plus - angle of minus), D drawn at random and then made to keep the moves")
def after(name, moves, seed):
    """sum over the windows of a repeat, and the size of one, when the law keeps the listed moves"""
    A, R, kind, win, how, ex = net(name); r = np.random.default_rng(seed); near = lambda d: tuple(np.round(d, 4) + 0.)
    D = {(i, near(d)): r.normal() for i, j, d in win if kind[i] > 0 > kind[j]}; to = {(i, near(d)): j for i, j, d in win}; keep = dict(D)
    if 'exchange' in moves:
        for (i, d) in D:                                                      # voxel i (plus), its minus neighbor j in direction d
            j = to[(i, d)]
            if how == 'shift': twin, sg = (ex[j], near(-np.array(d))), -1     # (plus, minus, d) goes to (minus, plus, d), read from its plus voxel: direction -d, angles in the other order
            else: twin, sg = (ex[j], d), +1                                   # places and order both turn round, and the angle goes to 180 - angle: the term comes back as it was
            keep[(i, d)] = (D[(i, d)] + sg * D[twin]) / 2
    if 'time' in moves: keep = {k: 0. for k in keep}                          # angle -> -angle turns every such term round
    v = np.array(list(keep.values())); return abs(v.sum()), np.sqrt((v**2).mean()), len(v)
for name in ('K1', 'K2', 'D', 'G'):
    q = np.array([after(name, 'exchange', s) for s in range(200)])
    print(f"   {name}: {int(q[0, 2])} such windows in a repeat; force of one {q[:, 1].mean():.2f}; sum over all, law keeps the exchange: {'at most ' + format(q[:, 0].max(), '.0e') if q[:, 0].max() < 1e-9 else 'as a rule ' + format(np.sqrt((q[:, 0]**2).mean()), '.1f')}; law is also the same when run backward in time: {after(name, 'exchange time', 0)[0]:.0f}")
print("   hematite itself: every inversion carries each set into itself, so all windows from plus to minus may push the same way; the lean is half the angle whose tangent is D over the preference")
print(f"   a tilt of 9.06e-17 asks for D = {2*9.06e-17:.1e} of the preference")
