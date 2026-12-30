"""Own code, after the seal. Eight corners of the net of four ports in its cube (flat space, no two seams between the same two corners): some corners right (half a unit, ports a third of a turn
about their own seams), the others plain (+ - -). Ring signs: best of all 512, for each set of right corners. usage: eight.py ends eta set ... (set: e.g. none 0 01 04 0145 all)"""
import sys,time,os; from ed import *
class W8(Way):
    def __init__(s,N,a,b,c,eta,most):
        s.N,s.a,s.b,s.c,s.eta=N,a,b,c,eta
        em=[4*i+m for i in range(N) for m in (0,1)]; pm=[4*i+m for i in range(N) for m in (2,3)]; L=[]
        for k in range(most//2+1):
            A=np.array([sum(1<<x for x in q) for q in itertools.combinations(em,k)],dtype=np.int64); B=np.array([sum(1<<x for x in q) for q in itertools.combinations(pm,k)],dtype=np.int64); L.append((A[:,None]+B[None]).ravel())
        s.st=np.sort(np.concatenate(L)); s.D=len(s.st); s.num=sum(((s.st>>k)&1) for k in range(4*N)).astype(float)
def cube():
    A=[(0,0,0),(0,2,2),(2,0,2),(2,2,0)]; w=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]; B=[tuple((x+1)%4 for x in a) for a in A]; S=[]
    for i,a in enumerate(A):
        for d in w: S.append((i,4+B.index(tuple((x+y)%4 for x,y in zip(a,d))),np.array(d)/np.sqrt(3)))
    assert len({(i,j) for i,j,_ in S})==16; return 8,S
def third(n,ang=2*np.pi/3): return np.cos(ang/2)*np.eye(2)-1j*np.sin(ang/2)*np.tensordot(n,sig,1)
class Eight:
    def __init__(s,most,eta,t=.75,x=3.):
        s.N,s.S=cube(); s.w=W8(s.N,1,-1,-1,eta,most); s.K=[s.w.seam(i,j,n,t).tocsr() for i,j,n in s.S]; s.P=x*s.w.num
        s.par=[sum((s.w.st>>(4*i+m))&1 for m in range(4))&1 for i in range(s.N)]; s.D=s.w.D
    def ready(s,R,ang=2*np.pi/3):
        s.R=list(R); s.d=1<<len(R); s.pieces=[]; s.free=[]
        for l,(i,j,n) in enumerate(s.S):
            if i not in s.R and j not in s.R: s.free.append(l); continue
            for pi in ((0,1) if i in s.R else (None,)):
                for pj in ((0,1) if j in s.R else (None,)):
                    k=np.ones(s.D,bool)
                    if pi is not None: k&=s.par[i]==pi
                    if pj is not None: k&=s.par[j]==pj
                    B=np.eye(1)
                    for c in s.R:
                        u=np.eye(2)
                        if c==i: u=third(n,ang); u=u.conj().T if pi else u
                        if c==j: u=third(-n,ang); u=u.conj().T if pj else u
                        B=np.kron(B,u)
                    s.pieces.append((l,(s.K[l]@sp.diags(k.astype(float))).tocsr(),B))
        return s
    def level(s,g,tol=1e-6,v0=None):
        n=s.D*s.d; H0=sum((g[l]*s.K[l] for l in s.free),sp.csr_matrix((s.D,s.D),dtype=complex)).tocsr()+sp.diags(s.P)
        def mv(v):
            X=v.reshape(s.D,s.d); o=H0@X
            for l,K,B in s.pieces: o=o+g[l]*((K@X)@B.T)
            return o.ravel()
        if v0 is None: r=np.random.default_rng(1); v0=((r.normal(size=(s.D,s.d))+1j*r.normal(size=(s.D,s.d)))/(1+s.P[:,None])**2).ravel()
        w,v=sla.eigsh(sla.LinearOperator((n,n),matvec=mv,dtype=complex),k=1,which='SA',tol=tol,v0=v0,ncv=20); s.v=v[:,0]; return w[0]
def patterns(S,N):
    tree=set(); seen={0}
    while len(seen)<N:
        for l,q in enumerate(S):
            if (q[0] in seen)!=(q[1] in seen): tree.add(l); seen|={q[0],q[1]}
    free=[l for l in range(len(S)) if l not in tree]
    for bits in itertools.product((1,-1),repeat=len(free)):
        g=np.ones(len(S)); g[free]=bits; yield tuple(int(x) for x in g)
if __name__=="__main__":
    most,eta=int(sys.argv[1]),int(sys.argv[2]); t0=time.time(); small=Eight(4,eta); big=Eight(most,eta) if most>4 else small
    for name in sys.argv[3:]:
        R=[] if name=='none' else list(range(8)) if name=='all' else [int(c) for c in name]
        if len(R)<=2: pat=list(patterns(small.S,8))
        small.ready(R)
        if len(R)>2:       # half units find their own ring signs among right corners; start from the best for two and go down by single seams
            g=best2; e=small.level(g,1e-4); go=True
            while go:
                go=False
                for l in range(16):
                    h=list(g); h[l]*=-1; f=small.level(tuple(h),1e-4)
                    if f<e-1e-3: e,g,go=f,tuple(h),True
            tab=[(e,g)]
        else:
            tab=[]
            for q,g in enumerate(pat): tab.append((small.level(g,1e-3),g))
            tab.sort(); best2=tab[0][1]
        lv=[e for e,_ in tab]; near=[tab[0]]
        for e,g in tab[1:]:
            if all(abs(e-z[0])>2e-3 for z in near): near.append((e,g))
        small_best=min(small.level(g) for _,g in near[:3]); out=small_best
        if most>4 and len(R)<=2:
            big.ready(R); out=min(big.level(g,1e-5) for _,g in near[:3])
        print(name,'eta',eta,'at most 4 ends: best %.5f'%small_best,'next classes',np.round([e for e,_ in near[1:3]],4),'| at most',most,'ends: %.5f'%out,'signs',near[0][1],'%d s'%(time.time()-t0),flush=True)
