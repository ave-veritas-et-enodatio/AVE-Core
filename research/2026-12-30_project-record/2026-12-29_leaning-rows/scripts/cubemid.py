"""Three directions, cubes, a lean pattern with three unequal axes along the rows. It keeps the three mirrors and nothing else.
Only the patterns that are even under all three mirrors: 1 in 8 of the levels (cubesym.py has 1 in 48). Same rows, same lean otherwise.
What it is for: if the runaway hangs on HOW MANY levels share the few straight-in lanes, this must grow about sqrt(6) = 2.4 times slower than cubesym.py at the same width.
If it doesn't hang on that, both grow alike."""
import sys, numpy as np, time
from rows2d import *
def cubemid(R,seed=1,L=2.2,vmax=1.5,core=0.3,t0=1.2,t1=1.7):
    rng=np.random.default_rng(seed); sc=np.exp(rng.uniform(-.12,.12,3)); sc/=sc.prod()**(1/3)
    n=int(round(L*R)); a=np.arange(n)+0.5; X=np.stack(np.meshgrid(a,a,a,indexing='ij'),-1); idx=np.arange(n**3).reshape(n,n,n)
    I=[];J=[];v=[]
    for d in range(3):
        s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None)
        x=0.5*(X[tuple(s0)]+X[tuple(s1)]); r=np.linalg.norm(x,axis=-1); re=np.linalg.norm(x*sc,axis=-1)
        I.append(idx[tuple(s0)].ravel()); J.append(idx[tuple(s1)].ravel()); v.append((lean(re,R,vmax,core,t0,t1)*x[...,d]/r).ravel())
    I=np.concatenate(I);J=np.concatenate(J);v=np.concatenate(v); nl=len(I); l=np.arange(nl); N=n**3
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,N)); A=abs(G)*0.5
    r=np.linalg.norm(X,axis=-1).ravel(); x=np.clip((r/R-t1)/(L-t1),0,1)
    return (A.T@sp.diags(v)@G).tocsr(),(-(G.T@G)).tocsr(),(6.0/R)*x**2
if __name__=='__main__':
    R=float(sys.argv[1]); seed=int(sys.argv[2]); xs=[float(x) for x in sys.argv[3].split(',')]; k=int(sys.argv[4])
    t=time.time(); V,Lp,g=cubemid(R,seed); out=[]
    for x in xs:
        for z in near(V,Lp,g,(0.05+1j*x)/R,k=k,tol=1e-6):
            if all(abs(z-y)>1e-6/R for y in out): out.append(z)
    gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real)
    print('%g %g %d fastest %.4f at %.2f growing %d found %d n=%d %.0fs mirrors'%(R,1.5,seed,gr[0].real*R if gr else 0,abs(gr[0].imag)*R if gr else 0,len(gr),len(out),len(g),time.time()-t),flush=True)
