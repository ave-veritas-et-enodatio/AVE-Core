"""Q2303, Q2304: a world in which nothing happens between beats.  Known local rule for a half on the voxels of Kelvin's foam (body-centered net; Bialynicki-Birula 1994):
in every half beat it passes one of the eight six-sided windows, U = exp(-+ i sx kx) exp(-+ i sy ky) exp(-+ i sz kz), k = wave number times half a cube edge.  Corner and middle voxels are visited in turns.
After each step the tie acts once at the voxel: exp(-i theta (w right-to-left + back)).  Phases run on by 120 degrees from a voxel to the next along the body diagonal: w = sum over x, y, z of exp(i 4 pi r_j / 3) / sqrt 3."""
import itertools, sys
import numpy as np
from scipy.linalg import logm, schur
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); one = np.eye(2)
rot = lambda j, a: np.cos(a)*one + 1j*np.sin(a)*sig[j]
N = list(itertools.product(range(3), repeat=3)); at = {q: i for i, q in enumerate(N)}; Q = 2*np.pi/3*np.array(N)

def tie_matrix(kind='running'):
    """running: sum over x, y, z of exp(i 4 pi r_j/3)/sqrt 3.  standing: sum of (1, w, w^2)_j cos(4 pi r_j/3) sqrt(2/3), which has mirrors through a voxel."""
    W = np.zeros((27, 27), complex); om = np.exp(2j*np.pi/3)              # each term adds or takes one step of wave number along x, y or z
    for q in N:
        for j in range(3):
            for d, a in (((1, 1/np.sqrt(3)),) if kind == 'running' else ((1, om**j/np.sqrt(6)), (-1, om**j/np.sqrt(6)))): p = list(q); p[j] = (p[j] + d) % 3; W[at[tuple(p)], at[q]] += a
    return W

def beat(theta, halves, k, kind='running'):
    n = 54; S = np.zeros((n*halves,)*2, complex); V = []
    for h in range(halves):
        s = 1 if h % 2 == 0 else -1                                      # left halves run one way, right halves the other
        for i in range(27):
            a = Q[i] + k; S[n*h + 2*i:n*h + 2*i + 2, n*h + 2*i:n*h + 2*i + 2] = rot(0, s*a[0]) @ rot(1, s*a[1]) @ rot(2, s*a[2])
    M = np.zeros((27*halves,)*2, complex); W = tie_matrix(kind)
    for h in range(halves - 1): M[27*h:27*(h+1), 27*(h+1):27*(h+2)] = W; M[27*(h+1):27*(h+2), 27*h:27*(h+1)] = W.conj().T
    e, R = np.linalg.eigh(M); C = np.kron((R*np.exp(-1j*theta*e)) @ R.conj().T, one); return C @ S

def levels(U):
    T, Z = schur(U, output='complex'); return -np.angle(np.diag(T)), Z

if __name__ == '__main__':
    print("1. three phases on the square windows, one state a voxel: tie of a wave with itself across the six square windows, 2 (cos kx + w cos ky + w^2 cos kz) for wave number k in units of a cube edge")
    om = np.exp(2j*np.pi/3)
    for k in (0., .01, .1): print(f"   k = {k} along x: {abs(2*(np.cos(k) + om + om**2)):.1e}" + ("  (exactly nothing for a wave at rest, so nothing at any order)" if k == 0 else ''))
    def push(halves, k):                                                 # i U^+ dU/dk along x, y, z, before the tie acts (the tie does not move a wave)
        out = []
        for j in range(3):
            B = np.zeros((54*halves,)*2, complex)
            for h in range(halves):
                s = 1 if h % 2 == 0 else -1
                for i in range(27):
                    r = [rot(m, s*(Q[i] + k)[m]) for m in range(3)]; S = r[0] @ r[1] @ r[2]; d = list(r); d[j] = 1j*s*sig[j] @ r[j]; B[54*h + 2*i:54*h + 2*i + 2, 54*h + 2*i:54*h + 2*i + 2] = 1j*S.conj().T @ (d[0] @ d[1] @ d[2])
            out.append(B)
        return out
    def light(theta, halves, kind):                                      # orthonormal slow waves, half by half, each lined up with its own bare half
        U = beat(theta, halves, np.zeros(3), kind); e, Z = levels(U); bare = [54*h + a for h in range(halves) for a in range(2)]; w = (np.abs(Z[bare])**2).sum(0); F = Z[:, np.argsort(-w)[:2*halves]]; F, _ = np.linalg.qr(F); X = F[bare]; u, s, vh = np.linalg.svd(X); return U, F @ (u @ vh).conj().T
    log = lambda U, F: 1j*logm(F.conj().T @ U @ F); B = push(2, np.zeros(3))
    for kind in ('running', 'standing'):
        print(f"\n2. {kind} phases, one winding: slow-down of the slow left half (mean of three axes), wrong-hand share, and a level that depends on the spin, against the tie's angle theta for each half beat")
        for th in (.02, .05, .1, .2, .4, .8):
            U, F = light(th, 2, kind); f = F[:, :2]; u = [-np.trace(sig[j] @ (f.conj().T @ B[j] @ f)).real/2 for j in range(3)]; P = np.linalg.norm(f[54:])**2/2; h = log(U, f); lev = [np.trace(h @ sig[j]).real/2 for j in range(3)]
            print(f"   theta = {th}: slower by {(1-np.mean(u))/th**2:.4f} theta^2 (by hand 0.5556), x, y, z apart by {np.ptp(u)/th**2:.0e}; wrong-hand share {P/th**2:.4f} theta^2, slow-down over share {(1-np.mean(u))/P:.3f}; spin shifts the level by {np.linalg.norm(lev)/th**2:.4f} theta^2")
        print(f"3. {kind} phases, two windings at rest: tie that is left between halves one, two and three crossings apart, and the spin's level of left 1 and right 2")
        for th in (.05, .1, .2, .4):
            U, F = light(th, 4, kind); h = log(U, F); g = lambda i, j: np.linalg.norm(h[2*i:2*i+2, 2*j:2*j+2], 2); v = lambda i: np.array([np.trace(h[2*i:2*i+2, 2*i:2*i+2] @ sig[j]).real/2 for j in range(3)]); e = np.sort(np.abs(np.linalg.eigvals(h)))
            print(f"   theta = {th}: one crossing {max(g(0,1), g(1,2), g(2,3)):.0e}, two {max(g(0,2), g(1,3)):.0e}, three {g(0,3)/th**3:.4f} theta^3; spin level left 1 {np.round(v(0)/th**2, 4) + 0.}, right 2 {np.round(v(3)/th**2, 4) + 0.} theta^2")
    print("\n4. waves at which this rule for a right half changes sign at every half beat, and which way they run against a left half there")
    for name, k in (('H', (np.pi, 0, 0)), ('P', (np.pi/2,)*3), ("P'", (-np.pi/2,)*3)):
        k = np.array(k); f = lambda q: rot(0, -q[0]) @ rot(1, -q[1]) @ rot(2, -q[2]); U0 = f(k); h = 1e-6
        if np.abs(U0 - U0[0, 0]*one).max() < 1e-9:
            J = np.array([[np.trace(sig[i] @ (1j*U0.conj().T @ (f(k + h*np.eye(3)[j]) - U0)/h)).real/2 for j in range(3)] for i in range(3)]); print(f"   {name}: U = {U0[0, 0].real:+.0f}, velocity matrix diag {np.round(np.diag(J), 3) + 0.}, hand {'right' if np.linalg.det(J) > 0 else 'left'}")
