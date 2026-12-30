"""New corners (157i), second program: K kinds, any spin carriage, any set of sorts, standing ends of other kinds."""
import numpy as np, ctypes, sys, itertools, time
from scipy.sparse.linalg import LinearOperator, eigsh, cg, minres
from nc import corner_table, cost, tet, sig, isy, turn
lib2=ctypes.CDLL('/home/user/audit34/mine/libnk.so'); P=lambda a:a.ctypes.data_as(ctypes.c_void_p); I2=np.eye(2,dtype=complex)
class PK:
    def __init__(s,NC,seams,tips,carr=None,quarter=False,K=1,Q=(0,),mx=99,bg=0):
        """seams (i,j,ai,aj); tips[c][slot] outward unit vectors in the corner's own frame; carr[e]: spin carried i->j; quarter: a crossing i->j counts i, back -i (needed where rings are odd)"""
        s.NC,s.K,s.NS,s.bg,s.seams=NC,K,len(seams),bg,seams; NS=s.NS; seen={0}; tree=set(); ch=True
        while ch:
            ch=False
            for q,(i,j,ai,aj) in enumerate(seams):
                if (i in seen)!=(j in seen): seen|={i,j}; tree.add(q); ch=True
        s.bit=np.full(NS,-1,np.int32); k=0
        for q in range(NS):
            if q not in tree: s.bit[q]=k; k+=1
        s.nb=k; s.seamof=np.zeros((NC,4),np.int32)
        for q,(i,j,ai,aj) in enumerate(seams): s.seamof[i,ai]=q; s.seamof[j,aj]=q
        inc=np.zeros((NC,NS),int)
        for q,(i,j,_,_) in enumerate(seams): inc[i,q]+=1; inc[j,q]+=1
        nt=[q for q in range(NS) if q not in tree]
        def solve(par,base):
            x=base; need=[(par>>c&1)^(sum(base>>q&1 for q in range(NS) if inc[c,q])&1) for c in range(NC)]; left=set(tree)
            while left:
                for c in range(NC):
                    l=[q for q in left if inc[c,q]]
                    if len(l)==1:
                        q=l[0]
                        if need[c]: x|=1<<q; i,j=seams[q][:2]; need[i]^=1; need[j]^=1
                        left.discard(q)
            assert not any(need); return x
        z0={par:solve(par,0) for par in range(1<<NC) if bin(par).count('1')%2==0}; cyc=[solve(0,1<<q) for q in nt]
        s.lit=np.zeros((1<<NC,1<<k),np.uint32)
        for par in z0:
            r=np.array([z0[par]],np.uint32)
            for y in cyc: r=np.concatenate([r,r^np.uint32(y)])
            s.lit[par]=r
        B=4*K; mE=sum(3<<(4*k) for k in range(K))
        # ends: build corner by corner, kinds' charges kept
        lst=[((),(0,)*K,0)]; one=[]
        for o in range(1<<B): one.append((o,tuple(bin(o>>(4*k)&3).count('1')-bin(o>>(4*k)&12).count('1') for k in range(K)),bin(o).count('1')))
        cur={(0,)*(K+1):[0]}
        for c in range(NC):
            nx={}
            for (key,vals) in cur.items():
                for o,q,n in one:
                    m=key[-1]+n
                    if m>mx: continue
                    nk=tuple(a+b for a,b in zip(key[:-1],q))+(m,); nx.setdefault(nk,[]).append(np.asarray(vals,np.int64)|(o<<(B*c)))
            cur={a:np.concatenate([np.atleast_1d(z) for z in b]) for a,b in nx.items()}
        tot=[v for a,v in cur.items() if a[:-1]==tuple(Q)]; s.occ=np.sort(np.concatenate(tot)).astype(np.int64)
        s.nocc=np.array([bin(int(o)).count('1') for o in s.occ])
        s.si,s.sj,s.ai,s.aj=[np.array([q[z] for q in seams],np.int32) for z in range(4)]
        s.eps=np.zeros((NC,4,16),np.int8); s.f=np.zeros((NC,16))
        for c in range(NC): s.eps[c],s.f[c]=corner_table(np.asarray(tips[c]))
        C=[I2]*NS if carr is None else carr; ph=1j if quarter else 1.; s.st=np.array([ph*c for c in C],complex)
        pm=[]
        for e,(i,j,a,b) in enumerate(seams):
            ns=np.tensordot(tips[i][a],sig,1); D=ns@C[e].conj().T@isy; D2=C[e]@ns@isy; pm.append([-1j*D,-1j*D2] if quarter else [D,-D2])
        s.pm=np.array(pm,complex); s.sorts(range(1<<NC))
    def sorts(s,hs):
        s.hs=np.array(list(hs),np.int32); s.nh=len(s.hs); s.hpos=np.full(1<<s.NC,-1,np.int32); s.hpos[s.hs]=np.arange(s.nh); s.shape=(len(s.occ),1<<s.nb,s.nh); s.dim=int(np.prod(s.shape)); return s
    def op(s,T,x,law='cos',t=.75,tp=None,lam=0.,shift=0.):
        """lam: is taken off for every corner of the plain sort (for the limit)"""
        a,b=cost(T,law)(s.f); a=np.ascontiguousarray(a); b=np.ascontiguousarray(b); tp=t if tp is None else tp
        wF=np.array([-lam*(s.NC-bin(h).count('1'))-shift for h in s.hs],float)
        def g(v):
            v=np.ascontiguousarray(np.asarray(v).ravel(),dtype=complex); w=np.empty_like(v)
            lib2.mv(s.NC,s.K,s.NS,P(s.si),P(s.sj),P(s.ai),P(s.aj),P(s.bit),s.nb,ctypes.c_long(len(s.occ)),P(s.occ),None,P(s.lit),P(s.eps),P(s.seamof),P(a),P(b),P(wF),P(s.pm),P(s.st),
                    s.nh,P(s.hs),P(s.hpos),s.bg,ctypes.c_double(x),ctypes.c_double(t),ctypes.c_double(tp),P(v),P(w)); return w
        return LinearOperator((s.dim,s.dim),matvec=g,dtype=complex)
    def low(s,T,x,law='cos',k=1,v0=None,tol=1e-6,ncv=None,seed=3,**kw):
        A=s.op(T,x,law,**kw); rng=np.random.default_rng(seed)
        if v0 is None: v0=(rng.normal(size=s.shape)+1j*rng.normal(size=s.shape))*np.exp(-.7*s.nocc)[:,None,None]
        w,v=eigsh(A,k=k,which='SA',tol=tol,v0=v0.ravel(),ncv=ncv or max(16,3*k)); o=np.argsort(w); return w[o],v[:,o]
    def share(s,v):
        p=(abs(v.reshape(s.shape))**2).sum((0,1)); return np.array([p[(s.hs>>c&1)==0].sum() for c in range(s.NC)])
def ports(cells,shift):
    S=[(c,cells+(c+shift[a])%cells,a,a) for c in range(cells) for a in range(4)]; return 2*cells,S,[tet]*cells+[-tet]*cells
def qm(a,b): return np.concatenate([[a[0]*b[0]-a[1:]@b[1:]],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])])
def qc(a): return np.concatenate([[a[0]],-a[1:]])
def five(own=True):
    """five corners, all joined: the regular simplex on the three-sphere. own: spin carried without torsion; else one frame"""
    q=[np.array([1.,0,0,0])]+[np.concatenate([[-.25],np.sqrt(15)/4*m]) for m in tet]; S=[]; tips=[[None]*4 for _ in range(5)]; n=[0]*5; C=[]; th=np.arccos(-.25)
    for i,j in itertools.combinations(range(5),2):
        d=qm(qc(q[i]),q[j]); u=d[1:]/np.linalg.norm(d[1:]); S.append((i,j,n[i],n[j])); tips[i][n[i]]=u; tips[j][n[j]]=-u; n[i]+=1; n[j]+=1
        C.append(np.cos(th/2)*I2+1j*np.sin(th/2)*np.tensordot(u,sig,1) if own else I2)
    return 5,S,[np.array(t) for t in tips],C
if __name__=="__main__":
    b=PK(*ports(2,(0,0,1,1)),mx=4)
    for h,want in ((15,-5.70150356),(0,-5.01514109)): print(h,b.sorts([h]).low(0,3.)[0],want)
    b.sorts(range(16)); print("T .3",b.low(.3,3.)[0],"want -5.13344")
    for own in (True,False):
        N,S,t,C=five(own); p=PK(N,S,t,carr=C,quarter=True,mx=4); r=np.random.default_rng(1); p.sorts([31]); u,v=[r.normal(size=p.dim)+1j*r.normal(size=p.dim) for _ in 'ab']; A=p.op(0,3.); print("five own",own,"dim",p.dim,"herm",abs(np.vdot(u,A@v)-np.conj(np.vdot(v,A@u))))
        for tp in (.75,-.75): print("  all right",p.sorts([31]).low(0,3.,tp=tp)[0],"all plain",p.sorts([0]).low(0,3.,tp=tp)[0],"one right",p.sorts([1]).low(0,3.,tp=tp)[0],"one wrong",p.sorts([30]).low(0,3.,tp=tp)[0],flush=True)
