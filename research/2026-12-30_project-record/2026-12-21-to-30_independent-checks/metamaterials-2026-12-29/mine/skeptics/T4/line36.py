# T4 point 1: counts of a linear, local, instant line, by own sum. metric (-+++)
import numpy as np, itertools
rng=np.random.default_rng(1)
P=list(itertools.combinations(range(4),2)); g=np.diag([-1.,1,1,1])
def perm_sign(p):
    s=1;p=list(p)
    for i in range(4):
        for j in range(i+1,4):
            if p[i]>p[j]: s=-s
            if p[i]==p[j]: return 0
    return s
eps=np.array([[perm_sign(a+b) for b in P] for a in P],float)       # the twist, 6x6, symmetric
sym=np.eye(36).reshape(36,6,6)
S=[m for m in sym+sym.transpose(0,2,1)]; A=[m for m in sym-sym.transpose(0,2,1)]
rk=lambda L:np.linalg.matrix_rank(np.array([x.ravel() for x in L]))
print("symmetric",rk(S),"of which twist 1, so principal",rk(S)-1,"; antisymmetric (gain/loss)",rk(A))
G6=np.array([[g[a,c]*g[b,d]-g[a,d]*g[b,c] for (c,d) in P] for (a,b) in P])     # chi0^{ab cd}
def full(chi):
    X=np.zeros((4,4,4,4))
    for i,(a,b) in enumerate(P):
        for j,(c,d) in enumerate(P):
            v=chi[i,j]; X[a,b,c,d]=v;X[b,a,c,d]=-v;X[a,b,d,c]=-v;X[b,a,d,c]=v
    return X
# first order: 2x2 block on light's two sideways waves, chi^{a c b d} q_c q_d
def block(chi,n):
    q=np.array([-1,*n]); t=np.linalg.svd(n[None,:])[2][1:]          # two sideways directions
    e=np.zeros((2,4)); e[:,1:]=t
    return np.einsum('ia,acbd,c,jb,d->ij',e,full(chi),q,e,q)
dirs=[v/np.linalg.norm(v) for v in rng.normal(size=(40,3))]
def rows(basis,what):
    out=[]
    for m in basis:
        r=[]
        for n in dirs:
            B=block(m,n)
            r+= {'split':[B[0,0]-B[1,1],B[0,1]+B[1,0]],'gain':[B[0,1]-B[1,0]],'all':list(B.ravel())}[what]
        out.append(r)
    return np.linalg.matrix_rank(np.array(out),tol=1e-9)
print("lossless 21: directions of change that split the two waves:",rows(S,'split'),"-> left without splitting:",21-rows(S,'split'))
print("  of those, change some pace:",rows(S,'all')-rows(S,'split'),"-> invisible to pace:",21-rows(S,'all'),"(ohms, twist)")
print("antisymmetric 15: show as gain/loss at first order:",rows(A,'all'),"of 15 (block is purely antisymmetric: one hand grows, one fades):",rows(A,'gain'))
# work done over a closed small cycle: antisymmetric part and only it does net work
def cyc(chi,N=2000):
    th=np.linspace(0,2*np.pi,N,endpoint=False); u,v=rng.normal(size=6),rng.normal(size=6)
    F=np.outer(np.cos(th),u)+np.outer(np.sin(th),v); dF=-np.outer(np.sin(th),u)+np.outer(np.cos(th),v)
    return np.sum((F@chi.T)*dF)*2*np.pi/N
s0=sum(rng.normal()*m for m in S); a0=sum(rng.normal()*m for m in A)
print("net work round a closed cycle: symmetric %.1e, antisymmetric %.3f"%(cyc(s0),cyc(a0)))
# counterexample: chi = vacuum + x * u (outer) v, u=l^m, v=l^n, l null, m,n across and square to each other
l=np.array([1.,0,0,1]); m=np.array([0,1.,0,0]); n=np.array([0,0,1.,0])
wed=lambda a,b:np.array([a[i]*b[j]-a[j]*b[i] for (i,j) in P])
u,v=wed(l,m),wed(l,n)
def waves(chi,k):
    X=full(chi); I=np.eye(4)
    # M(w)=X^{a c b d}q_c q_d, gauge A_0=0, use equations a=1..3: M2 w^2+M1 w+M0
    def M(w):
        q=np.array([-w,*k]); return np.einsum('acbd,c,d->ab',X,q,q)[1:,1:]
    M0=M(0);Mp=M(1);Mm=M(-1);M2=(Mp+Mm)/2-M0;M1=(Mp-Mm)/2
    iM=np.linalg.inv(M2); C=np.block([[np.zeros((3,3)),np.eye(3)],[-iM@M0,-iM@M1]])
    ev=np.linalg.eigvals(C); out=[]
    r=[]
    for w in (np.linalg.norm(k),-np.linalg.norm(k)):
        s=np.linalg.svd(M(w))[1]; r.append(int(np.sum(s<1e-9*s[0])))
    return ev,r
for name,chi in (("vacuum",G6),("vacuum+0.4 u v (sym+antisym)",G6+0.4*np.outer(u,v)),("its lossless half alone",G6+0.2*(np.outer(u,v)+np.outer(v,u))),("its gain half alone",G6+0.2*(np.outer(u,v)-np.outer(v,u)))):
    sp=0;im=0;cnt=set()
    for d in dirs:
        ev,r=waves(chi,d); w=ev[np.abs(ev)>1e-3]; sp=max(sp,np.max(np.abs(np.abs(w)-1)));im=max(im,np.max(np.abs(w.imag)));cnt.add(tuple(r))
    print("%-32s largest pace off 1: %.1e, growth %.1e, steady waves each way %s"%(name,sp,im,cnt))
