"""Q2301, Q2302: a wall that really switches, in real time.  H(t) = (+-) sigma.p + x w(r, t), w periodic.  In waves of the drive (harmonic n, rate r a beat) this is one hermitian matrix; nothing is stepped in time.
Cube edge 1, beat 1 (light crosses one cube edge)."""
import sys, time
import numpy as np
sys.path.insert(0, '../alike')
from beats import tie, waves, sig, om
one = np.eye(2); t0 = time.time()

def matrix(H, T, r):
    """one winding: left half H = -sigma.q, right half + sigma.q; T[h - h'] ties right to left"""
    n = len(H); q = 2*np.pi*H; k = np.arange(n); M = np.zeros((4*n, 4*n), complex)
    for j, s in enumerate((-1, 1)):
        g = r*q[:, 3, None, None]*one + s*np.einsum('gi,iab->gab', q[:, :3], sig)
        for a in range(2):
            for b in range(2): M[2*n*j + 2*k + a, 2*n*j + 2*k + b] = g[:, a, b]
    M[:2*n, 2*n:] = np.kron(T, one); M[2*n:, :2*n] = M[:2*n, 2*n:].conj().T; return M

def slow(M, n):
    """the two waves that hold most of the slow left half: level, wrong-hand share (mean over time), speed (mean of three axes), how much of the slow wave they hold"""
    e, V = np.linalg.eigh(M); w = (np.abs(V[[0, 1, 2*n, 2*n+1]])**2).sum(0); i = np.argsort(-w)[:4]; F = V[:, i]      # slow left and slow right half can lie at one level: take all four,
    c, R = np.linalg.eigh(F[:2].conj().T @ F[:2]); F = F @ R[:, 2:]; U, s, Vh = np.linalg.svd(F[:2]); F = F @ (U @ Vh).conj().T; w = np.concatenate([[c[2:].sum()], [0]]); i = np.arange(1) # then the two that hold the slow left half
    P = np.linalg.norm(F[2*n:])**2/2; u = []
    for j in range(3): S = np.kron(np.eye(n), sig[j]); u.append(np.trace(sig[j] @ (F[:2*n].conj().T @ S @ F[:2*n] - F[2*n:].conj().T @ S @ F[2*n:])).real/2)
    return e[:1], P, np.mean(u), w[0]/2

H = waves(8); n = len(H); D = H[:, None] - H[None]; W = tie(D, ('smooth', 0.))
print("1. the smoothest pattern with its changing part at r switches for each time light crosses a cube edge; swing 0.1 and 0.4")
G2 = 4*np.pi**2; rest = .5*(2/3)/2/G2
for r in (.5, .75, 1.25, 1.5, 2., 3., 5., 10.):
    f = rest + .5*(2/3 + 2*r*r)/(r*r - 1)**2/G2; out = []
    for x in (.1, .4): e, P, u, hold = slow(matrix(H, x*W, r), n); out.append(((1 - u)/x**2, (1 - u)/P, hold))
    print(f"   r = {r}: slower by {out[0][0]:.5f} x^2 and {out[1][0]:.5f} x^2 (formula {f:.5f}; at rest, steady part alone {rest:.5f}); slow-down over wrong-hand share {out[0][1]:.3f}, {out[1][1]:.3f}   [{time.time()-t0:.0f} s]", flush=True)
rng = np.random.default_rng(5); lo = 9; both = []
for k in range(20):
    H1 = waves(6); n1 = len(H1); D1 = H1[:, None] - H1[None]; r = rng.uniform(.2, 3.); amp = {}
    for h in waves(4)[1:]:
        c = rng.normal() + 1j*rng.normal(); q = tuple(h)
        for m in range(3): p = (q[(0 - m) % 3], q[(1 - m) % 3], q[(2 - m) % 3], q[3]); amp[p] = amp.get(p, 0) + om**m*c
    nn = np.sqrt(sum(abs(c)**2 for c in amp.values())); T = np.zeros((n1, n1), complex)
    for p, c in amp.items(): T[(D1 == np.array(p)).all(-1)] = c/nn
    e, P, u, hold = slow(matrix(H1, rng.uniform(.1, 1.)*T, r), n1); lo = min(lo, (1 - u)/P); both.append((1 - u)/P)
print(f"2. twenty random ties in space and time (three phases, random rate and swing): slow-down over wrong-hand share between {min(both):.4f} and {max(both):.3f}; two thirds is {2/3:.4f}   [{time.time()-t0:.0f} s]")
print("3. once a beat (r = 1): share of a slow left half that is still slow after t beats, from the levels of the drive")
H = waves(8); n = len(H)
for who, x in (('electron', .0657), ('muon', .389), ('tau', .996)):
    e, V = np.linalg.eigh(matrix(H, x*W, 1.)); slowrows = np.where((H[:, :3] == 0).all(1))[0]; ts = np.linspace(0, 1.6*np.pi/x, 1601); a = V[0].conj()
    amp = (V[np.concatenate([2*slowrows, 2*slowrows + 1])] * a) @ np.exp(-1j*np.outer(e, ts)); S = (np.abs(amp)**2).sum(0); i = np.argmin(S); print(f"   {who}, swing {x}: half gone after {ts[np.argmax(S < .5)]:.1f} beats, least left {S[i]:.3f} after {ts[i]:.1f} beats (by hand pi/x = {np.pi/x:.1f})   [{time.time()-t0:.0f} s]", flush=True)
