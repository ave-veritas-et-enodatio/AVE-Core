"""157j: bodies tied to each other by strings along the seams (T), to something fixed (T0, a corner), one corner coming in (strength of its seams). Exact on small closed pieces."""
from nk import *
libj=ctypes.CDLL('/home/user/audit34/mine/libnj.so')
def places(tips):
    q=[turn(n) for n in tips]; R0=[]
    for L in range(16):
        R=np.eye(2,dtype=complex); k=0
        for a in range(len(q)):
            if L>>a&1: R=(q[a] if k%2==0 else q[a].conj().T)@R; k+=1
        R0.append(R)
    return R0
class PJ(PK):
    def __init__(s,NC,seams,tips,**kw):
        PK.__init__(s,NC,seams,tips,**kw); s.w=[places(t) for t in tips]; full=15
        s.dot=np.array([[[np.trace(s.w[i][a].conj().T@s.w[j][b]).real/2 for b in range(16)] for a in range(16)] for i,j,_,_ in seams])
        s.r=np.array([[round((np.trace(s.w[c][15-L].conj().T@s.w[c][L]).real/2)) for L in range(16)] for c in range(NC)])
        assert (abs(s.r)==1).all()
    def flipall(s,v):
        """all seams flipped, bodies left as they are"""
        v=v.reshape(s.shape); out=np.empty_like(v); allm=(1<<s.NS)-1
        if getattr(s,"_fanh",None)!=tuple(s.hs):
            s._fa={}; s._fanh=tuple(s.hs)
            for par in range(1<<s.NC):
                if bin(par).count('1')&1: continue
                pos={int(z):k for k,z in enumerate(s.lit[par])}; idx=np.array([pos[int(z)^allm] for z in s.lit[par]]); sg=np.ones((len(idx),s.nh))
                for n,z in enumerate(s.lit[par]):
                    for c in range(s.NC):
                        L=sum((int(z)>>int(s.seamof[c,a])&1)<<a for a in range(4))
                        if s.r[c][L]<0: sg[n]*=np.where(s.hs>>c&1,-1,1)
                s._fa[par]=(idx,sg)
            B=4*s.K; M=(1<<B)-1
            s._par=np.array([sum((bin(int(o)>>(B*c)&M).count('1')&1)<<c for c in range(s.NC))^s.bg for o in s.occ])
        for par,(idx,sg) in s._fa.items():
            m=np.nonzero(s._par==par)[0]
            if len(m): out[np.ix_(m,idx)]=v[m]*sg[None]
        return out.ravel()
    def opj(s,x=3.,T=0.,T0=0.,law='cos',gs=None,t=.75,tp=None,lit=None,fa=0,pen=30.):
        """T a string (number or one for each seam), T0 a corner to something fixed (number or one a corner), gs strength of each seam; fa=+1/-1 keeps to one half of 'all seams flipped'"""
        tp=t if tp is None else tp; T0=np.broadcast_to(np.asarray(T0,float),(s.NC,)); Ts=np.broadcast_to(np.asarray(T,float),(s.NS,)); gs=np.ascontiguousarray(np.broadcast_to(np.asarray(1. if gs is None else gs,float),(s.NS,)))
        a,b=cost(1.,law)(s.f); a=np.ascontiguousarray(a*T0[:,None]); b=np.ascontiguousarray(b*T0[:,None]); e,o=cost(1.,law)(s.dot); e=np.ascontiguousarray(e*Ts[:,None,None]); o=np.ascontiguousarray(o*Ts[:,None,None]); wF=np.zeros(s.nh); on=int(np.any(Ts!=0))
        def g(v):
            v=np.ascontiguousarray(np.asarray(v).ravel(),dtype=complex); w=np.empty_like(v)
            libj.mv(s.NC,s.K,s.NS,P(s.si),P(s.sj),P(s.ai),P(s.aj),P(s.bit),s.nb,ctypes.c_long(len(s.occ)),P(s.occ),None,P(s.lit),P(s.eps),P(s.seamof),P(a),P(b),P(e),P(o),P(gs),on,P(wF),P(s.pm),P(s.st),
                    s.nh,P(s.hs),P(s.hpos),s.bg,ctypes.c_double(x),ctypes.c_double(t),ctypes.c_double(tp),P(v),P(w))
            if fa: w+=pen/2*(v-fa*s.flipall(v))
            return w
        return LinearOperator((s.dim,s.dim),matvec=g,dtype=complex)
    def lowj(s,k=1,v0=None,tol=1e-6,ncv=None,seed=3,**kw):
        A=s.opj(**kw); rng=np.random.default_rng(seed)
        if v0 is None: v0=(rng.normal(size=s.shape)+1j*rng.normal(size=s.shape))*np.exp(-.7*s.nocc)[:,None,None]
        v0=v0.ravel()
        if kw.get('fa'): v0=v0+kw['fa']*s.flipall(v0)
        w,v=eigsh(A,k=k,which='SA',tol=tol,v0=v0,ncv=ncv or max(16,3*k+4)); q=np.argsort(w); return w[q],v[:,q]
    def rest(s):
        """all seams dark, all bodies at rest, no ends"""
        v=np.zeros(s.shape,complex); i=np.nonzero(s.occ==0)[0][0]; n=[k for k,z in enumerate(s.lit[0]) if z==0][0]; v[i,n,:]=1/np.sqrt(s.nh); return v.ravel()
if __name__=="__main__":
    rng=np.random.default_rng(1)
    p=PJ(*ports(2,(0,0,1,1)),mx=2)
    u,v=[rng.normal(size=p.dim)+1j*rng.normal(size=p.dim) for _ in 'ab']; Z=lambda A:A@v
    A=p.opj(T=.4,T0=.3,tp=-.75); print("dim",p.dim,"hermitian",abs(np.vdot(u,A@v)-np.conj(np.vdot(v,A@u))))
    print("flip-all squares to 1",abs(p.flipall(p.flipall(v))-v).max(),"commutes",abs(p.flipall(A@v)-A@p.flipall(v)).max())
    B=p.op(.3,3.,tp=-.75); C=p.opj(T0=.3,tp=-.75); print("same as before with ties to something fixed",abs(B@v-C@v).max())
    # product of all sorts kept with strings only
    S=p.opj(T=.4,tp=-.75); sg=np.array([(-1)**bin(h).count('1') for h in p.hs]); f=lambda z:(z.reshape(p.shape)*sg).ravel(); print("product of all sorts kept, strings only",abs(f(S@v)-S@f(v)).max(),"with ties",abs(f(A@v)-A@f(v)).max())
    N,Se,t,Ca=five(False); q=PJ(N,Se,t,carr=Ca,quarter=True,mx=2); v=rng.normal(size=q.dim)+1j*rng.normal(size=q.dim); A=q.opj(T=.4,T0=.3); print("five corners dim",q.dim,"flip-all commutes",abs(q.flipall(A@v)-A@q.flipall(v)).max())
