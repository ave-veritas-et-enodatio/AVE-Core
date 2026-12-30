"""closed nets, corner 0 the new body, others right or plain. usage: closed2.py box|five others most J2 T k Jlist seed"""
import time; from rotor import *; from run_star import follow, overlaps; from closed import box
import closed
def qc(a): return np.r_[a[0],-a[1:]]
def five():
    q=[np.array([1.,0,0,0])]+[np.r_[-.25,np.sqrt(15)/4*m] for m in tetra]; th=np.arccos(-.25); S=[]
    for i,j in itertools.combinations(range(5),2):
        d=qmul(qc(q[i]),q[j]); u=d[1:]/np.linalg.norm(d[1:]); S.append((i,j,u,np.cos(th/2)*np.eye(2)+1j*np.sin(th/2)*np.tensordot(u,sig,1)))
    return 5,S
def seam(W,i,j,u,C,t,quarter):
    ns=np.tensordot(u,sig,1); D=ns@C.conj().T@isy; D2=C@ns@isy; f,a,b=(1j,-1j,-1j) if quarter else (1,1,-1); K=sp.csr_matrix((W.D,W.D),dtype=complex)
    for x in (0,1):
        for y in (0,1):
            if abs(C[y,x])>1e-14:
                for o in (0,2): K=K+W.term([(j,o+y,1),(i,o+x,-1)],-t*f*C[y,x]*(1 if o==0 else W.eta))
            K=K+W.term([(i,x,1),(j,2+y,1)],a*D[x,y])+W.term([(j,x,1),(i,2+y,1)],b*D2[x,y])
    return (K+K.getH()).tocsr()
class Closed(Net):
    def __init__(s,kind,others,rot,most,signs=None,chir=1,t=.75,x=3.,eta=1):
        if kind=='box': N,S,_=box(); S=[(i,j,u,np.eye(2)) for i,j,u in S]; quarter=False
        else: N,S=five(); quarter=others.endswith('q')
        s.N,s.rot=N,rot; W=Way(N,*((1,-1,-1) if others.startswith('plain') else (-1,-1,-1)),eta=eta); keep=W.num<=most; W.st=W.st[keep]; W.D=len(W.st); W.num=W.num[keep]; s.D=W.D
        K=[seam(W,*q,t,quarter) for q in S]; H0=sp.diags(x*W.num).tocsr().astype(complex); s.S=S; s.K=K; s.P=H0
        s.kap=[np.eye(1)]*4 if others.startswith('plain') else [Q4[0]]+[chir*Q4[k].conj() if k==3 else Q4[k].conj() for k in (1,2,3)]
        s.M=len(s.kap[0]); s.R=s.M*rot.d; par=np.zeros(W.D,int)
        for m in range(4): par^=(W.st>>m)&1
        s.ev=sp.diags((par==0).astype(float)); s.set(np.ones(len(S)) if signs is None else signs)
    def set(s,g):
        s.g=np.array(g,float); s.port=[(a*k@s.ev).tocsr() for a,k,q in zip(s.g,s.K,s.S) if q[0]==0]; s.H0=(s.P+sum((a*k for a,k,q in zip(s.g,s.K,s.S) if q[0]!=0),0*s.P)).tocsr(); return s
def patterns(S,N):
    tree=set(); seen={0}
    while len(seen)<N:
        for l,q in enumerate(S):
            if (q[0] in seen)!=(q[1] in seen): tree.add(l); seen|={q[0],q[1]}
    free=[l for l in range(len(S)) if l not in tree]
    for bits in itertools.product((1,-1),repeat=len(free)):
        g=np.ones(len(S)); g[free]=bits; yield g
def best_signs(n):      # exact rule everywhere
    o=[]
    for g in patterns(n.S,n.N):
        H=n.P+sum(a*k for a,k in zip(g,n.K)); o.append((low(H.tocsr(),1,tol=1e-6)[0],tuple(int(a) for a in g)))
    return sorted(o)
thirds=[turn(n,2*np.pi/3) for n in tetra]; back=[turn(n,-2*np.pi/3) for n in tetra]; none=[turn((0,0,1),0)]*4
def ready(kind,most,J2,others='right'):
    """others right: ring signs best, chirality such that turns forward by thirds are the right ones"""
    n=Closed(kind,others,Rotor(1),most); b=best_signs(n); g=b[0][1]
    for chir in (1,-1):
        m=Closed(kind,others,Rotor(1),most,g,chir); a=[m.low(q,0,0)[0][0] for q in (thirds,back,none)]
        if abs(a[0]-b[0][0])<1e-4: break
    print(kind,others,'most',most,'exact everywhere',b[0],'next',round(b[1][0],5),'chir',chir,'thirds/back/none',np.round(a,5),flush=True); assert abs(a[0]-b[0][0])<1e-4
    return Closed(kind,others,Rotor(J2),most,g,chir),b[0][0]
if __name__=="__main__":
    kind,others,most,J2,T,k=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); rng=np.random.default_rng(int(sys.argv[8]) if len(sys.argv)>8 else 0); t0=time.time()
    if others.startswith('right'): n,_=ready(kind,most,J2,others)
    else:
        n=Closed(kind,others,Rotor(0),most); o=sorted((n.set(g).low(none,0,0)[0][0],tuple(int(a) for a in g)) for g in patterns(n.S,n.N)); print(kind,others,'plain everywhere, best ring signs',o[0],flush=True); n=Closed(kind,others,Rotor(J2),most,o[0][1])
    print('states',n.D*n.R,'gears up to',J2/2,'T',T,'k',k,flush=True)
    for J in map(float,sys.argv[7].split(',')):
        a=n.low(none,J,T)[0][0]; b,V=n.low(thirds,J,T); start=[turn(rng.normal(size=3),np.radians(10*rng.random())) for _ in range(4)]
        E,q,v,z,gm=follow(n,start,J,T,k)
        print('J %.3f no turn %.5f thirds %.5f (gears %s) | from nearly none: %.5f, %d rounds, pull %.4f, turns %s, largest overlap %.3f, gears %s | %d s'%(J,a,b[0]+4*k/2,np.round(n.gears(V[:,0]),2),E,z,gm,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]).astype(int),abs(overlaps(q)).max(),np.round(n.gears(v),2),time.time()-t0),flush=True)
