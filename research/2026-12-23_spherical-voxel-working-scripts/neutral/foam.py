"""Q1679, Q1680, Q1687: can the foam hold three phases in balance?  Kelvin's foam, voxels at the corners and the middle of cubes; lengths in cubes here."""
import itertools, os, sys
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(4)
bal = lambda p: sorted(q % 3 for q in p) == [0, 1, 2]
best = max(sum(bal([c[i] for i in t]) for t in itertools.combinations(range(4), 3)) for c in itertools.product(range(3), repeat=4))
print(f"1. four voxels at a corner, three phases: at most {best} of its 4 seams have all three")

def kelvin(n):
    """voxels, seams (three voxels each) and corners (four) of n cubes a side, repeated"""
    cells = [np.array(c) * 2 + d for c in itertools.product(range(n), repeat=3) for d in ((0, 0, 0), (1, 1, 1))]; key = {tuple(c % (2*n)): i for i, c in enumerate(cells)}; L = 4 * n; corners = []
    for h in itertools.product(range(L), repeat=3):                           # points in quarters of a cube: (2,1,0) and its kin
        if sorted(q % 4 for q in h) in ([0, 1, 2], [0, 2, 3]) or sorted(q % 4 for q in h) == [0, 1, 2]:
            h = np.array(h); q = [(np.sum(d**2), tuple(((h + d) // 2) % (2*n)), (h + d) // 2) for d in itertools.product(range(-3, 4), repeat=3) for d in [np.array(d)] if np.all((h + d) % 2 == 0) and len(set(((h + d) // 2) % 2)) == 1]
            q.sort(key=lambda t: t[0]); corners.append([(key[t[1]], t[2]) for t in q[:4]]); assert q[3][0] == q[0][0] < q[4][0]
    return cells, corners
cells, corners = kelvin(3); seams = {}
for c in corners:
    for t in itertools.combinations(c, 3): seams.setdefault(frozenset(i for i, _ in t), []).append(t)
print(f"   Kelvin's foam, {len(cells)} voxels: {len(corners)/len(cells):.0f} corners and {len(seams)/len(cells):.0f} seams a voxel")
res = {}
for k in itertools.product(range(3), repeat=3):                               # orders in which a step along x, y, z of a whole cube and to the middle adds a multiple of 120 degrees
    for mid in range(3):
        if any((2 * mid - sum(k)) % 3 for _ in [0]): continue
        ph = [int((k[0]*(c[0]//2) + k[1]*(c[1]//2) + k[2]*(c[2]//2) + mid*(c[0] % 2)) % 3) for c in cells]
        res[(k, mid)] = np.mean([bal([ph[i] for i in s]) for s in seams])
print("   voxels with 0, 120, 240 degrees in all regular orders of three: balanced seams " + ", ".join(f"{v:.3f} ({sum(np.isclose(q, v) for q in res.values())} orders)" for v in sorted(set(np.round(list(res.values()), 6)))))
def wall(p, q):
    """window between two voxels: square ones get 0, six-sided ones 1 or 2 in turn (a checkerboard of their middles)"""
    d = np.abs(p - q); m = p + q                                              # middle, in quarters of a cube
    return (0, 'square') if sorted(d) == [0, 0, 2] else (1 + int(((m - 1) // 2).sum() % 2), 'six')
cells, corners = kelvin(2); good = tot = 0; cnt = {}
for c in corners:
    for t in itertools.combinations(c, 3):
        w = [wall(t[i][1], t[j][1]) for i, j in ((0, 1), (1, 2), (0, 2))]; good += bal([q[0] for q in w]); tot += 1
print(f"2. walls of Kelvin's foam, squares 0, six-sided windows 120 and 240 in turn: balanced seams {good} of {tot}")
S, X = 1/6, 3*np.sqrt(3)/2/6; r = 1/np.sqrt(6)
S, X = r*r, 3*np.sqrt(3)/2*r*r                                                # window areas in s^2, edge 1/sqrt 6 s
print(f"   sum over the walls of a voxel: by seams {3*4*1 + 4*6*(-.5):+.0f}; by area {3*S - 4*X/2:+.3f} of {3*S + 4*X:.3f} s^2 ({abs(3*S-2*X)/(3*S+4*X)*100:.0f} per cent left over)")
print("   preference square-to-six against six-to-six 1.0, 1.1, 1.5: sum at a seam " + ", ".join(f"{1 - q:+.1f}" for q in (1., 1.1, 1.5)))
print("   round a window with n sides the walls that touch it take the other two phases in turn, so n has to be even")

# ------------------------------------------------ squares facing x, y, z: preference J for opposite ones that share a corner, K inside each voxel
n = 2; sq = {}; ax = {}
for h in itertools.product(range(2 * n), repeat=3):                          # square windows sit at halves of a cube that are neither corner nor middle
    o = [q % 2 for q in h]
    if sum(o) in (1, 2): sq[h] = len(sq); ax[h] = o.index(1) if sum(o) == 1 else o.index(0)
E1, E2 = set(), []
for h, i in sq.items():
    for j in range(3):
        if j != ax[h]:
            for s in (1, -1): q = list(h); q[j] = (q[j] + s) % (2 * n); E1.add(frozenset((i, sq[tuple(q)]))) 
for c in itertools.product(range(2 * n), repeat=3):
    if len({q % 2 for q in c}) == 1:
        w = [[sq[tuple((np.array(c) + s * np.eye(3, dtype=int)[i]) % (2 * n))] for s in (1, -1)] for i in range(3)]
        E2 += [(p, q) for i, j in ((0, 1), (1, 2), (0, 2)) for p in w[i] for q in w[j]]
E1 = np.array([sorted(e) for e in E1]); E2 = np.array(E2); vox = 2 * n**3; axis = np.array([ax[h] for h in sq]); odd = np.array([sum(q % 2 for q in h) == 1 for h in sq])
def en(p, K): return (np.cos(p[E1[:, 0]] - p[E1[:, 1]]).sum() + K * np.cos(p[E2[:, 0]] - p[E2[:, 1]]).sum() / 4) / vox
def grad(p, K):
    g = np.zeros_like(p)
    for E, f in ((E1, 1.), (E2, K / 4)): s = -f * np.sin(p[E[:, 0]] - p[E[:, 1]]); np.add.at(g, E[:, 0], s); np.add.at(g, E[:, 1], -s)
    return g / vox
print(f"3. squares: {len(sq)} on {vox} voxels, {len(E1)/vox:.0f} corners a voxel; energies in the preference J at a corner, K for a push between the three axes inside a voxel")
for K in (0, .5, .8, 1.2, 2):
    low = min(minimize(en, rng.uniform(0, 6.3, len(sq)), args=(K,), jac=grad, method='L-BFGS-B', options=dict(maxiter=3000)).fun for _ in range(60))
    print(f"   K = {K}: plus and minus voxels {en(np.pi*odd, K):+.3f}, 0/120/240 on x, y, z {en(axis*2*np.pi/3, K):+.3f}, lowest of 60 searches {low:+.3f}")

# ------------------------------------------------ the wave in which all phases turn together
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'afm')]
import contextlib, io
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'afm', 'second_order.py')).read().split("N = {'K1'")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src.replace('os.path.abspath(__file__)', "os.path.abspath('../afm/second_order.py')"))
from ties import pattern, a
print("4. stiffness against slowly turning phases, from the filled waves (two windings), and the grip on the electron")
for kind, x in (('smooth', .067), ('windows .2 .1', .071)):
    W, _ = pattern(kind); f = np.fft.fftfreq(48, 1/48) * 2 * np.pi / a; G = np.stack(np.meshgrid(f, f, f, indexing='ij'), -1).reshape(-1, 3); P = np.abs(W.ravel())**2; ok = P > 1e-14; G, P = G[ok], P[ok]; out = []
    for cut in (15, 25, 60):
        D = lambda q: np.interp(q / cut, T, Y) * cut**2; k = .3; e = np.mean([(P * (D(np.linalg.norm(G + k*np.array(d), axis=1)) - D(np.linalg.norm(G, axis=1)))).sum() for d in np.vstack([np.eye(3), -np.eye(3)])]); f1 = np.sqrt(max(2 * e / k**2, 0)); fa = np.sqrt(2) * f1 * x * 5.64e12
        out.append(f"cut {cut}: f = {np.sqrt(2)*f1:.3f} of the swing = {fa:.1e} GeV, grip {3*.511e-3/fa:.0e}")
    print(f"   {kind}, swing {x}: " + "; ".join(out))
print(f"   voxels' own stiffness as large as the swing: grip {3*.511e-3/(.067*5.64e12):.0e}; red giants allow 1.3e-13 to 1.6e-13")
