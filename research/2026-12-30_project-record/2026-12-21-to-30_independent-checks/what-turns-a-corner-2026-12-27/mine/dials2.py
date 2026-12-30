"""part 3 (two dials a port: one for electrons, one for positrons) and strength laws, whole net's body.
A crossing's strength at a corner may depend on its turn: s(q0). Pair parts: the electron's dial at its corner, the positron's at its own."""
from whole import *
class FF4(FF):
    """each seam has four strengths: electron steps, positron steps, electron at i with positron at j, electron at j with positron at i"""
    def split(s):
        s.L4=[]
        for ix,L in s.loc:
            P=[np.zeros((8,8),complex) for _ in range(4)]; P[0][:4,:4]=L[:4,:4]; P[1][4:,4:]=L[4:,4:]; P[2][0:2,6:8]=L[0:2,6:8]; P[2][6:8,0:2]=L[6:8,0:2]; P[3][2:4,4:6]=L[2:4,4:6]; P[3][4:6,2:4]=L[4:6,2:4]; assert abs(sum(P)-L).max()<1e-14; s.L4.append(P)
        return s
    def E4(s,K):
        h=np.zeros((2*s.n,2*s.n),complex); h[np.arange(s.n),np.arange(s.n)]=s.x; h[np.arange(s.n,2*s.n),np.arange(s.n,2*s.n)]=-s.x
        for (ix,_),P,k in zip(s.loc,s.L4,K): h[np.ix_(ix,ix)]+=sum(a*b for a,b in zip(k,P))
        w,v=np.linalg.eigh(h); r=v[:,:s.n]@v[:,:s.n].conj().T; return w[:s.n].sum()+s.n*s.x,np.array([[np.real((p*r[np.ix_(ix,ix)].T).sum()) for p in P] for (ix,_),P in zip(s.loc,s.L4)])
PAR=((0,0),(1,1),(0,1),(1,0))    # dial used at i and at j (0 electron, 1 positron)
def vec(q,law): 
    c=q[...,0]; s,ds=law(c); return q*s[...,None],s,ds
def follow2(f,q,rng,law,same,steps=1500,rate=.3,tries=5,say=0):
    """q[corner,port,2,4]"""
    NC=f.NC; best=None
    def bodyR(u,G):
        n=4*NC; A=np.zeros((n,n))
        for (i,j,a,b),g in zip(f.seams,G): B=sum(g[c]*np.outer(u[i,a,x],u[j,b,y]) for c,(x,y) in enumerate(PAR)); A[4*i:4*i+4,4*j:4*j+4]+=B; A[4*j:4*j+4,4*i:4*i+4]-=B.T
        w,v=np.linalg.eigh(1j*A); s=np.where(abs(w)>1e-11,np.sign(w),0); return (((v*s)@v.conj().T)/1j).real
    def K4(u,R): return np.array([[u[i,a,x]@R[4*i:4*i+4,4*j:4*j+4]@u[j,b,y] for x,y in PAR] for i,j,a,b in f.seams])
    def rel(u,K,n):
        last=9
        for _ in range(n):
            e,d=f.E4(K)
            if last-e<1e-11: break
            last=e; R=bodyR(u,-d); K=K4(u,R)
        return e,K,-d,R
    u,_,_=vec(q,law)
    for t in range(tries):
        r=rel(u,rng.normal(size=(len(f.seams),1))*np.ones(4)*.3,60)
        if best is None or r[0]<best[0]-1e-9: best=r
    e,K,g,R=best; e0=e
    for st in range(steps):
        u,s,ds=vec(q,law); e,K,g,R=rel(u,K,2); P=np.zeros((NC,4,2,4))
        for (i,j,a,b),z in zip(f.seams,g):
            B=R[4*i:4*i+4,4*j:4*j+4]
            for c,(x,y) in enumerate(PAR): P[i,a,x]+=z[c]*B@u[j,b,y]; P[j,b,y]+=z[c]*B.T@u[i,a,x]
        if same: P[:]=P.sum(2,keepdims=True)
        F=P*s[...,None]; F[...,0]+=ds*(P*q).sum(-1); p=F-(F*q).sum(-1,keepdims=True)*q; mv=np.abs(p).max()
        if mv<1e-5: break
        q=q+rate*p; q/=np.linalg.norm(q,axis=-1,keepdims=True)
    u,s,ds=vec(q,law); e,K,g,R=rel(u,K,30); return e0,e,q,K,st,mv
flat=lambda c:(np.ones_like(c),np.zeros_like(c))
if __name__=="__main__":
    for nm in sys.argv[1].split(','):
        rng=np.random.default_rng(2); f=nets(nm); f.__class__=FF4; f.split(); NC=f.NC; ex,sg=bestsigns(f,rng); print(nm,"exclude %.5f"%(ex/NC),"check",f.E4(np.outer(sg,np.ones(4)))[0]/NC,flush=True)
        for same in (True,False):
            for noise,name in ((.03,'nearly none'),(9,'by lot')):
                out=[]
                for z in range(4):
                    q=np.zeros((NC,4,2,4)); q[...,0]=1; q+=noise*rng.normal(size=q.shape); 
                    if same: q[:]=q[:,:,:1]
                    q/=np.linalg.norm(q,axis=-1,keepdims=True); e0,e,q,K,st,mv=follow2(f,q,rng,flat,same); gr=max(np.abs(c@c.T-np.eye(4)).max() for c in q[:,:,0]); ep=(q[:,:,0]*q[:,:,1]).sum(-1); out.append("%.5f%s e.p %d+ %d- %d? (%d)"%(e/NC,'' if gr<.01 else '*',(ep>.99).sum(),(ep<-.99).sum(),(abs(ep)<=.99).sum(),st))
                print(nm,"one dial" if same else "two dials",name,'|',' | '.join(out),flush=True)
        for lname,law in (("1-.1(1-cos)",lambda c:(1-.1*(1-c),.1*np.ones_like(c))),("1-.3(1-cos)",lambda c:(1-.3*(1-c),.3*np.ones_like(c))),("1-.6(1-cos)",lambda c:(1-.6*(1-c),.6*np.ones_like(c))),("|cos|",lambda c:(np.abs(c),np.sign(c))),("1+.3(1-cos)",lambda c:(1+.3*(1-c),-.3*np.ones_like(c)))):
            out=[]
            for z in range(3):
                q=np.zeros((NC,4,2,4)); q[...,0]=1; q+=.03*rng.normal(size=q.shape); q[:]=q[:,:,:1]; q/=np.linalg.norm(q,axis=-1,keepdims=True); e0,e,q,K,st,mv=follow2(f,q,rng,law,True); a=2*np.degrees(np.arccos(np.clip(q[...,0],-1,1))); gr=max(np.abs(c@c.T-np.eye(4)).max() for c in q[:,:,0]); out.append("%.4f->%.4f turns %.0f-%.0f off right angles %.2f (%d)"%(e0/NC,e/NC,a.min(),a.max(),gr,st))
            print(nm,"strength",lname,'|',' | '.join(out),flush=True)
