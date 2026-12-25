"""Q1689 to Q1691: patterns at rest.  Where the 111 dB come from, the wrong-hand share of the light halves, what the weak label grips, and the slow-down against the share.
Lengths in s (the distance between the voxels on both sides of a six-sided window), levels in beats hbar v / s.  Uses ../neutral/ties.py for the patterns."""
import sys, time
import numpy as np
from scipy.linalg import lu_factor, lu_solve
sys.path.insert(0, '../neutral')
from ties import pattern, waves, a, om, sig
v = 174.1; m = dict(electron=.51099895e-3, muon=.1056583755, tau=1.77686); dB = lambda r: 20*np.log10(r)
kinds = ('smooth', 'inside voxels', 'windows .2 .2', 'windows .2 .1', 'windows .15 .05', 'windows .1 .1')

def dressed(W, H, halves, x, middle=None):
    """the light halves with their detours (columns of F), the tie that is left between them, their norms.  `middle`: strength of the second crossing, if not x"""
    n = len(H); T = W[tuple(np.moveaxis(H[:, None] - H[None], -1, 0))]; T = np.where(np.abs(T) < 1e-17, 0, T); G = H*2*np.pi/a; N = 2*n*halves; M = np.zeros((N, N), complex)
    at = lambda j: slice(2*n*j, 2*n*(j+1)); k = np.arange(n); g = np.einsum('gi,iab->gab', G, sig)
    for j in range(halves):
        B = np.zeros((2*n, 2*n), complex)
        for p in range(2):
            for q in range(2): B[2*k+p, 2*k+q] = g[:, p, q]*(1 if j % 2 == 0 else -1)
        M[at(j), at(j)] = B
        if j + 1 < halves: M[at(j), at(j+1)] = np.kron(T, np.eye(2))*(x if j != 1 or middle is None else middle); M[at(j+1), at(j)] = M[at(j), at(j+1)].conj().T
    keep = np.array([2*n*j + p for j in range(halves) for p in range(2)]); rest = np.setdiff1d(np.arange(N), keep); A = M[np.ix_(rest, keep)]; S = lu_solve(lu_factor(M[np.ix_(rest, rest)]), A)
    F = np.zeros((N, len(keep)), complex); F[keep, np.arange(len(keep))] = 1; F[rest] = -S
    return F, M[np.ix_(keep, keep)] - A.conj().T @ S

def read(F, n, halves, j):
    """shares of half j's wave on each half of the row, and its speed along x, y, z"""
    f = F[:, 2*j:2*j+2]; N = np.trace(f.conj().T @ f).real; at = lambda i: slice(2*n*i, 2*n*(i+1)); share = np.array([np.linalg.norm(f[at(i)])**2/N for i in range(halves)]); u = []
    for i in range(3):
        V = sum((1 if h % 2 == 0 else -1)*f[at(h)].conj().T @ np.kron(np.eye(n), sig[i]) @ f[at(h)] for h in range(halves)); u.append(np.trace(V @ sig[i]).real/N*(1 if j % 2 == 0 else -1))
    return share, np.array(u)

if __name__ == '__main__':
    t = time.time(); print("1. where the decibels come from (smoothest pattern; the electron's weight over 174 GeV is %.2f dB)" % dB(m['electron']/v)); q = np.sqrt(6)*np.pi
    for kind, C in zip(kinds, (.00975, .00701, .01049, .00814, .00706, .01014)):
        x = (m['electron']/v/C)**(1/3); print(f"   {kind}: swing {x:.4f} = {dB(x):.1f} dB, three times {3*dB(x):.1f}; geometry {dB(C):.1f}" + (f" = two in-between waves of {q:.2f} beats, {-dB(q):.1f} each, and the shape {dB(C*q*q):.1f}" if kind == 'smooth' else ''))
    H = waves(20); n = len(H); print(f"\n2. wrong-hand share P of the light left half, its slow-down, and their ratio; {n} waves")
    for kind in kinds:
        W, _ = pattern(kind); out = []
        for x in (.05, .1, .2, .4, .8, 1.2, 1.6):
            F, E = dressed(W, H, 2, x); s, u = read(F, n, 2, 0); out.append((x, s[1], 1 - u.mean(), np.ptp(u)))
        o = np.array(out); print(f"   {kind}: P/x^2 = " + ", ".join(f"{q:.5f}" for q in o[:, 1]/o[:, 0]**2) + "; slow-down over P = " + ", ".join(f"{q:.4f}" for q in o[:, 2]/o[:, 1]) + f"; directions differ by {o[:, 3].max():.0e}   [{time.time()-t:.0f} s]", flush=True)
    print("\n3. the three particles, on two windings, middle crossing as faint as nature's (174 GeV over a beat, 3.1e-11, times the swing)")
    for kind, C in (('smooth', .00975), ('windows .2 .1', .00814), ('windows .15 .05', .00706)):
        W, _ = pattern(kind)
        for name, M in m.items():
            x = (M/v/C)**(1/3); F, E = dressed(W, H, 4, x, middle=3.1e-11*x); s0, u0 = read(F, n, 4, 0); s3, u3 = read(F, n, 4, 3)
            print(f"   {kind}, {name}, swing {x:.3f}: left half on L1 R1 L2 R2 = " + ", ".join(f"{q:.2e}" for q in s0) + f"; wrong hand 1 in {1/s0[1]:.0f}; label felt by the left half 1 - {s0[2]+s0[3]:.0e}, by the right half {s3[0]+s3[1]:.0e}; slower by {1-u0.mean():.2e}")
    rng = np.random.default_rng(3); print("\n4. twenty random patterns with the three phases (any real f, turned about the body diagonal): slow-down over share, mean of the three axes, swing 0.1 / 1.0; slow-down at the electron's and at the tau's swing")
    n0 = 48; H = waves(12); n = len(H); lo = 9; hi = 0; un = []
    g = np.arange(n0)/n0; X = np.meshgrid(g, g, g, indexing='ij')
    for k in range(20):
        f = np.zeros((n0,)*3)
        for h in waves(6)[1:]:
            f = f + rng.normal()*np.cos(2*np.pi*sum(hi_*xi for hi_, xi in zip(h, X)) + rng.uniform(0, 2*np.pi))
        w = f + om*np.transpose(f, (2, 0, 1)) + om**2*np.transpose(f, (1, 2, 0)); W = np.fft.fftn(w)/w.size; W /= np.sqrt((np.abs(W)**2).sum()); r = []
        for x in (.067, .1, 1.):
            F, E = dressed(W, H, 2, x); s, u = read(F, n, 2, 0); r.append((s[1], 1 - u.mean()))
        r = np.array(r); q = r[:, 1]/r[:, 0]; lo = min(lo, q.min()); hi = max(hi, q[1]); un.append(r[2, 1]/r[0, 1])
    print(f"   smallest ratio {lo:.4f}, largest at swing 0.1 {hi:.4f} (two thirds is {2/3:.4f}); slow-down at swing 1 over that at 0.067: {min(un):.0f} to {max(un):.0f}   [{time.time()-t:.0f} s]")
