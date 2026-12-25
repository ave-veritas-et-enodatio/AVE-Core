"""Q1664 (second half): how much the electron's own filled waves slow light on the same mix.   usage: light.py K1 <plane waves a side, odd> <mesh, even> <depths>
Energy of the filled waves in a weak uniform electric field and in a weak magnetic field, mix minus empty, in units of 2 alpha/(3 pi):
    eps   = 1 + (2 alpha/3 pi) Xe,   1/mu = 1 + (2 alpha/3 pi) Xm.   One free electron gives Xe = Xm = ln(top/bottom), so light stays as it is.
In the mix the slow long waves give (1/u) ln and u ln; what the waves near a voxel's size add are the constants Ce, Cm."""
import sys, time, itertools
import numpy as np
import scipy.fft as sf
from scipy.linalg import eigh
from halves import Sponge, AL, SX

name, n, mesh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); depths = [float(x) for x in sys.argv[4].split(',')]
assert name == 'K1'
U = {1: 0.985248, 3: 0.898431, 6: 0.778190}
fine = 27; S = Sponge('K1', fine, wall=1.0); a = 2/np.sqrt(3); vol = a**3
c = sf.fftn(S.sign())/fine**3                                                  # Fourier parts of the pattern
r = np.arange(n) - n//2; G = np.array(list(itertools.product(r, r, r)))
D = (G[:, None] - G[None]) % fine; Mg = c[D[..., 0], D[..., 1], D[..., 2]]
Mg = (Mg + Mg.conj().T)/2; b = 2*np.pi/a; nG = len(G)

def levels(k, m):
    p = b*G + k; H = np.zeros((4*nG, 4*nG), complex)
    for i in range(3): H += np.kron(AL[i], np.diag(p[:, i]))
    if m: H += np.kron(np.kron(SX, np.eye(2)), m*Mg)
    e, V = eigh(H, overwrite_a=True, check_finite=False); return e, V

act = lambda i, V: np.einsum('ab,bgn->agn', AL[i], V.reshape(4, nG, -1)).reshape(4*nG, -1)

def one(k, q, m, both):
    e, V = levels(k, m); h = 2*nG; gap = e[None, h:] - e[:h, None]
    A = [np.abs(V[:, :h].conj().T @ act(i, V[:, h:]))**2 for i in range(3)]
    se = sum((x/gap**3).sum() for x in A)/3
    if not both: return se, 0.
    s0 = (A[1]/gap).sum(); e2, V2 = levels(k + q, m)                          # field A_y varying along x
    B = np.abs(V2[:, :h].conj().T @ act(1, V2[:, h:]))**2; s1 = (B/(e2[None, h:] - e2[:h, None])).sum()
    P = np.abs(V[:, :h].conj().T @ act(1, V2[:, h:]))**2; x = (P/(e2[None, h:] - e[:h, None])).sum()
    P = np.abs(V2[:, :h].conj().T @ act(1, V[:, h:]))**2; y = (P/(e[None, h:] - e2[:h, None])).sum()
    return se, (x + y)/2 - (s0 + s1)/2

def cone(k, q):                                                               # the same two sums for one free electron, u = 1
    def f(k):
        e, V = np.linalg.eigh(sum(AL[i]*k[i] for i in range(3))); return e, V
    e, V = f(k); e2, V2 = f(k + q); g = e[None, 2:] - e[:2, None]
    se = sum((np.abs(V[:, :2].conj().T @ AL[i] @ V[:, 2:])**2/g**3).sum() for i in range(3))/3
    t = lambda e, V, f, W: (np.abs(V[:, :2].conj().T @ AL[1] @ W[:, 2:])**2/(f[None, 2:] - e[:2, None])).sum()
    return se, (t(e, V, e2, V2) + t(e2, V2, e, V))/2 - (t(e, V, e, V) + t(e2, V2, e2, V2))/2

win = lambda k, kw=1.6: np.exp(-(np.linalg.norm(k)/kw)**4)
st = b/mesh; q = np.array([st, 0, 0]); half = [(j + .5)*st for j in range(mesh//2)]
# plain form: mirror in y and z, swap of k and -k-q in x
K = []
for j in range(mesh):
    x = (j + .5)*st - b/2
    if x + st/2 < -1e-9: continue                                             # its partner -x-q is kept
    w = 1 if abs(x + st/2) < 1e-9 or abs(x + st/2 - b/2) < 1e-9 else 2
    for y in half:
        for z in half: K.append((np.array([x, y, z]), 4*w))
tot = sum(w for _, w in K); assert tot == mesh**3, (tot, mesh**3)
pref = 12*np.pi**2/vol
free = {}
print(f"mix K1, {n}^3 plane waves (cut at {b*(n//2+.5):.1f} beats), mesh {mesh}^3, field varies over {st:.3f}/s, {len(K)} points", flush=True)
for m in depths:
    t0 = time.time(); u = U[int(m)]; Se = Sm = 0
    for i, (k, w) in enumerate(K):
        if (i, 0) not in free: free[i, 0] = one(k, q, 0, True)
        s = one(k, q, m, True); f = free[i, 0]; ce, cm = cone(k, q)
        wi = win(k + q/2)
        Se += w*(s[0] - f[0] - (1/u - 1)*ce*wi); Sm += w*(s[1] - f[1] - (u - 1)*cm*wi)
    Se *= pref/tot; Sm *= -pref/tot/st**2
    # what the window takes out, by a fine sum round the origin; electric: bottom at |k| = 1/s, magnetic: bottom set by q
    g = (np.arange(48) + .5)/48*3.4; g = np.r_[-g[::-1], g]; h = g[1] - g[0]
    X, Y, Z = np.meshgrid(g, g, g, indexing='ij'); k0 = np.sqrt(X**2 + Y**2 + Z**2)
    Ce = Se + (1/u - 1)*(np.log(1.6) - np.euler_gamma/4)
    k1 = np.sqrt((X - st/2)**2 + Y**2 + Z**2); k2 = np.sqrt((X + st/2)**2 + Y**2 + Z**2)
    # one free electron, two hands: sum over |<c|a_y|v>|^2 = 1 + cos(k1,k2) - 2 y^2/(k1 k2) for each hand
    dot = (X**2 - st**2/4 + Y**2 + Z**2)/(k1*k2); val = 2*(1 + dot - 2*Y**2/(k1*k2))/2*1/(k1 + k2)
    v0 = lambda kk: 2*(2 - 2*Y**2/kk**2)/2/(2*kk)
    con = -12*np.pi**2/(2*np.pi)**3*((val - (v0(k1) + v0(k2))/2)*np.exp(-(k0/1.6)**4)).sum()*h**3/st**2
    Cm = Sm + (u - 1)*con                                                    # = (u-1) ln(1/(q s)) + constant
    Cm0 = Cm - (u - 1)*np.log(1/st)
    L = np.log(5.64e12/0.511e-3) + np.log(2) - 5/6; al = 1/137.036
    dl = al/(3*np.pi)*((u - 1/u)*L + Cm0 - Ce)
    print(f"  {m:4.1f} depths: Ce = {Ce:+.3f}, Cm = {Cm0:+.3f} (free sum round the origin {con:.3f} = ln(1/q) + {con-np.log(1/st):.3f}); electron slower by {1-u:.4f}, light by {-dl:.5f}: {100*-dl/(1-u):.2f} per cent of it"
          f" (the long waves alone {100*al/(3*np.pi)*(1/u-u)*L/(1-u):.2f})   [{time.time()-t0:.0f} s]", flush=True)
