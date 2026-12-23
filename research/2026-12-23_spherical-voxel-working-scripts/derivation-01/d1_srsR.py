import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs(); 
A_, B_ = net('srs'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5,.5,.5]) @ G
print("H point (cartesian, units 1/d):", H, " |H| =", np.linalg.norm(H), " = 2*pi/a * sqrt(?) with a=2*sqrt(2):", np.linalg.norm(H)*2*sqrt(2)/(2*pi))
def pol(vec, N, kh, cols):
    full = np.zeros(6*N, complex); full[cols] = vec; th = full.reshape(N,6)[:,3:]; u = full.reshape(N,6)[:,:3]
    wt = (abs(th)**2).sum(); wu = (abs(u)**2).sum()
    along = (abs(th @ kh)**2).sum()/max(wt,1e-300)
    # are all site rotation vectors parallel (one common axis up to a phase)?
    M = th.conj().T @ th; ev = np.linalg.eigvalsh(M); par = ev[-1]/ev.sum() if ev.sum()>0 else 0
    return wt/(wt+wu), along, par
print("== variant R, kappa=0: T1..T4 about H; beta = 0.1 and 1/6; k_t = 1 (k_n irrelevant)")
for beta in (0.1, 1/6):
    par = (1.0, 1.0, 0.0, 0.0, beta)
    V = []; worst_along = 0; flat_along = 1; minpar = 1
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, H, kh, par, ROT(N))
        o = np.argsort(e); e = e[o]; U = U[:, o]
        V.append(e)
        p0 = pol(U[:,0], N, kh, ROT(N)); p1 = pol(U[:,1], N, kh, ROT(N)); p2 = pol(U[:,2], N, kh, ROT(N))
        worst_along = max(worst_along, p1[1], p2[1]); flat_along = min(flat_along, p0[1]); minpar = min(minpar, p0[2], p1[2], p2[2])
    V = np.array(V)
    print(f"beta={beta:.4f}: null {nz}; flat branch v2 in [{V[:,0].min():.2e},{V[:,0].max():.2e}]; pair v2 mean {V[:,1:].mean():.12f}, relative spread {(V[:,1:].max()-V[:,1:].min())/V[:,1:].mean():.2e}; "
          f"v2*beta = {V[:,1:].mean()*beta:.9f} (1/16 = {1/16}); worst along-k fraction of the pair {worst_along:.1e}; least along-k fraction of the flat branch {flat_along:.6f}; common-axis fraction >= {minpar:.6f}")
print()
print("== direct diagonalization near H: lowest three w^2 / q^2 for q -> 0, several directions (beta=0.1)")
par = (1.0, 1.0, 0.0, 0.0, 0.1)
for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2]), ('rand1', D[5]), ('rand2', D[9])):
    out = []
    for q in (0.08, 0.04, 0.02, 0.01):
        w2 = np.linalg.eigvalsh(Dk(R, N, H + q*kh, par, ROT(N)))[:3]
        out.append((q, w2[0]/q**4, w2[1]/q**2, w2[2]/q**2, (np.sqrt(w2[2])-np.sqrt(w2[1]))/(0.5*(np.sqrt(w2[2])+np.sqrt(w2[1]))*q)))
    print(lab, " | ".join(f"q={o[0]}: w0^2/q^4={o[1]:.5f} w1^2/q^2={o[2]:.6f} w2^2/q^2={o[3]:.6f} g={o[4]:+.5f}" for o in out))
print()
print("== small twist/roll grip kappa: gap^2 at H (lowest three w^2), beta=0.1; and photon-mass-like gap")
for kappa in (1e-6, 1e-4, 1e-2):
    for (kw, kr) in ((kappa, 0.0), (0.0, kappa), (kappa, kappa)):
        w2 = np.linalg.eigvalsh(Dk(R, N, H, (1.0, 1.0, kw, kr, 0.1), ROT(N)))[:3]
        print(f"  k_w={kw:<7} k_r={kr:<7}: w^2 at H = {w2}   ratio to (kw+kr)/beta-like: {w2/(max(kw,kr)/0.1)}")
print()
print("== centres FREE at H, kappa=0: what travels (r = k_t/k_n; beta)")
for beta in (0.1, 1/6):
    for r in (0.5, 1.0, 2.0):
        par = (1.0, r, 0.0, 0.0, beta)
        for lab, kh in (('100', D[0]), ('111', D[2]), ('rand', D[5])):
            e, U, nz, first, w0 = longwave(R, N, H, kh, par, ALL(N))
            o = np.argsort(e); e = e[o]; U = U[:, o]
            desc = [tuple(np.round(pol(U[:,i], N, kh, ALL(N)),3)) for i in range(len(e)) if e[i] > 1e-9]
            print(f"  beta={beta:.3f} r={r}: dir {lab}: null {nz}, v2 = {np.round(e,6)}, travelling (rot-weight, along-k, common-axis): {desc}")
print()
print("== centres FREE, kappa=0: number of zero modes of D(k) at generic k and at H, Gamma")
par = (1.0, 1.0, 0.0, 0.0, 0.1); rng = np.random.default_rng(3)
for lab, k in (('Gamma', np.zeros(3)), ('H', H), ('generic1', rng.normal(size=3)), ('generic2', rng.normal(size=3))):
    w2 = np.linalg.eigvalsh(Dk(R, N, k, par, ALL(N))); print(" ", lab, "zero modes:", int((w2 < 1e-10).sum()), "of", len(w2), " lowest nonzero:", np.round(w2[w2>1e-10][:4],5))
