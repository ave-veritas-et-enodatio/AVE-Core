"""Q1693, Q1694, Q1696, Q1697: walls that act once a beat.  Halves in a row, tied by x w(r, t) in the sum (time counts as a fourth direction).
Cube edge a = 1 and beat a/c = 1.  Corner voxels beat at whole beats, middle voxels at half beats; the square window that faces i acts midway between the beats of its two voxels.
Wave numbers 2 pi h with h four whole numbers of even sum.  Waves with h = 0 are kept, all others are taken out exactly."""
import sys, time
import numpy as np
from scipy.linalg import lu_factor, lu_solve
om = np.exp(2j*np.pi/3); sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); one = np.eye(2)
v = 174.1; m = dict(electron=.51099895e-3, muon=.1056583755, tau=1.77686)

def waves(top):
    r = np.arange(-int(top**.5), int(top**.5) + 1); H = np.stack(np.meshgrid(r, r, r, r, indexing='ij'), -1).reshape(-1, 4); s = (H**2).sum(1); H = H[(s <= top) & (H.sum(1) % 2 == 0)]
    return H[np.argsort((H**2).sum(1), kind='stable')]

def tie(H, shape):
    """coefficients w_h.  shape 'smooth' (24 shortest waves) with the part that changes with time times 1 + eps, or (inside the window, across it, duration): widths of a bump on every window"""
    H = np.asarray(H); x, y, z, t = (H[..., i] for i in range(4)); sg = lambda q: 1 - 2*(q % 2)
    ph = sg(x + t) + om*sg(y + t) + om**2*sg(z + t)
    if isinstance(shape, tuple) and shape[0] == 'smooth':
        s2 = (H**2).sum(-1); return np.where((s2 == 2) & (np.abs(H).max(-1) == 1), ph/8/np.sqrt(1.5)*np.where(t == 0, 1., 1 + shape[1]), 0)
    b, c, d = shape; k2 = (2*np.pi)**2; f = lambda q: np.exp(-k2/2*(b*b*(x*x + y*y + z*z - q*q) + c*c*q*q + d*d*t*t)); return sg(x + t)*f(x) + om*sg(y + t)*f(y) + om**2*sg(z + t)*f(z)

def rms(shape, top=24):
    r = np.arange(-top, top + 1); s = 0.
    if isinstance(shape, tuple) and shape[0] == 'smooth': return 1.
    for h in r:
        G = np.stack(np.meshgrid(r[np.abs(r) <= 12], r[np.abs(r) <= 12], r[np.abs(r) <= 12], [h], indexing='ij'), -1).reshape(-1, 4); G = G[G.sum(1) % 2 == 0]; s += (np.abs(tie(G, shape))**2).sum()
    return np.sqrt(s)

def row(H, shape, halves, x, n0=None):
    """E: tie left between the kept halves; A: load on the beat (1 + ...); B: load on the crossing along x, y, z"""
    n = len(H); n0 = rms(shape) if n0 is None else n0; T = tie(H[:, None] - H[None], shape)/n0*x; T[np.abs(T) < 1e-18] = 0; G = 2*np.pi*H; N = 2*n*halves; M = np.zeros((N, N), complex); at = lambda j: slice(2*n*j, 2*n*(j+1)); k = np.arange(n)
    s = lambda j: 1 if j % 2 == 0 else -1; T2 = np.kron(T, one); Td = np.kron(tie(H[None] - H[:, None], shape).conj()/n0*x, one)
    for j in range(halves):
        g = 1j*G[:, 3, None, None]*one + s(j)*np.einsum('gi,iab->gab', G[:, :3], sig); B = np.zeros((2*n, 2*n), complex)
        for p in range(2):
            for q in range(2): B[2*k+p, 2*k+q] = g[:, p, q]
        M[at(j), at(j)] = B
        if j + 1 < halves: M[at(j), at(j+1)] = T2; M[at(j+1), at(j)] = Td
    keep = np.array([2*n*j + p for j in range(halves) for p in range(2)]); rest = np.setdiff1d(np.arange(N), keep); lu = lu_factor(M[np.ix_(rest, rest)], overwrite_a=True); R = lu_solve(lu, M[np.ix_(rest, keep)]); L = lu_solve(lu, M[np.ix_(keep, rest)].T, trans=1)
    FR = np.zeros((N, len(keep)), complex); FL = FR.copy(); FR[keep, np.arange(len(keep))] = 1; FL[keep, np.arange(len(keep))] = 1; FR[rest] = -R; FL[rest] = -L; C = FL.T
    A = C @ FR; Bi = [np.concatenate([C[:, at(j)] @ (np.kron(np.eye(n), s(j)*sig[i])) for j in range(halves)], 1) @ FR for i in range(3)]
    return M[np.ix_(keep, keep)] - M[np.ix_(keep, rest)] @ R, A, Bi

def tie_between(E, A, i, j):
    nn = lambda q: np.sqrt(abs(A[2*q-2, 2*q-2])); return np.linalg.norm(E[2*(i-1):2*i, 2*(j-1):2*j], 2)/nn(i)/nn(j)

def speed(A, B, j, n=(0, 0, 1)):
    n = np.array(n)/np.linalg.norm(n); P = sum(c*b for c, b in zip(n, B))[2*j:2*j+2, 2*j:2*j+2]; D = np.linalg.solve(A[2*j:2*j+2, 2*j:2*j+2], P); return np.max(np.abs(np.linalg.eigvals(D)))

def second(shape, top=24):
    """slow-down over x^2 for small swings, from sums over the pattern: load on the beat minus load on the crossing"""
    if isinstance(shape, tuple) and shape[0] == 'smooth': H = waves(2)[1:]
    else: H = waves(top)[1:]
    w = np.abs(tie(H, shape))**2/rms(shape)**2; q = 2*np.pi*H; q2 = (q**2).sum(1); return (w/q2*(1 - 2*q[:, 3]**2/q2)).sum(), (w/q2*(1 - 2*(q[:, :3]**2).sum(1)/3/q2)).sum()

if __name__ == '__main__':
    t = time.time(); H = waves(10); print(f"{len(H)} waves (shells: " + ", ".join(f"{(( H**2).sum(1) == s).sum()}" for s in (2, 4, 6, 8, 10)) + ")"); smooth = ('smooth', 0.)
    lb, lc = second(smooth); print(f"smoothest pattern, small swings: load on the beat {lb:.6f} x^2, on the crossing {lc:.6f} x^2; at rest only: {second(('smooth', -1.))[0]:.6f} and {second(('smooth', -1.))[1]:.6f}")
    print("\n1. which ties cancel, how big the third is, how fast each half runs (four halves in a row)")
    for name, sh in (('smoothest', smooth), ('round, width .15', (.15, .15, .15)), ('round, width .1', (.1, .1, .1))):
        n0 = rms(sh)
        for x in (.05, .1, .4, 1., 1.6):
            E, A, B = row(H, sh, 4, x, n0); dirs = ((0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 2, 3)); u = np.array([[speed(A, B, j, d) for j in range(4)] for d in dirs])
            print(f"   {name}, swing {x}: one crossing {max(tie_between(E, A, 1, 2), tie_between(E, A, 2, 3)):.0e}, two {tie_between(E, A, 1, 3):.0e}, three / x^3 = {tie_between(E, A, 1, 4)/x**3:.5f}; load on the beat {abs(A[0, 0])-1:+.6f}; speed off by at most {np.abs(u - 1).max():.0e}   [{time.time()-t:.0f} s]", flush=True)
    print("\n2. swings that the three weights ask for, smoothest pattern, C = 0.01034: " + ", ".join(f"{k} {(M/v/.010341)**(1/3):.4f} ({20*np.log10((M/v/.010341)**(1/3)):.1f} dB)" for k, M in m.items()))
    print("\n3. the part that changes with time off by a share eps (two halves, smoothest)"); H8 = waves(8)
    for eps in (-1., -.3, -.1, -.01, .01, .1):
        r = []
        for x in (.1, 1.): E, A, B = row(H8, ('smooth', eps), 2, x, 1.); r.append((1 - speed(A, B, 0))/x**2)
        print(f"   eps = {eps:+.2f}: slower by {r[0]:+.6f} x^2 (swing 0.1), {r[1]:+.6f} x^2 (swing 1); over eps {r[0]/eps:+.5f}")
    print("   allowed: " + ", ".join(f"{k} eps under {l/(.008443*(M/v/.010341)**(2/3)):.1e}" for (k, M), l in zip(m.items(), (1e-19, 1e-11, 1e-8))))
