import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs(); beta = 0.1
def setup(name): 
    A_, B_ = net(name); N = len(B_); return A_, B_, N, rows(bonds(A_, B_), N)
print("== variant R, kappa=0: long-wave expansion about the alternating (two-colour) point")
for name, red in (('bcc', (0.5,0.5,0.5)), ('srs', (0.5,0.5,0.5)), ('diamond', (0,0,0))):
    A_, B_, N, R = setup(name); G = 2*pi*np.linalg.inv(A_).T; k0 = np.array(red) @ G
    par = (1.0, 1.0, 0.0, 0.0, beta)
    for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2]), ('rand', D[5])):
        e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N))
        des = [describe(U[:, i], N, kh, ROT(N)) for i in range(len(e))]
        print(f"{name:8s} about {red} dir {lab}: null {nz}, v2 = {np.round(e,6)}, |PD1P| {first:.1e}")
    allv = []
    zero_dirs = 0
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N)); allv.append(e)
    allv = np.array(allv)
    print(f"   over 203 directions: v2 min {allv.min():.6f} max {allv.max():.6f}; per-branch ranges {[ (round(allv[:,i].min(),5), round(allv[:,i].max(),5)) for i in range(allv.shape[1])]}")
print()
print("== srs, kappa=0, variant R: frequency on and off a zero plane (k.t = pi with t=(a/2)(1,1,1))")
A_, B_, N, R = setup('srs'); par = (1.0, 1.0, 0.0, 0.0, beta); a = 2*sqrt(2)
t = a/2*np.array([1,1,1.0]); that = t/np.linalg.norm(t); kpl = pi/np.linalg.norm(t)
e1 = np.array([1,-1,0])/sqrt(2)
for q_par in (0.0, 0.01, 0.02, 0.04):
    for q_perp in (0.3, 0.9):
        k = (kpl + q_par)*that + q_perp*e1
        w = np.sqrt(np.clip(np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))[:2], 0, None))
        print(f"  q_par {q_par:<5} q_perp {q_perp}: lowest two w = {np.round(w,6)}   w/q_par = {w[0]/q_par if q_par else float('nan'):.5f}")
print()
print("== extra (not in the prereg): rotations held fixed, centres free, k_t = k_n")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_, N, R = setup(name); par = (1.0, 1.0, 1.0, 1.0, beta)
    TR = np.array([6*s+c for s in range(N) for c in (0,1,2)])
    allv=[]
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, TR); allv.append(e)
    allv=np.array(allv); print(f"{name:8s} null {nz} v2 range over directions and branches: {allv.min():.9f} .. {allv.max():.9f}")
print()
print("== grain at next order, centres free, k_t = k_n: sideways speed v(k) = v0 (1 - eta (kd)^2), by direction")
for name in ('fcc','bcc','sc','diamond'):
    A_, B_, N, R = setup(name); par = (1.0, 1.0, 0.01, 0.01, beta)
    out=[]
    for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2])):
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N)); v0 = np.sqrt(sorted(e)[0])
        et=[]
        for k in (0.05, 0.025):
            w = np.sqrt(np.clip(np.linalg.eigvalsh(Dk(R, N, k*kh, par, ALL(N)))[:2],0,None))
            et.append([(1 - x/(k*v0))/k**2 for x in w])
        out.append((lab, np.round(et[1],5)))
    print(name, out)
print()
print("== srs kappa=0 centres free: the one travelling branch; 17/92 =", 17/92)
A_, B_, N, R = setup('srs')
for r in (0.25, 1.0, 5.0):
    par = (1.0, r, 0.0, 0.0, beta)
    vs=[]
    for kh in D[:8]:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N))
        tr=[(e[i],)+describe(U[:,i],N,kh,ALL(N)) for i in range(len(e)) if e[i]>1e-9]
        vs.append(tr)
    print("r",r,"null",nz,"travelling:",[ [tuple(np.round(x,5)) for x in v] for v in vs[:3]])
print()
print("== gap of the rotation branches at k=0 with centres free: w^2 vs z k_t/(3 beta)")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_, N, R = setup(name); par=(1.0,1.0,0.0,0.0,beta); z=len(R)//N
    w=np.linalg.eigvalsh(Dk(R,N,np.zeros(3),par,ALL(N)))
    print(name, "z",z,"w^2 at k=0:",np.round(w,4)," z/(3 beta) =",round(z/(3*beta),4))
