"""157k part 4: ONE kind, worked in full. Ends (never two alike at a corner, minus or plus for unlike ends at one corner) x a half unit at each corner.
Crossing out of an even corner: q0+i q.s, out of an odd one: q0-i q.s. Dials q[corner,port] follow their pull."""
from nk import *
import scipy.sparse as sp
class OneK:
    def __init__(s,NC,seams,tips,carr=None,quarter=False,tp=.75,t=.75,x=3.,mx=4,Q=0,plus=False):
        s.NC,s.seams=NC,seams; C=[I2]*len(seams) if carr is None else carr; ph=1j if quarter else 1.
        occ=[]
        def rec(c,o,ne,np_):
            if ne+np_>mx: return
            if c==NC:
                if ne-np_==Q: occ.append(o)
                return
            for z in range(16): rec(c+1,o|(z<<(4*c)),ne+bin(z&3).count('1'),np_+bin(z&12).count('1'))
        rec(0,0,0,0); s.occ=np.array(occ); s.no=len(occ); pos={o:k for k,o in enumerate(occ)}
        s.diag=x*np.array([bin(o).count('1') for o in occ],float); s.sgn=np.array([[1-2*(bin(o>>(4*c)&15).count('1')&1) for o in occ] for c in range(NC)],float)  # +1: even corner
        s.B=[]
        for e,(i,j,a,b) in enumerate(seams):
            u=ph*C[e]; ns=np.tensordot(tips[i][a],sig,1); D=ns@C[e].conj().T@isy; D2=C[e]@ns@isy; m0,m1=(-1j*D,-1j*D2) if quarter else (D,-D2); R=[];Cc=[];V=[]
            for k,o in enumerate(occ):
                oi,oj=o>>(4*i)&15,o>>(4*j)&15
                for A in range(4):
                    for Bb in range(4):
                        ni,nj=oi^(1<<A),oj^(1<<Bb); ai,aj=ni>>A&1,nj>>Bb&1; ca,cb=A<2,Bb<2
                        if ca==cb:
                            if ai==aj: continue
                            z=u[Bb&1,A&1]; amp=(-t if ca else -tp)*(z.conjugate() if ai else z)      # o -> new: i loses, j gains: z ; i gains: conj
                        else:
                            if ai!=aj: continue
                            m=(m0 if ca else m1)[(A&1) if ca else (Bb&1),(Bb&1) if ca else (A&1)]; amp=m if ai else m.conjugate()
                        if amp==0: continue
                        o2=(o&~(15<<(4*i))&~(15<<(4*j)))|(ni<<(4*i))|(nj<<(4*j)); k2=pos.get(o2)
                        if k2 is None: continue
                        if not plus and (bin(oi&((1<<A)-1)).count('1')+bin(oj&((1<<Bb)-1)).count('1'))&1: amp=-amp
                        R.append(k2);Cc.append(k);V.append(amp)
            s.B.append(sp.csr_matrix((V,(R,Cc)),shape=(s.no,s.no)))
        s.shape=(s.no,)+(2,)*NC; s.dim=s.no*2**NC
    def tw(s,v,c,mu):
        """mu=0: 1 ; mu=1..3: i sgn sigma_mu on corner c's half unit"""
        if mu==0: return v
        w=np.moveaxis(np.tensordot(sig[mu-1],v,(1,1+c)),0,1+c); return 1j*w*s.sgn[c].reshape((-1,)+(1,)*s.NC)
    def turnv(s,v,c,q): return sum(q[m]*s.tw(v,c,m) for m in range(4) if q[m]!=0)
    def op(s,q,r):
        def g(v):
            v=v.reshape(s.shape); w=v*s.diag.reshape((-1,)+(1,)*s.NC)
            for e,(i,j,a,b) in enumerate(s.seams): z=s.turnv(s.turnv(v,i,q[i,a]),j,q[j,b]); w=w+r[e]*(s.B[e]@z.reshape(s.no,-1)).reshape(s.shape)
            return w.ravel()
        return LinearOperator((s.dim,s.dim),matvec=g,dtype=complex)
    def low(s,q,r,k=1,v0=None,tol=1e-7):
        if v0 is None: rg=np.random.default_rng(4); v0=(rg.normal(size=s.shape)+1j*rg.normal(size=s.shape))*np.exp(-.25*s.diag).reshape((-1,)+(1,)*s.NC)
        w,v=eigsh(s.op(q,r),k=k,which='SA',tol=tol,v0=v0.ravel(),ncv=max(14,3*k)); o=np.argsort(w); return w[o],v[:,o]
    def pull(s,q,r,v):
        """dE/dq"""
        v=v.reshape(s.shape); G=np.zeros((s.NC,4,4))
        for e,(i,j,a,b) in enumerate(s.seams):
            bv=(s.B[e].conj().T@v.reshape(s.no,-1)).reshape(s.shape); vj=s.turnv(v,j,q[j,b]); vi=s.turnv(v,i,q[i,a])
            for m in range(4): G[i,a,m]+=r[e]*np.vdot(bv,s.tw(vj,i,m)).real; G[j,b,m]+=r[e]*np.vdot(bv,s.tw(vi,j,m)).real
        return G
    def follow(s,q,r,k=0.,steps=200,rate=.8,say=None,tol=1e-4):
        v=None; e0=np.array([1.,0,0,0]); last=None
        for st in range(steps):
            w,v=s.low(q,r,v0=v,tol=1e-7); g=-s.pull(q,r,v[:,0])+k*e0; p=g-(g*q).sum(-1,keepdims=True)*q; mv=np.abs(p).max()
            if say and st%say==0: print("    step",st,"level %.6f"%w[0],"pull %.4f"%mv,flush=True)
            if mv<tol: break
            q=q+rate*p; q/=np.linalg.norm(q,axis=-1,keepdims=True)
        return w[0],q,st,mv,v
if __name__=="__main__":
    b=OneK(*ports(2,(0,0,1,1)),mx=4); print("box ends",b.no,"dim",b.dim)
    q=np.zeros((4,4,4)); N,S,t=ports(2,(0,0,1,1))
    q[...,0]=.5; q[...,1:]=np.sqrt(.75)*np.array(t); t0=time.time(); r0=np.ones(8); e=b.low(q,r0)[0]; print("120 about the seams, all ring signs +: %.8f want -5.70150356"%e[0],"%.1f s"%(time.time()-t0))
    nt=[S.index(z) for z in S]; best=min((b.low(q,np.array([1-2*(m>>z&1) for z in range(8)]),tol=1e-5)[0][0],m) for m in range(0,256,1) if m<32); print("best of first 32 sign choices",best)
