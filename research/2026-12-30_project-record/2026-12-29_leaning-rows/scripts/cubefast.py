"""cubelop.py with a faster solver (MKL PARDISO, nested dissection, 3 threads). Same matrices, same shift. kind: n = no symmetry, m = three mirrors, s = full symmetry of the cube (1 in 48)."""
import sys, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from pypardiso import PyPardisoSolver
import cubelop as C
def sym48(R,L=1.7,vmax=1.5,core=0.3,t0=1.05,t1=1.4):
    from rows2d import lean
    n=int(round(L*R)); a=np.arange(n)+0.5; X=np.stack(np.meshgrid(a,a,a,indexing='ij'),-1); idx=np.arange(n**3).reshape(n,n,n); keep=np.linalg.norm(X,axis=-1)<L*R
    new=-np.ones(n**3,int); new[keep.ravel()]=np.arange(keep.sum()); I=[];J=[];v=[]
    for d in range(3):
        s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None)
        x=0.5*(X[tuple(s0)]+X[tuple(s1)]); r=np.linalg.norm(x,axis=-1); i=new[idx[tuple(s0)].ravel()]; j=new[idx[tuple(s1)].ravel()]; ok=(i>=0)&(j>=0)
        I.append(i[ok]); J.append(j[ok]); v.append((lean(r,R,vmax,core,t0,t1)*x[...,d]/r).ravel()[ok])
    I=np.concatenate(I);J=np.concatenate(J);v=np.concatenate(v); nl=len(I); l=np.arange(nl); N=int(keep.sum())
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,N)); A=abs(G)*0.5
    r=np.linalg.norm(X,axis=-1)[keep]; x=np.clip((r/R-t1)/(L-t1),0,1)
    g=np.stack(np.meshgrid(np.arange(n),np.arange(n),np.arange(n),indexing='ij'),-1)[keep]; g.sort(axis=1); key=g[:,0]*n*n+g[:,1]*n+g[:,2]
    u,inv,cnt=np.unique(key,return_inverse=True,return_counts=True); P=sp.csr_matrix((1/np.sqrt(cnt[inv]),(np.arange(N),inv)),shape=(N,len(u)))
    V=(A.T@sp.diags(v)@G).tocsr(); Lp=(-(G.T@G)).tocsr(); return (P.T@V@P).tocsr(),(P.T@Lp@P).tocsr(),np.asarray(P.T.power(2)@((6.0/R)*x**2)).ravel()
def near_fast(V,Lp,gam,s,k,tol=1e-6):
    n=len(gam); E=sp.identity(n,format='csr'); B=(V.T.tocsr()+sp.diags(gam)+s*E).tocsr(); Vs=(V-s*E).tocsr(); Q=(Lp+B@Vs).tocsr(); Q.sort_indices()
    so=PyPardisoSolver(mtype=11); so.factorize(Q)
    def f(x):
        a=x[:n]; b=x[n:]; ph=so.solve(Q,b+B@a); return np.concatenate([ph,a-Vs@ph])
    mu=sla.eigs(sla.LinearOperator((2*n,2*n),matvec=f,dtype=float),k=k,which='LM',tol=tol,return_eigenvectors=False,ncv=2*k+20); so.free_memory(everything=True); return s+1/mu
if __name__=='__main__':
    kind=sys.argv[1]; R=float(sys.argv[2]); seed=int(sys.argv[3]); k=int(sys.argv[4]); vmax=float(sys.argv[5]) if len(sys.argv)>5 else 1.5; t=time.time()
    V,Lp,g=sym48(R,vmax=vmax) if kind=='s' else C.grid(R,seed,vmax=vmax,mirror=(kind=='m')); z=near_fast(V,Lp,g,0.05/R,k); gr=sorted([w for w in z if w.real*R>1e-4 and w.imag>=-1e-12],key=lambda w:-w.real)
    print('%g %g %d fastest %.4f at %.2f | next %s | growing %d found %d reach %.2f n=%d %.0fs %s'%(R,vmax,seed,gr[0].real*R if gr else 0,abs(gr[0].imag)*R if gr else 0,' '.join('%.3f'%(w.real*R) for w in gr[1:4]),len(gr),len(z),abs(z).max()*R,len(g),time.time()-t,{'n':'no symmetry','m':'mirrors','s':'full symmetry'}[kind]),flush=True)
