"""Straight rows without any symmetry: the lean's pattern is a slightly squashed disc, turned against the rows, its middle anywhere.
Fastest growing levels near the beats asked for."""
import sys, numpy as np, time
from rows2d import *
def full(R,L=3.5,vmax=1.5,core=0.3,sq=1.15,turn=0.4,mid=(0.23,0.37),t0=1.5,t1=2.2):
    n=int(round(2*L*R)); a=np.arange(n)-(n-1)/2; X,Y=np.meshgrid(a-mid[0],a-mid[1],indexing='ij'); idx=np.arange(n*n).reshape(n,n)
    ct,st=np.cos(turn),np.sin(turn)
    def field(x,y,ex,ey):
        r=np.hypot(x,y)+1e-12; xp=ct*x+st*y; yp=-st*x+ct*y; re=np.sqrt(xp**2*sq+yp**2/sq)
        return lean(re,R,vmax,core,t0,t1)*(x*ex+y*ey)/r
    I=np.concatenate([idx[:-1,:].ravel(),idx[:,:-1].ravel()]); J=np.concatenate([idx[1:,:].ravel(),idx[:,1:].ravel()])
    v=np.concatenate([field(X[:-1,:]+.5,Y[:-1,:],1,0).ravel(),field(X[:,:-1],Y[:,:-1]+.5,0,1).ravel()]); nl=len(I); l=np.arange(nl)
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,n*n)); A=abs(G)*0.5
    r=np.hypot(X,Y).ravel(); x=np.clip((r/R-t1)/(L-t1),0,1)
    return (A.T@sp.diags(v)@G).tocsr(),-(G.T@G).tocsr(),(6.0/R)*x**2,r
if __name__=='__main__':
    R=float(sys.argv[1]); vmax=float(sys.argv[2]); xs=[float(x) for x in sys.argv[3].split(',')]; k=int(sys.argv[4]); sq=float(sys.argv[5]) if len(sys.argv)>5 else 1.15
    t=time.time(); V,Lp,g,r=full(R,vmax=vmax,sq=sq); out=[]
    for x in xs:
        for z in near(V,Lp,g,(0.05+1j*x)/R,k=k,tol=1e-7):
            if all(abs(z-y)>1e-7/R for y in out): out.append(z)
    gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real)
    print('full R=%g vmax=%g sq=%g unknowns=%d beats %s: growing %d, sum %.3f | %s | %.0fs'%(R,vmax,sq,len(g),sys.argv[3],len(gr),sum(z.real for z in gr)*R,' '.join('%.4f@%.2f'%(z.real*R,z.imag*R) for z in gr[:7]),time.time()-t),flush=True)
