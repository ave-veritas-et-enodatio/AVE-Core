"""Three directions, cubes, round lean with its middle in the middle of a cube. Only patterns with the full symmetry of the cube (they hold the straight-in waves, which grow fastest on shells).
One eighth of space with free inner faces, then x,y,z interchanged freely."""
import sys, numpy as np, time
from rows2d import *
def cubesym(R,L=2.2,vmax=1.5,core=0.3,t0=1.2,t1=1.7,smooth=False):
    n=int(round(L*R)); a=np.arange(n)+0.5; X=np.stack(np.meshgrid(a,a,a,indexing='ij'),-1); idx=np.arange(n**3).reshape(n,n,n)
    I=[];J=[];v=[]
    for d in range(3):
        s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None)
        x=0.5*(X[tuple(s0)]+X[tuple(s1)]); r=np.linalg.norm(x,axis=-1)
        lv=(1.5*np.tanh(4.0236*r/R)/(1+0.5*(r/R)**4)) if smooth else lean(r,R,vmax,core,t0,t1)
        I.append(idx[tuple(s0)].ravel()); J.append(idx[tuple(s1)].ravel()); v.append((lv*x[...,d]/r).ravel())
    I=np.concatenate(I);J=np.concatenate(J);v=np.concatenate(v); nl=len(I); l=np.arange(nl); N=n**3
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),np.ones(nl)]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,N)); A=abs(G)*0.5
    r=np.linalg.norm(X,axis=-1).ravel(); x=np.clip((r/R-t1)/(L-t1),0,1)
    # classes of parts that differ only by the order of x,y,z
    g=np.stack(np.meshgrid(np.arange(n),np.arange(n),np.arange(n),indexing='ij'),-1).reshape(-1,3); g.sort(axis=1); key=g[:,0]*n*n+g[:,1]*n+g[:,2]
    u,inv,cnt=np.unique(key,return_inverse=True,return_counts=True)
    P=sp.csr_matrix((1/np.sqrt(cnt[inv]),(np.arange(N),inv)),shape=(N,len(u)))
    V=(A.T@sp.diags(v)@G).tocsr(); Lp=-(G.T@G).tocsr(); gam=(6.0/R)*x**2
    return (P.T@V@P).tocsr(),(P.T@Lp@P).tocsr(),np.asarray(P.T.power(2)@gam).ravel()
if __name__=='__main__':
    R=float(sys.argv[1]); vmax=float(sys.argv[2]); xs=[float(x) for x in sys.argv[3].split(',')]; k=int(sys.argv[4]); sm=len(sys.argv)>5
    t=time.time(); V,Lp,g=cubesym(R,vmax=vmax,smooth=sm); out=[]
    for x in xs:
        for z in near(V,Lp,g,(0.05+1j*x)/R,k=min(k,len(g)-2),tol=1e-6):
            if all(abs(z-y)>1e-6/R for y in out): out.append(z)
    gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real)
    print('%g %g %d fastest %.4f at %.2f growing %d found %d n=%d %.0fs %s'%(R,vmax,0,gr[0].real*R if gr else 0,abs(gr[0].imag)*R if gr else 0,len(gr),len(out),len(g),time.time()-t,'smooth' if sm else ''),flush=True)
