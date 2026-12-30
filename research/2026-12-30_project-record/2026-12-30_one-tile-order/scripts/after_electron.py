"""A light half (a two-part wave, half of an electron) on orders whose links differ. After the independent check, 2026-12-30.
Checked by the audit thread, 19:44 UTC, with programs of its own up to 32 cubes wide: it holds if a contact and its mirror contact are equally strong. If they aren't, the two halves rest
0.0002 to 0.0025 of a step above and below the middle at any size, and one more setting has to cancel it, to 16 digits or more at 1e-31 m.
Lumped, lossless, no noise, long waves, only resonances: no step in time.

A  the wall law: a step from part a to part b goes as the wall's area times (spin along the line to b), each part weighted by its room. Is the
   half's top speed light's, on any points? (Light's pace is 1 under the same law.) With all steps equally strong for comparison.
B  the one-shape order with steps that feel the shape (each of the 42 sides has its own strength, between a half and two): does a plain half stay without weight?
C  the same with a stack of stages behind each place (a wall in a fourth direction holds one hand at each end): weight left against the depth of the
   stack, and the top speed by direction. Compare plain cubes, and light on the same draw."""
import sys, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from twin import *
from chair_light import labels, SIDES
from chair import ROT
from after_hand import tie, P as swap, SW
SWAP = swap(SW['x<->y'])
def half(net, k, box, room, alike=False):
    """energies and patterns of a light half at wave vector k"""
    d = np.linalg.norm(net.vec, axis=1); A = net.C * d; n = net.vec / d[:, None]
    if alike: A = np.where(A > 1e-6 * A.max(), 1.0, 0.0)
    H = np.zeros((2 * net.n, 2 * net.n), complex); ph = np.exp(1j * (net.shift * box) @ k)
    h = -0.5j * A[:, None, None] * np.einsum('li,iab->lab', n, SX) / np.sqrt(room[net.tail] * room[net.head])[:, None, None]
    for l in range(len(d)):
        a, b = net.tail[l], net.head[l]; H[2*a:2*a+2, 2*b:2*b+2] += h[l] * ph[l]; H[2*b:2*b+2, 2*a:2*a+2] += h[l].conj().T * ph[l].conj()
    return np.linalg.eigh(H)
def speeds(net, name, q=1e-3, nd=9, alike=False):
    b = Bench(net); room = rooms(net); U = dirs(nd, 3); v = []; ov = []
    c = np.sqrt(room / room.sum()); C0 = np.zeros((2 * net.n, 2)); C0[0::2, 0] = c; C0[1::2, 1] = c                     # the even wave
    x = b.x
    for u in U:
        k = u * q / b.box.max(); e, V = half(net, k, b.box, room, alike); ph = np.repeat(np.exp(1j * x @ k), 2)[:, None]
        for sg in (1, -1):
            w = (np.abs((np.exp(0) * C0).conj().T @ V)**2).sum(0); up = np.where(sg * e > 0)[0]; j = up[np.argmax(w[up])]; v.append(abs(e[j]) / np.linalg.norm(k)); ov.append(w[j])
    v = np.array(v); print(f'  {name:46s} parts {net.n:4d}   top speed over light\'s pace: {v.mean():.9f}, from {v.min():.9f} to {v.max():.9f}   (share of the even wave at least {min(ov):.3f})', flush=True); return v
if __name__ == '__main__' and 'A' in sys.argv[1]:
    print("A. A light half by the wall law. Light's pace is 1 under the same law")
    speeds(N.cubes(), 'cubes'); speeds(crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'), "Kelvin's cells")
    X, w, box, S = approximant(((1, 1),) * 3); speeds(from_points(X, box[0], 'x'), 'icosahedral, two bricks 1/1')
    X, w, box, S = approximant(((2, 1),) * 3); speeds(from_points(X, box[0], 'x'), 'icosahedral, two bricks 2/1')
    r = np.random.default_rng(11); P = r.random((24, 3)); speeds(from_points(P, 1.0, 'x'), '24 points at random'); P2 = r.random((48, 3)); speeds(from_points(P2, 1.0, 'x'), '48 points at random')
    P3 = np.concatenate([r.random((20, 3)) * [1, 1, .33], r.random((10, 3))]); speeds(from_points(P3, 1.0, 'x'), '30 points, most of them in a third of the box')
    print('   with all steps equally strong instead:'); speeds(from_points(P, 1.0, 'x'), '24 points at random', alike=True)
# ---------------------------------------------------------------- the one-shape order, steps that feel the shape
def order(m, seed, tied=False):
    """places, neighbors and step strengths on a block 2^m cubes wide. seed 0 gives equal steps (cubes). tied: a contact and its mirror contact are equally strong"""
    r = np.random.default_rng(seed + 100); turn, place, _ = labels(m, seed_cell=int(r.integers(7)), seed_turn=int(r.integers(24))); n = turn.shape[0]; X = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1).reshape(-1, 3); idx = np.arange(n**3).reshape(n, n, n); e = np.eye(3, dtype=int)
    a = np.ones((7, 6)) if not seed else 2.0**np.random.default_rng(seed).uniform(-1, 1, (7, 6)); a = tie(a, np.ones((7, 12)), SWAP)[0] if tied else a; side = np.array([[int(np.nonzero((SIDES == G.T @ s).all(1))[0][0]) for s in SIDES] for G in ROT]); tr, pl = turn.ravel(), place.ravel()
    out = []
    for d in range(3):
        Y = X + e[d]; j = idx[tuple((Y % n).T)]; x, y = a[pl, side[tr, 2 * d]], a[pl[j], side[tr[j], 2 * d + 1]]; out.append((j, (Y // n) @ np.eye(3) * n, 2 * x * y / (x + y)))
    return n, X, out
def plain(m, seed, k, tied=False):
    """the plain half on that block, as a sparse table"""
    n, X, links = order(m, seed, tied); N3 = n**3; H = 0
    for d, (j, wrap, t) in enumerate(links): S = sp.csr_matrix((t * np.exp(1j * wrap @ k), (np.arange(N3), j)), shape=(N3, N3)); H = H + sp.kron(-0.5j * S, SX[d]) + sp.kron(0.5j * S.conj().T, SX[d])
    return H, np.mean([t.mean() for _, _, t in links])
G5 = np.kron(np.array([[1, 0], [0, -1]]), np.eye(2)); G0 = np.kron(np.array([[0, 1], [1, 0]]), np.eye(2)); GD = [np.kron(np.array([[1, 0], [0, -1]]), s) for s in SX]       # each hand (G5 = 1 or -1) runs by the spin along its way, one with it and one against it; G0 swaps the hands
for _a in range(3): assert np.allclose(G0 @ GD[_a] + GD[_a] @ G0, 0) and np.allclose(G5 @ GD[_a] - GD[_a] @ G5, 0)
def stack(m, seed, k, depth, M=1.0, r=1.0, tied=False):
    """a stack of `depth` stages behind each place: H = G0 [step along the links + pair price - M, and one-way steps between the stages], open at both ends"""
    n, X, links = order(m, seed, tied); N3 = n**3; I3 = sp.identity(N3, format='csr'); I4 = np.eye(4); D = sp.csr_matrix((4 * N3, 4 * N3), dtype=complex)
    for d, (j, wrap, t) in enumerate(links):
        S = sp.csr_matrix((t * np.exp(1j * wrap @ k), (np.arange(N3), j)), shape=(N3, N3))
        loc = sp.diags(np.asarray(S.multiply(S.conj()).sqrt().sum(1)).ravel() + np.asarray(S.multiply(S.conj()).sqrt().sum(0)).ravel())
        D = D + sp.kron(0.5 * (S - S.conj().T), G0 @ (-1j * GD[d])) + r * 0.5 * sp.kron(loc - S - S.conj().T, I4)
    D = D + sp.kron((1 - M) * I3, I4); up = sp.diags([np.ones(depth - 1)], [1]); Pm, Pp = (I4 - G5) / 2, (I4 + G5) / 2
    H = sp.kron(sp.identity(depth), sp.kron(I3, G0) @ D) - sp.kron(up, sp.kron(I3, G0 @ Pm)) - sp.kron(up.T, sp.kron(I3, G0 @ Pp))
    H = sp.csc_matrix(H); assert abs(H - H.conj().T).max() < 1e-12; return H
def low(H, want=4):
    if H.shape[0] <= 1500: e = np.linalg.eigvalsh(H.toarray()); return np.sort(np.abs(e))[:want]
    e = sl.eigsh(H.tocsc() - 1.3e-9 * sp.identity(H.shape[0], format='csc'), k=want, sigma=0, which='LM', return_eigenvectors=False, tol=1e-10); return np.sort(np.abs(e))
if __name__ == '__main__' and 'B' in sys.argv[1]:
    print('B. The plain half on the one-shape order: the lowest 16 states at rest, over the mean step (all 16 are nought on cubes: eight halves, two parts each)')
    for m in (2, 3):
        for sd in (0, 1, 2, 3):
            H, t = plain(m, sd, np.zeros(3)); e = np.sort(np.abs(np.linalg.eigvalsh(H.toarray()))); print(f'   {2**m} cubes wide, ' + ('equal steps ' if not sd else f'draw {sd}      '), np.round(e[:16] / t, 4), '  next', round(e[16] / t, 3), flush=True)
def ends(H, q=0.0):
    """the four states nearest to nought: two at each end of the stack, one hand at each end. Their mean is the pace times q (or the weight at rest), half their spread is how far the two hands' levels lie apart from the middle"""
    e = low(H, 4); return e.mean(), (e[2:].mean() - e[:2].mean()) / 2
KIND = lambda sd, tied: 'equal steps              ' if not sd else f'draw {sd}, ' + ('mirror contacts alike' if tied else 'mirror contacts differ')
if __name__ == '__main__' and 'C' in sys.argv[1]:
    print("C. A stack of stages behind each place, half of a wave kept from stage to stage (6 dB). What is left at rest, in steps, against the depth")
    m = int(sys.argv[2]); depths = [int(x) for x in sys.argv[3].split(',')]
    for sd in [int(x) for x in sys.argv[4].split(',')]:
        for tied in ((False, True) if sd else (False,)):
            t0 = time.time(); w = [low(stack(m, sd, np.zeros(3), dp, M=0.5, tied=tied))[0] for dp in depths]; keep = [(w[i + 1] / w[i])**(1 / (depths[i + 1] - depths[i])) for i in range(len(w) - 1)]
            print(f'   {2**m} cubes wide, {KIND(sd, tied):33s} left', ' '.join(f'{dp}: {x:.3e}' for dp, x in zip(depths, w)), '  kept for each stage', np.round(keep, 4), f'  [{time.time() - t0:.0f} s]', flush=True)
if __name__ == '__main__' and 'D' in sys.argv[1]:
    print("D. The top speed of the light state on the stack, by direction, in steps, and how far the levels of its two hands lie from the middle")
    m = int(sys.argv[2]); dp = int(sys.argv[3]); M = float(sys.argv[5]); U = np.concatenate([[(1, 0, 0), (0, 1, 0), (0, 0, 1)], dirs(int(sys.argv[6]), 3)])
    for sd in [int(x) for x in sys.argv[4].split(',')]:
        for tied in ((False, True) if sd else (False,)):
            t0 = time.time(); q = 0.4 / 2**m; v, lv = map(np.array, zip(*[ends(stack(m, sd, u * q, dp, M=M, tied=tied)) for u in U])); v = v / q
            print(f'   {2**m} cubes wide, {KIND(sd, tied):33s} {dp} stages: top speed {v.mean():.6f}, uneven by {(v.max() - v.min()) / v.mean():.2e}, levels apart {lv.mean():.2e}   axes', np.round(v[:3], 5), f'  [{time.time() - t0:.0f} s]', flush=True)
# ---------------------------------------------------------------- a stack without end, in closed form (the overlap rule): H = G0 + sign of [step along the links + G0 x (pair price - M)]
def endless(m, seed, k, M=1.0, tied=False):
    n, X, links = order(m, seed, tied); N3 = n**3; W = sp.csr_matrix((4 * N3, 4 * N3), dtype=complex)
    for d, (j, wrap, t) in enumerate(links):
        S = sp.csr_matrix((t * np.exp(1j * wrap @ k), (np.arange(N3), j)), shape=(N3, N3)); T = sp.csr_matrix((t, (np.arange(N3), j)), shape=(N3, N3)); loc = sp.diags(np.asarray(T.sum(1)).ravel() + np.asarray(T.sum(0)).ravel())
        W = W + sp.kron(-0.5j * (S - S.conj().T), GD[d]) + 0.5 * sp.kron(loc - S - S.conj().T, G0)
    W = (W - M * sp.kron(sp.identity(N3), G0)).toarray(); e, U = np.linalg.eigh(W); gap = np.abs(e).min(); H = (U * np.sign(e)) @ U.conj().T
    return H + np.kron(np.eye(N3), G0), gap
def speed_table(m, seed, tied, M=1.0, dk=1e-4):
    """the four light states at rest, how far the levels of the two hands lie from the middle, and the top speed squared as a 3 by 3 table"""
    H0, gap = endless(m, seed, np.zeros(3), M, tied); e, U = np.linalg.eigh(H0); i = np.argsort(np.abs(e))[:4]; P = U[:, i]; V = []
    for a in range(3): H1, _ = endless(m, seed, np.eye(3)[a] * dk, M, tied); V.append(P.conj().T @ (H1 - H0) @ P / dk)
    g = np.array([[np.trace(V[a] @ V[b]).real / 4 for b in range(3)] for a in range(3)]); return np.abs(e[i]).mean(), np.abs(e[np.argsort(np.abs(e))[4]]), g, gap
if __name__ == '__main__' and 'E' in sys.argv[1]:
    print('E. An endless stack. Top speed of the light halves in steps (1 with equal steps), how uneven by direction, and how far the two hands lie from the middle level at rest')
    for m in [int(x) for x in sys.argv[2].split(',')]:
        for sd in [int(x) for x in sys.argv[3].split(',')]:
            for tied in ((False, True) if sd and len(sys.argv) < 5 else (len(sys.argv) > 4,)):
                t0 = time.time(); lv, nxt, g, gap = speed_table(m, sd, tied); c = np.sqrt(np.linalg.eigvalsh(g)); print(f'   {2**m} cubes wide, {KIND(sd, tied):33s} top speed {c.mean():.6f}, uneven by {(c.max() - c.min()) / c.mean():.2e}, levels {lv:.2e} (next state {nxt:.3f}, room for the light state {gap:.3f})  [{time.time() - t0:.0f} s]', flush=True)
# ---------------------------------------------------------------- the wall law with a stack: one even stuff filling all the room, on any points
def endless_walls(net, k, M=1.0):
    box = N._cell(net); room = rooms(net); d = np.linalg.norm(net.vec, axis=1); A = net.C * d; n = net.vec / d[:, None]; ph = np.exp(1j * (net.shift * box) @ k); w = 1 / np.sqrt(room[net.tail] * room[net.head]); s = (net.volume / net.n)**(1/3)
    W = np.zeros((4 * net.n, 4 * net.n), complex)
    for l in range(len(d)):
        a, b = net.tail[l], net.head[l]; h = (-0.5j * A[l] * sum(n[l, i] * GD[i] for i in range(3)) - 0.5 * A[l] * G0) * w[l] * ph[l]; W[4*a:4*a+4, 4*b:4*b+4] += h; W[4*b:4*b+4, 4*a:4*a+4] += h.conj().T
        W[4*a:4*a+4, 4*a:4*a+4] += 0.5 * A[l] / room[a] * G0; W[4*b:4*b+4, 4*b:4*b+4] += 0.5 * A[l] / room[b] * G0
    W = W * s - M * np.kron(np.eye(net.n), G0); e, U = np.linalg.eigh(W); return (U * np.sign(e)) @ U.conj().T + np.kron(np.eye(net.n), G0), np.abs(e).min(), s
def wall_table(net, M=1.0, dk=1e-4):
    H0, gap, s = endless_walls(net, np.zeros(3), M); e, U = np.linalg.eigh(H0); o = np.argsort(np.abs(e)); P = U[:, o[:4]]; V = [P.conj().T @ (endless_walls(net, np.eye(3)[a] * dk, M)[0] - H0) @ P / dk / s for a in range(3)]
    g = np.array([[np.trace(V[a] @ V[b]).real / 4 for b in range(3)] for a in range(3)]); return np.abs(e[o[3]]), np.abs(e[o[4]]) if len(e) > 4 else np.inf, np.sqrt(np.linalg.eigvalsh(g)), gap
if __name__ == '__main__' and 'F' in sys.argv[1]:
    print("F. One even stuff filling all the room, and an endless stack. The four states nearest to nought at rest (one electron: two hands, two turns), the next one, and the top speed along its slowest and fastest axis")
    r = np.random.default_rng(11); P = r.random((24, 3)); P2 = r.random((48, 3)); P3 = np.concatenate([r.random((20, 3)) * [1, 1, .33], r.random((10, 3))]); L = [('cubes', N.cubes()), ("Kelvin's cells", crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'))]
    for q in ((1, 1), (2, 1)): X, w, box, S = approximant((q,) * 3); L.append((f'icosahedral, two bricks {q[0]}/{q[1]}', from_points(X, box[0], 'x')))
    L += [('24 points at random', from_points(P, 1.0, 'x')), ('48 points at random', from_points(P2, 1.0, 'x')), ('30, most in a third of the box', from_points(P3, 1.0, 'x'))]
    for nm, net in L:
        for M in (0.6, 1.0, 1.4): a, b, c, gap = wall_table(net, M); print(f'   {nm:32s} M {M}: at rest {a:.1e}, next {b:.3f}, top speed {c.min():.6f} to {c.max():.6f} (room {gap:.3f})', flush=True)
if __name__ == '__main__' and 'G' in sys.argv[1]:
    print('G. Is what a plain half gets at rest really a weight, or does a wave without beat only move elsewhere? The smallest beat over all wave vectors, in steps')
    from scipy.optimize import minimize
    m = int(sys.argv[2]); n = 2**m; r = np.random.default_rng(4)
    for sd in (1, 2, 3):
        for tied in (False, True):
            f = lambda k: np.abs(np.linalg.eigvalsh(plain(m, sd, k, tied)[0].toarray())).min(); g = (np.arange(6) + .5) / 6 * np.pi / n; g = np.concatenate([-g[::-1], g]); K = [np.array([a, b, c]) for a in g for b in g for c in g if c > 0] if m == 2 else [r.uniform(-np.pi / n, np.pi / n, 3) for _ in range(60)]
            v = [(f(k), tuple(k)) for k in K] + [(f(np.zeros(3)), (0., 0., 0.))]; v.sort(); b = min(minimize(f, np.array(k), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-10, maxiter=400)).fun for _, k in v[:6]); print(f'   {n} cubes wide, {KIND(sd, tied):33s} at rest {f(np.zeros(3)):.4f}, smallest anywhere {b:.2e}', flush=True)
