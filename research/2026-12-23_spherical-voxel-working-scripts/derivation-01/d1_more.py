import numpy as np, sys
from math import sqrt, pi
from d1 import *
from d1_free import run, summarize, D
np.set_printoptions(precision=6, suppress=True, linewidth=200)
print("== (a) isotropy at k_t = k_n: relative spread of v_T^2 and v_L^2 over 203 directions, and worst along-k fraction of sideways pair")
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in (0.0, 0.01, 1.0):
        if name in ('diamond','srs') and kappa == 0.0: continue
        res, rho, z, N = run(name, 1.0, kappa)
        T = []; L = []; worstT = 0; cnt=set()
        for kh, e, info, nz, first in res:
            trav = sorted([x for x in info if x[0] > 1e-9], key=lambda x: x[0]); cnt.add(len(trav))
            T += [trav[0][0], trav[1][0]]; L.append(trav[2][0]); worstT = max(worstT, trav[0][2], trav[1][2])
        T = np.array(T); L = np.array(L)
        print(f"{name:8s} kap={kappa:<5} branches={sorted(cnt)} vT2 mean {T.mean():.9f} spread {(T.max()-T.min())/T.mean():.2e}  vL2 mean {L.mean():.9f} spread {(L.max()-L.min())/L.mean():.2e}  vL2/vT2 {L.mean()/T.mean():.6f}  worst along-k frac of T {worstT:.1e}  z/12={z/12:.6f}")
print()
print("== (a2) Zener anisotropy ratio A = vT2[100]/vT2[110, slow or fast] vs r (kappa=1 for diamond/srs)")
for name in ('fcc','bcc','sc','diamond','srs'):
    row=[]
    for r in (0.25,0.5,2/3,0.8235,1.0,2.0,5.0):
        s = summarize(name, r, 1.0)
        t100 = s['T100'][0]; t110 = [x for x in s['T110'] if abs(x-t100) > 1e-9*max(1,t100)]
        t110 = t110[0] if t110 else t100
        row.append(f"{t100/t110:.4f}")
    print(name, row)
print()
print("== (b) labile way-out k_n = -2/3 k_t (k_t = 1): v^2 of the three acoustic branches along 100, 110, 111 and count of negative v^2 over all directions")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N)
    par = (-2/3, 1.0, 1.0, 1.0, 0.1)
    out=[]; neg=0; tot=0; minv=1e9
    for i, kh in enumerate(D):
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N), tol=1e-9)
        neg += (e < -1e-9).sum(); tot += len(e); minv=min(minv, e.min())
        if i < 3: out.append(np.round(e, 5))
    A0 = Dk(R, N, np.zeros(3), par, ALL(N)); w0 = np.linalg.eigvalsh(A0)
    print(name, "null(G)", nz, "v2 at 100/110/111:", out, "| negative v2 count", int(neg), "of", tot, "min v2", round(float(minv),5), "| min eig of D(0)", round(float(w0.min()),5))
print()
print("== (b2) fcc closed forms check: vL2[100]=kn+kt, vT2[100]=(kn+kt)/2, vL2[110]=(5kn+3kt)/4, vT2[110]=(kn+3kt)/4 ; kn giving vL=0 in each direction")
print()
print("== (c) handedness: g = (w+ - w-)/(w_mean k d) along 100 and 111, direct diagonalization")
def split(name, r, kappa, beta, kh, ks=(0.02, 0.01, 0.005)):
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N); par = (1.0, r, kappa*r, kappa*r, beta)
    out = []
    for k in ks:
        w2 = np.linalg.eigvalsh(Dk(R, N, k*np.array(kh), par, ALL(N)))
        w = np.sqrt(np.clip(w2[:3], 0, None))
        out.append(((w[1]-w[0])/(0.5*(w[0]+w[1])*k), w[:3]/k))
    return out
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in ((1.0,) if name!='srs' else (0.01, 0.1, 1.0)):
        for r in ((1.0,) if name!='srs' else (0.5, 1.0, 2.0)):
            for beta in ((0.1,) if name!='srs' else (0.1, 1/6)):
                for lab, kh in (('100', [1,0,0]), ('111', np.array([1,1,1])/sqrt(3))):
                    o = split(name, r, kappa, beta, kh)
                    print(f"{name:8s} kap={kappa:<5} r={r:<4} beta={beta:.4f} dir {lab}: g at kd=.02,.01,.005: " + " ".join(f"{x[0]:+.6e}" for x in o) + f"   speeds {np.round(o[-1][1],5)}")
