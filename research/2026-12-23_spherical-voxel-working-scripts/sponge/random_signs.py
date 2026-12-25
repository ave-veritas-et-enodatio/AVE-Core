"""Q1635: signs thrown at random, or as well ordered as a foam without order allows: is an electron left?
usage: random_signs.py <K1|K1:0.05 (that share of voxels with the wrong sign, as many plus as minus)|random|irregular|thrown> <strength> [cells a side] [points a cell] [rounds] [seed] [waves in radian a voxel, e.g. 0.5,0.7 or -] [count slow waves: 1 or 0]
the box is joined to itself with a twist drawn at random, so that no two plane waves run equally fast by symmetry
How a plane wave (right-handed, half a radian to one radian a voxel) spreads over the levels, and how many slow waves there are,
by a series in H (kernel polynomials after Jackson).  Kelvin's voxels, s = distance through a six-sided window = 1."""
import sys, time, itertools
import numpy as np
import scipy.fft as sf
from scipy.spatial import cKDTree
from foam_signs import corners_of_points, lloyd, cool

what = sys.argv[1]; m = float(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 10; n = int(sys.argv[4]) if len(sys.argv) > 4 else 5
rounds = int(sys.argv[5]) if len(sys.argv) > 5 else 900; seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
waves = [float(q) for q in sys.argv[7].split(',')] if len(sys.argv) > 7 and sys.argv[7] != '-' else ([.5, .7] if len(sys.argv) <= 7 else [])
slow = int(sys.argv[8]) if len(sys.argv) > 8 else 1
rng = np.random.default_rng(1635 + seed); a = 2/np.sqrt(3); side = a*L; N = n*L
if what[:2] == 'K1' or what == 'random':
    S = np.array([np.array(t) + b for t in itertools.product(range(L), repeat=3) for b in (np.zeros(3), np.full(3, .5))])*a
    q = np.tile([1., -1.], L**3) if what[:2] == 'K1' else rng.permutation(np.repeat([1., -1.], L**3))
    if ':' in what:
        w = int(round(float(what[3:])*L**3)); up, dn = rng.permutation(L**3)[:w]*2, rng.permutation(L**3)[:w]*2 + 1; q[up] *= -1; q[dn] *= -1
else:
    P = lloyd(rng.random((2*L**3, 3)), 12, rng, m=60); S = P*side
    if what == 'irregular':
        cor, *_ = corners_of_points(P); good, Z = cool(cor, len(P), rng, sweeps=250, many=4); q = Z[np.argmax(good)].astype(float)
        print(f"  irregular foam of {len(P)} voxels, corners in order {good.max():.3f}, plus minus minus {q.mean():+.4f} of all")
        off = int(q.sum()/2)                                                 # make the two kinds equal in number, so that no overall imbalance is left
        idx = rng.choice(np.where(q == np.sign(off))[0], abs(off), replace=False) if off else []; q[idx] *= -1
    else: q = rng.permutation(np.repeat([1., -1.], L**3))
g = np.arange(N)*side/N; X = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
_, i = cKDTree(S % side, boxsize=side).query(X, workers=4); M = q[i].reshape(N, N, N); M -= M.mean(); M = (m*M).astype(np.float32)
f = (2*np.pi*sf.fftfreq(N, side/N)).astype(np.float32); turn = (2*np.pi*(rng.random(3) - .5)/side).astype(np.float32)
px, py, pz = np.meshgrid(f + turn[0], f + turn[1], f + turn[2], indexing='ij'); pm = px - 1j*py; pp = px + 1j*py
top = 1.02*(np.sqrt(3)*(np.abs(f).max() + np.pi/side) + m)
def H(u):
    r = sf.fftn(sf.ifftn(u, axes=(1,2,3), workers=4)*M, axes=(1,2,3), workers=4); o = np.empty_like(u)
    o[0] = pz*u[0] + pm*u[1] + r[2]; o[1] = pp*u[0] - pz*u[1] + r[3]
    o[2] = -pz*u[2] - pm*u[3] + r[0]; o[3] = -pp*u[2] + pz*u[3] + r[1]; o /= top; return o
def moments(u, K):
    mu = np.zeros(2*K); d = lambda x, y: np.vdot(x, y).real
    t0 = u; t1 = H(u); mu[0] = d(u, u); mu[1] = d(t1, u)
    for k in range(1, K):
        mu[2*k] = 2*d(t1, t1) - mu[0]; t2 = 2*H(t1) - t0; mu[2*k+1] = 2*d(t2, t1) - mu[1]; t0, t1 = t1, t2
    return mu
def curve(mu, E):
    K = len(mu); k = np.arange(K); J = ((K-k+1)*np.cos(np.pi*k/(K+1)) + np.sin(np.pi*k/(K+1))/np.tan(np.pi/(K+1)))/(K+1)
    x = E/top; c = np.cos(k[:,None]*np.arccos(x)); w = J*mu; return (w[0] + 2*(w[1:,None]*c[1:]).sum(0))/(np.pi*np.sqrt(1 - x*x))/top
t = time.time(); E = np.linspace(-4, 4, 1601)
print(f"{what}, M0 s = {m:g}, {len(S)} voxels, grid {N}^3, sharpness {np.pi*top/(2*rounds):.3f} beats")
def state(target):
    size = np.sqrt(px**2 + py**2 + pz**2); nv = np.unravel_index(np.argmin(np.abs(size - target)), size.shape)
    k = np.array([px[nv], py[nv], pz[nv]], float); u = np.zeros((4, N, N, N), np.complex64); w, V = np.linalg.eigh(np.array([[k[2], k[0]-1j*k[1]],[k[0]+1j*k[1], -k[2]]]))
    u[0:2, nv[0], nv[1], nv[2]] = V[:, 1]; return u, np.linalg.norm(k)
def own(w, r):
    """width of the line itself: measured width w with the sharpness r (width of a sharp line) taken out"""
    lo, hi = 0., w
    for _ in range(60):
        x = (lo + hi)/2; lo, hi = (x, hi) if .5346*x + np.sqrt(.2166*x*x + r*r) < w else (lo, x)
    return lo
for nv in waves:
    u, k = state(nv); A = curve(moments(u, rounds), E)
    p = np.argmax(A); half = A > A[p]/2; lo = p
    while half[lo]: lo -= 1
    hi = p
    while half[hi]: hi += 1
    print(f"  a wave of {k:.3f} radian a voxel: most of it at {E[p]:+.3f} beats (free: {k:.3f}), width at half height {E[hi]-E[lo]:.3f} beats, of which its own {own(E[hi]-E[lo], 2.355*np.pi*top/(2*rounds)):.3f}, so it runs {E[p]/k/max(own(E[hi]-E[lo], 2.355*np.pi*top/(2*rounds)), 1e-3):.0f} voxels; share within 0.15 beats of its top {A[np.abs(E-E[p])<.15].sum()*(E[1]-E[0]):.2f}   [{time.time()-t:.0f} s]", flush=True)
if slow:
    u = np.exp(2j*np.pi*rng.random((4, N, N, N))).astype(np.complex64)/np.sqrt(N**3)
    D = curve(moments(u, rounds), E)*N**3/len(S)                                # states a voxel and beat
    print("  slow waves, states a voxel and beat at 0, 0.25, 0.5, 1 beats: " + ", ".join(f"{D[np.argmin(np.abs(E-e))]:.4f}" for e in (0,.25,.5,1)) + f"; within 0.25 beats {D[np.abs(E)<.25].sum()*(E[1]-E[0]):.4f} a voxel   [{time.time()-t:.0f} s]", flush=True)
