"""Three directions, cubes, a lean pattern with no symmetry at all (three unequal axes, turned against the rows, middle anywhere), all levels mixed.
Same width as cubesym.py (1 in 48 of the levels) and cubemid.py (1 in 8): so the three together show how the runaway hangs on the NUMBER OF LEVELS that share the straight-in lanes, at one width.
Frame: lean faded out between 1.05 and 1.4 edge radii, soft absorber up to 1.7 (smaller than before, to save memory). Real shift, so the big matrix stays real."""
import sys, numpy as np, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
from rows2d import lean
def grid(R,seed,L=1.7,vmax=1.5,core=0.3,t0=1.05,t1=1.4,mirror=False):
    rng=np.random.default_rng(seed); q=np.linalg.qr(rng.normal(size=(3,3)))[0]; sc=np.exp(rng.uniform(-.12,.12,3)); sc/=sc.prod()**(1/3); mid=rng.uniform(-.5,.5,3)
    if mirror: q=np.eye(3); mid=np.zeros(3); n=int(round(L*R)); a=np.arange(n)+0.5
    else: n=int(round(2*L*R)); a=np.arange(n)-(n-1)/2
    X=np.stack(np.meshgrid(a-mid[0],a-mid[1],a-mid[2],indexing='ij'),-1); idx=np.arange(n**3).reshape(n,n,n)
    keep=np.linalg.norm(X,axis=-1)<L*R*1.0   # a ball, no corners
    new=-np.ones(n**3,int); new[keep.ravel()]=np.arange(keep.sum()); I=[];J=[];v=[]
    for d in range(3):
        s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None)
        x=0.5*(X[tuple(s0)]+X[tuple(s1)]); r=np.linalg.norm(x,axis=-1)+1e-12; re=np.linalg.norm((x@q)*sc,axis=-1)
        i=new[idx[tuple(s0)].ravel()]; j=new[idx[tuple(s1)].ravel()]; ok=(i>=0)&(j>=0)
        I.append(i[ok]); J.append(j[ok]); v.append((lean(re,R,vmax,core,t0,t1)*x[...,d]/r).ravel()[ok])
    I=np.concatenate(I);J=np.concatenate(J);v=np.concatenate(v); nl=len(I); l=np.arange(nl); N=int(keep.sum())
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,N)); A=abs(G)*0.5
    r=np.linalg.norm(X,axis=-1)[keep]; x=np.clip((r/R-t1)/(L-t1),0,1)
    return (A.T@sp.diags(v)@G).tocsr(),(-(G.T@G)).tocsr(),(6.0/R)*x**2
def nearreal(V,Lp,gam,s,k,tol=1e-6):
    n=len(gam); E=sp.identity(n,format='csr'); B=(V.T.tocsr()+sp.diags(gam)+s*E).tocsr(); Vs=(V-s*E).tocsr()
    lu=sla.splu((Lp+B@Vs).tocsc(),permc_spec='COLAMD')
    def f(x):
        a=x[:n]; b=x[n:]; ph=lu.solve(b+B@a); return np.concatenate([ph,a-Vs@ph])
    mu=sla.eigs(sla.LinearOperator((2*n,2*n),matvec=f,dtype=float),k=k,which='LM',tol=tol,return_eigenvectors=False,ncv=2*k+20)
    return s+1/mu
if __name__=='__main__':
    R=float(sys.argv[1]); seed=int(sys.argv[2]); k=int(sys.argv[3]); mir=len(sys.argv)>4
    t=time.time(); V,Lp,g=grid(R,seed,mirror=mir); z=nearreal(V,Lp,g,0.05/R,k); gr=sorted([w for w in z if w.real*R>1e-4 and w.imag>=0],key=lambda w:-w.real)
    print('%g %g %d fastest %.4f at %.2f growing %d found %d reach %.2f n=%d %.0fs %s'%(R,1.5,seed,gr[0].real*R if gr else 0,abs(gr[0].imag)*R if gr else 0,len(gr),len(z),abs(z).max()*R,len(g),time.time()-t,'mirrors small frame' if mir else 'no symmetry'),flush=True)
