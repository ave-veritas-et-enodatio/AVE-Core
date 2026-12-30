# five corners (smallest whole foam, one frame, the author's sign), at most 6 ends, with a cost: own Lanczos with three vectors in single precision sums kept double
from nk import *
def lanczos(p,A,v,m=60,tol=2e-5):
    v=v/np.linalg.norm(v); v0=v.copy(); al=[];be=[]; prev=None; e=9
    for k in range(m):
        w=A@v; a=np.vdot(v,w).real; w-=a*v
        if prev is not None: w-=be[-1]*prev
        al.append(a); b=np.linalg.norm(w)
        E=np.linalg.eigvalsh(np.diag(al)+np.diag(be,1)+np.diag(be,-1))[0]
        if abs(E-e)<tol: break
        e=E; be.append(b); prev=v; v=w/b
    n=len(al); Z=np.linalg.eigh(np.diag(al)+np.diag(be[:n-1],1)+np.diag(be[:n-1],-1)); y=Z[1][:,0]
    v=v0; prev=None; g=y[0]*v
    for k in range(n-1):
        w=A@v-al[k]*v
        if prev is not None: w-=be[k-1]*prev
        prev=v; v=w/be[k]; g=g+y[k+1]*v
    return Z[0][0],g/np.linalg.norm(g),n
own=sys.argv[1]=='own'; tp=float(sys.argv[2]); mx=int(sys.argv[3])
N,S,t,C=five(own); p=PK(N,S,t,carr=C,quarter=True,mx=mx).sorts(range(32)); print("states",p.dim,flush=True)
rng=np.random.default_rng(1); v=((rng.normal(size=p.shape)+1j*rng.normal(size=p.shape))*np.exp(-.7*p.nocc)[:,None,None]*np.exp(-.6*np.array([5-bin(h).count('1') for h in p.hs]))[None,None,:]).ravel()
for law,T in (('cos',.25),('cos',.5),('sq',.5),('sq',1.),('cos',1.)):
    t0=time.time(); E,v,n=lanczos(p,p.op(T,3.,law,tp=tp),v); print("five corners %s t' %+.2f at most %d ends %s T %.2f level %.5f right sort %.4f  (%d steps, %.0f s)"%(sys.argv[1],tp,mx,law,T,E,1-p.share(v).mean(),n,time.time()-t0),flush=True)
