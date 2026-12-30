"""Straight rows, one class of patterns at a time (m = turns by 90 degrees, par = mirror x<->y), fastest growing levels near given beats."""
import sys, numpy as np, time
from rows2d import *
R=float(sys.argv[1]); m=int(sys.argv[2]); par=int(sys.argv[3]); L=float(sys.argv[4]); xs=[float(x) for x in sys.argv[5].split(',')]; vmax=float(sys.argv[6]) if len(sys.argv)>6 else 1.5
t=time.time()
V,Lp,g,r=quad(R,m,L=L,vmax=vmax); n=int(round(L*R))
if m%2==0:
    idx=np.arange(n*n).reshape(n,n); i,j=np.tril_indices(n,0 if par>0 else -1); nc=len(i); off=i!=j
    a=idx[i,j]; b=idx[j,i]; c=np.arange(nc); q=np.where(off,1/np.sqrt(2),1.0)
    P=sp.csr_matrix((np.concatenate([q,(par*q)[off]]),(np.concatenate([a,b[off]]),np.concatenate([c,c[off]]))),shape=(n*n,nc))
    if n<=200: print('mirror check',abs(V@P-P@(P.T@V@P)).max(),end=' ')
    V=(P.T@V@P).tocsr(); Lp=(P.T@Lp@P).tocsr(); g=np.asarray(P.T.power(2)@g).ravel()
out=[]
for x in xs:
    lam=near(V,Lp,g,(0.03/R*0+0.04/R+1j*x/R),k=30,tol=1e-8)
    for z in lam:
        if z.real*R>1e-4 and all(abs(z-y)>1e-8 for y in out): out.append(z)
out=sorted(out,key=lambda z:-z.real)
print('sq R=%g m=%d par=%+d L=%g vmax=%g unknowns=%d beats %s: growing %d, sum %.3f | %s | %.0fs'%(R,m,par,L,vmax,len(g),sys.argv[5],len(out),sum(z.real for z in out)*R,' '.join('%.4f@%.2f'%(z.real*R,z.imag*R) for z in out[:7]),time.time()-t),flush=True)
