"""The plane with the faster solver, for wider holes. kind n: lopsided pattern, no symmetry (as big2d.py). kind s: perfectly round pattern with its middle in the middle of a square, only the class with the square's full symmetry (1 in 8 of the levels).
Real shift near beat 0. Same frame as big2d.py (lean faded out between 1.25 and 1.8 edge radii, soft absorber to 2.3)."""
import sys, time, numpy as np, scipy.sparse as sp
import full as F
from rows2d import lean
from cubefast import near_fast
def round8(R,L=2.3,vmax=1.5,core=0.3,t0=1.25,t1=1.8):
    n=int(round(L*R)); a=np.arange(n)+0.5; X,Y=np.meshgrid(a,a,indexing='ij'); idx=np.arange(n*n).reshape(n,n)
    I=np.concatenate([idx[:-1,:].ravel(),idx[:,:-1].ravel()]); J=np.concatenate([idx[1:,:].ravel(),idx[:,1:].ravel()])
    r1=np.hypot(X[:-1,:]+.5,Y[:-1,:]); r2=np.hypot(X[:,:-1],Y[:,:-1]+.5)
    v=np.concatenate([(lean(r1,R,vmax,core,t0,t1)*(X[:-1,:]+.5)/r1).ravel(),(lean(r2,R,vmax,core,t0,t1)*(Y[:,:-1]+.5)/r2).ravel()]); nl=len(I); l=np.arange(nl)
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,n*n)); A=abs(G)*0.5
    i,j=np.divmod(np.arange(n*n),n); hi=np.maximum(i,j); lo=np.minimum(i,j); u,inv,cnt=np.unique(hi*n+lo,return_inverse=True,return_counts=True)
    P=sp.csr_matrix((1/np.sqrt(cnt[inv]),(np.arange(n*n),inv)),shape=(n*n,len(u))); x=np.clip((np.hypot(X,Y).ravel()/R-t1)/(L-t1),0,1)
    return (P.T@(A.T@sp.diags(v)@G)@P).tocsr(),(-(P.T@(G.T@G)@P)).tocsr(),np.asarray(P.T.power(2)@((6.0/R)*x**2)).ravel()
if __name__=='__main__':
    kind=sys.argv[1]; R=float(sys.argv[2]); seed=int(sys.argv[3]); k=int(sys.argv[4]); vmax=float(sys.argv[5]) if len(sys.argv)>5 else 1.5; t=time.time()
    if kind=='s': V,Lp,g=round8(R,vmax=vmax)
    else:
        rng=np.random.default_rng(seed); V,Lp,g,_=F.full(R,L=2.3,vmax=vmax,sq=rng.uniform(1.1,1.3),turn=rng.uniform(.1,.7),mid=tuple(rng.uniform(-.5,.5,2)),t0=1.25,t1=1.8)
    z=near_fast(V.tocsr(),Lp.tocsr(),g,0.05/R,k); gr=sorted([w for w in z if w.real*R>1e-4 and w.imag>=-1e-12],key=lambda w:-w.real)
    print('%g %g %d fastest %.4f at %.2f | next %s | growing %d found %d reach %.2f n=%d %.0fs %s'%(R,vmax,seed,gr[0].real*R if gr else 0,abs(gr[0].imag)*R if gr else 0,' '.join('%.3f'%(w.real*R) for w in gr[1:4]),len(gr),len(z),abs(z).max()*R,len(g),time.time()-t,{'n':'no symmetry','s':'round'}[kind]),flush=True)
