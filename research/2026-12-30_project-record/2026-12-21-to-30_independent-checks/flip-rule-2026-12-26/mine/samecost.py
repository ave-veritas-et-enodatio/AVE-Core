"""Same REAL cost of one electron held equal, in place of the same x: box of four corners, exact, all ring signs.
For each way and x: lowest vacuum over the ring signs, then one electron added in that same vacuum."""
import sys,time
from pieces import *
def charge(N):
    D=16**N; q=np.zeros(D,int); a=np.arange(D)
    for c in range(N):
        b=a>>(4*c)
        q+=(b&1)+(b>>1&1)-(b>>2&1)-(b>>3&1)
    return q
def low(N,s,u,w,x,t,eta,q,Q):
    D,f=matvec(N,s,u,w,x,t,eta,0); rng=np.random.default_rng(1); m=(Q==q)
    v=np.where(m,rng.normal(size=D)+1j*rng.normal(size=D),0); 
    lit=np.array([bin(k).count("1") for k in range(D)]); v=v*np.exp(-1.0*lit); v/=np.linalg.norm(v)
    y=f(v); assert np.abs(y[~m]).max()<1e-12
    op=sla.LinearOperator((D,D),matvec=lambda z: np.where(m,f(np.where(m,z,0)),1e3*z.reshape(-1)),dtype=complex)
    return sla.eigsh(op,k=1,which="SA",v0=v,tol=1e-6,ncv=14,return_eigenvectors=False)[0]
if __name__=="__main__":
    t=.75; H=[h for h in hnfs(2)][int(sys.argv[2]) if len(sys.argv)>2 else 0]; N,s=cluster(H); Q=charge(N); U=list(patterns(N,s)); print("box",H.tolist(),N,len(s),len(U),flush=True)
    for eta in (1,-1):
        for x in [float(z) for z in sys.argv[1].split(",")]:
            for w in ((-1,-1,-1),(1,-1,1)):
                t0=time.time(); E=np.array([low(N,s,u,w,x,t,eta,0,Q) for u in U]); k=E.argmin(); near=[i for i in range(len(U)) if E[i]<E.min()+1e-4]
                g=[low(N,s,U[i],w,x,t,eta,1,Q)-E[i] for i in near[:3]]
                extra="free %.4f gap %.4f"%(free(N,s,U[k],x,t,eta)[0]/N, np.nan) if w[0]<0 else ""
                print("eta %+d x %.2f %s  vacuum a corner %.4f  one electron costs %s  %s (%.0f s)"%(eta,x,"".join("+-"[z<0] for z in w),E.min()/N," ".join("%.4f"%z for z in g),extra,time.time()-t0),flush=True)
