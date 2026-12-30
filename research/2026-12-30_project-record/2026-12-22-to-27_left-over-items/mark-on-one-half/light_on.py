"""What light does to a mark that is read across neighboring voxels. Cubic net, the simplest electron: steps 1, cuts 1.
(a) the formula of the mark, and how it goes under a mirror and under a film run backwards
(b) how far light's own noise moves the balance, 1/137 put in, first order, time running freely, Coulomb gauge
(c) a table that keeps such a mark in ANY still field of light (Ginsparg-Wilson 1982; Creutz, Horvath, Neuberger 2001): checked in random fields
(d) the same table: for which prices is there exactly one light electron
"""
import numpy as np
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1]).astype(complex); I2 = np.eye(2)
beta = np.kron(Z, I2); g5 = np.kron(X, I2); al = [np.kron(X, a) for a in (X, Y, Z)]
rng = np.random.default_rng(3); K = rng.uniform(-np.pi, np.pi, (300, 3)); big = lambda M: abs(M).max()
H = lambda k, m=0.: sum(np.sin(q)*a for q, a in zip(k, al)) + (m + sum(1 - np.cos(q) for q in k))*beta
def S(k):
    c = (1 + np.cos(k))/2; s = np.sin(k)/2
    return np.prod(c)*g5 - sum(s[i]*np.prod(np.delete(c, i))*al[i] for i in range(3))@beta@g5
U = np.kron(I2, Y); assert all(big(U@a.conj()@U.conj().T + a) < 1e-15 for a in al) and big(U@beta.conj()@U.conj().T - beta) < 1e-15
print("(a) S H = H S to", f"{max(big(S(k)@H(k) - H(k)@S(k)) for k in K):.0e}", "; its own adjoint to", f"{max(big(S(k) - S(k).conj().T) for k in K):.0e}",
      "; mirror turns it over to", f"{max(big(beta@S(k)@beta + S(-k)) for k in K):.0e}", "; the film leaves it to", f"{max(big(U@S(k).conj()@U.conj().T - S(-k)) for k in K):.0e}")
e2 = 4*np.pi/137.036
for N in (48, 96, 144):
    q = (np.arange(N) + .5)*2*np.pi/N - np.pi; A, B, C = np.meshgrid(q, q, q, indexing="ij"); Q = np.stack([A, B, C]); b = np.sin(Q/2); a2 = np.cos(Q/2)**2
    w = 2*np.sqrt((b**2).sum(0)); M = 2*(b**2).sum(0); E = np.sqrt((np.sin(Q)**2).sum(0) + M**2); P = 1 - b**2/(b**2).sum(0)
    shrink = .5*(1/w).mean(); fly = (M*(P*a2).sum(0)/(2*w*(w + E)*E)).mean(); coul = .5*(M/(E*w**2)).mean()
    print(f"(b) net of {N:3d}: the balance moves by {e2*(shrink + fly + coul):.5f} of a step (every step shrinks {e2*shrink:.5f}, light sent out and taken back {e2*fly:.5f}, Coulomb {e2*coul:.5f})")
print("    published for time in steps as well: 51.4347 e^2/(16 pi^2) =", round(51.4347*e2/(16*np.pi**2), 5))
def tables(L, size, M0):
    n = L**3; idx = lambda x: (x[0] % L)*L*L + (x[1] % L)*L + x[2] % L; D = np.zeros((4*n, 4*n), complex); gam = [beta@a for a in al]        # H = beta D
    for x in np.ndindex(L, L, L):
        i = idx(x); D[4*i:4*i+4, 4*i:4*i+4] += (3 - M0)*np.eye(4)
        for d in range(3):
            y = list(x); y[d] += 1; j = idx(y); u = np.exp(1j*size*rng.uniform(-np.pi, np.pi))
            D[4*i:4*i+4, 4*j:4*j+4] += .5*(-1j*gam[d] - np.eye(4))*u; D[4*j:4*j+4, 4*i:4*i+4] += .5*(1j*gam[d] - np.eye(4))*np.conj(u)
    return D, np.kron(np.eye(n), beta), np.kron(np.eye(n), g5)
for size in (0.05, 0.3, 1.):
    D, B0, G = tables(4, size, 1.); u, s, vh = np.linalg.svd(D); V = u@vh; h = B0@(np.eye(len(V)) + V); mark = .5*G@(np.eye(len(V)) - V); W, _, _ = tables(4, size, 0.); HW = B0@W
    X1 = np.linalg.inv(h) - .5*B0; hop = lambda T: big(T@G - G@T)
    print(f"(c) phases up to {size:4.2f} of half a turn: the table with the wide steps, own adjoint to {big(h - h.conj().T):.0e}, mark kept to {big(h@mark - mark@h):.0e}; its answer to a slow push, less the voxel's own part, keeps the plain hand to {hop(X1)/big(X1):.0e} (of its largest entry);",
          f"the table with steps to neighbors only: {min(hop(np.linalg.inv(HW) - c*B0)/big(np.linalg.inv(HW)) for c in np.linspace(-1, 1, 41)):.2f}")
def free(k, M0):
    D = 1j*0*np.eye(4) + sum(beta@a*np.sin(q) for q, a in zip(k, al)) + (sum(1 - np.cos(q) for q in k) - M0)*np.eye(4)
    # H = beta D must be hermitian: beta (beta a) sin = a sin ; fine
    u, s, vh = np.linalg.svd(D); return beta@(np.eye(4) + u@vh)
corners = [np.array(c)*np.pi for c in np.ndindex(2, 2, 2)]
for M0 in (-.5, .1, .5, 1., 1.5, 1.9, 2.1, 3.9, 4.1): print(f"(d) price {-M0:+.1f}: light electrons {sum(abs(np.linalg.eigvalsh(free(c + 1e-9, M0))).min() < 1e-6 for c in corners)}", end=" ; ")
print()
k = np.array([[.3, 0, 0], [1., .5, -.7]]); print("    speed when slow, prices -0.5, -1, -1.5:", [round(float(np.linalg.eigvalsh(free(np.array([1e-4, 0, 0]), m)).max()/1e-4), 4) for m in (.5, 1., 1.5)])
# how far the wide steps reach
for M0 in (.5, 1., 1.5):
    N = 24; q = 2*np.pi*np.arange(N)/N; T = np.array([[[free(np.array([a, b, c]) + 1e-12, M0) for c in q] for b in q] for a in q]) if N <= 24 else None
    R = np.fft.ifftn(T, axes=(0, 1, 2)); print(f"    price {-M0:+.1f}: size of the steps straight ahead over 0 to 7 voxels:", np.round([np.linalg.norm(R[r, 0, 0], 2) for r in range(8)], 5))
