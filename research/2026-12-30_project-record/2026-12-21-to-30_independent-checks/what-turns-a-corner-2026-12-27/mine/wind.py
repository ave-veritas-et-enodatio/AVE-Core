"""157k: very many kinds, each feels the corners through their mean. A dial (unit 4-vector q) for each port. Corner under pulls h_a: best win = sum of singular values of (h_a q_a), mean of crossing a = q_a . W_a, W = U V^T.
Seam strength = |m_i m_j| x (best ring sign). E a kind = free ends at these strengths + k sum (1 - q0)."""
from ff import *
def nets(nm):
    if nm=='box': return FF(*ports(2,(0,0,1,1)),tp=-.75)
    if nm=='eight': 
        S=[(i,4+(i^k),k,k) for i in range(4) for k in range(4)]; return FF(8,S,[tet]*4+[-tet]*4,tp=-.75)
    if nm in('five','fiveown'):
        N,S,t,C=five(nm=='fiveown'); return FF(N,S,t,carr=C,tp=.75)
    if nm[:7]=='diamond':
        L=int(nm[7:]); ix={c:i for i,c in enumerate(itertools.product(range(L),repeat=3))}; M=len(ix); S=[]
        for c in ix:
            for a in range(4):
                d=list(c)
                if a: d[a-1]=(d[a-1]-1)%L
                S.append((ix[c],M+ix[tuple(d)],a,a))
        return FF(2*M,S,[tet]*M+[-tet]*M,tp=-.75)
def bestsigns(f,rng,tries=6):
    NS=len(f.seams); b=(9,None)
    for t in range(tries):
        s=np.ones(NS) if t==0 else rng.choice([-1.,1.],NS); e=f.E(s); ch=1
        while ch:
            ch=0
            for k in rng.permutation(NS):
                s[k]*=-1; g=f.E(s)
                if g<e-1e-9: e=g; ch=1
                else: s[k]*=-1
        if e<b[0]-1e-9 : b=(e,s.copy())
    return b
DET=None   # +1/-1: hand that the ring signs ask for at every corner, None: either
def scf(f,sg,q,m,steps=60,tol=1e-9,mix=.6):
    """lowest state of ends + corners for given dials; m[c,a] means"""
    NC=f.NC; last=9
    for it in range(steps):
        kap=np.array([m[i,a]*m[j,b] for i,j,a,b in f.seams]); e,g=f.E(kap*sg,True); g=g*sg   # dE/dkappa (<0)
        h=np.zeros((NC,4))
        for (i,j,a,b),z in zip(f.seams,g): h[i,a]+=-z*m[j,b]; h[j,b]+=-z*m[i,a]
        W=np.zeros((NC,4,4)); mn=np.zeros((NC,4))
        for c in range(NC):
            M=(h[c][:,None]+1e-12)*q[c]; U,S,V=np.linalg.svd(M)
            if DET is not None and np.linalg.det(U@V)*DET<0: U[:,3]*=-1
            W[c]=U@V; mn[c]=(W[c]*q[c]).sum(1)
        if abs(e-last)<tol and np.abs(mn-m).max()<1e-5: break
        last=e; m=mix*mn+(1-mix)*m
    return e,m,h,W
def run(f,sg,q,k=0.,free=None,steps=400,rate=.6,seeds=3,rng=None,verbose=0,mstart=None):
    """dials follow their pull; free: corners whose dials may move; every step the state is followed (m kept) and now and then searched anew"""
    NC=f.NC; e0=np.array([1.,0,0,0]); free=range(NC) if free is None else free; best=None
    if mstart is None:
        for z in range(seeds):
            m=np.full((NC,4),.6)+.4*rng.random((NC,4))*(z>0); r=scf(f,sg,q,m,120)
            if best is None or r[0]<best[0]-1e-9: best=r
    else: best=scf(f,sg,q,mstart,120)
    e,m,h,W=best; tr=[]
    for st in range(steps):
        mv=0
        for c in free:
            for a in range(4):
                pull=h[c,a]*W[c,a]+k*e0; p=pull-(pull@q[c,a])*q[c,a]; mv=max(mv,np.linalg.norm(p)); n=q[c,a]+rate*p; q[c,a]=n/np.linalg.norm(n)
        e,m,h,W=scf(f,sg,q,m,8); tot=e+k*(1-q[...,0]).sum(); tr.append(tot)
        if verbose and st%verbose==0: print("   step",st,"level a corner %.5f"%(tot/NC),"largest pull %.4f"%mv,flush=True)
        if mv<1e-4 and st>20: break
    return tot,e,m,h,W,q,st
def gram(q): return np.array([np.abs(z@z.T-np.eye(4)).max() for z in q])
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
    for nm in sys.argv[1].split(','):
        f=nets(nm); ex,sg=bestsigns(f,rng); NC=f.NC
        for start in ('nearly none','by lot'):
            for z in range(3):
                q=np.zeros((NC,4,4)); q[...,0]=1; q+=(.03 if start=='nearly none' else 9)*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True)
                t,e,m,h,W,q,st=run(f,sg,q,rng=rng); print("%s, %d corners, start %s: ends at %.5f a corner after %d steps, ends that exclude %.5f; worst product of two dials %.4f; smallest mean %.4f"%(nm,NC,start,e/NC,st,ex/NC,gram(q).max(),np.abs(m).min()),flush=True)
