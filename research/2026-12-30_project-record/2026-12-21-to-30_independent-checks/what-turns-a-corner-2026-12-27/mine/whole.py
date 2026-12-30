"""157k, better mean field: very many kinds, the corners' bodies as ONE state of the whole net (no cut between corners).
A crossing = i (q_ia.beta_i)(q_jb.beta_j), four Majoranas beta a corner. Body: free Majoranas under pulls g_e. kappa_e = mean of the crossing.
E(kappa) is concave, so kappa <- best body for g=-dE/dkappa, and q <- normalize(pull + k e0), both only go down."""
from wind import nets, bestsigns
from ff import *
E0=np.array([1.,0,0,0])
def body(f,g,q):
    n=4*f.NC; A=np.zeros((n,n))
    for (i,j,a,b),z in zip(f.seams,g): B=z*np.outer(q[i,a],q[j,b]); A[4*i:4*i+4,4*j:4*j+4]+=B; A[4*j:4*j+4,4*i:4*i+4]-=B.T
    w,v=np.linalg.eigh(1j*A); s=np.where(abs(w)>1e-11,np.sign(w),0); S=(v*s)@v.conj().T; R=(S/1j).real; return R
def kap(f,R,q): return np.array([q[i,a]@R[4*i:4*i+4,4*j:4*j+4]@q[j,b] for i,j,a,b in f.seams])
def relax(f,q,kp,steps=200,tol=1e-10):
    last=9
    for st in range(steps):
        e,d=f.E(kp,True)
        if last-e<tol: break
        last=e; g=-d; R=body(f,g,q); kp=kap(f,R,q)
    return e,kp,g,R,st
def follow(f,q,kp,k=0.,free=None,steps=600,rate=None,tol=1e-9,inner=2,say=0,mask=None):
    """rate None: full step to the direction of the pull; else a small step along it"""
    q=q.copy(); last=9; NC=f.NC; mk=np.ones((NC,4),bool) if mask is None else mask; tr=[]
    for st in range(steps):
        e,kp,g,R,_=relax(f,q,kp,inner); tot=e+k*(1-q[...,0]).sum(); tr.append(tot); P=np.zeros((NC,4,4))
        for (i,j,a,b),z in zip(f.seams,g): B=R[4*i:4*i+4,4*j:4*j+4]; P[i,a]=z*B@q[j,b]; P[j,b]=z*B.T@q[i,a]
        P+=k*E0; p=P-(P*q).sum(-1,keepdims=True)*q; mv=np.abs(p[mk]).max()
        if say and st%say==0: print("    step",st,"level a corner %.6f"%(tot/NC),"largest pull %.5f"%mv,"smallest seam %.3f"%np.abs(kp).min(),flush=True)
        if mv<1e-5 or (st>50 and tr[-40]-tot<tol): break
        new=P if rate is None else q+rate*p; nn=np.linalg.norm(new,axis=-1,keepdims=True); q=np.where(mk[...,None]&(nn>1e-12),new/np.maximum(nn,1e-12),q)
    e,kp,g,R,_=relax(f,q,kp,30); return e+k*(1-q[...,0]).sum(),e,q,kp,st,mv
def lowest(f,q,rng,tries=8):
    b=None
    for t in range(tries):
        r=relax(f,q,rng.normal(size=len(f.seams))*.3)
        if b is None or r[0]<b[0]-1e-9: b=r
    return b
def gram(q): return np.array([np.abs(z@z.T-np.eye(4)).max() for z in q])
def start(NC,rng,noise): q=np.zeros((NC,4,4)); q[...,0]=1; q+=noise*rng.normal(size=q.shape); return q/np.linalg.norm(q,axis=-1,keepdims=True)
if __name__=="__main__":
    for nm in sys.argv[1].split(','):
        rng=np.random.default_rng(3); f=nets(nm); ex,sg=bestsigns(f,rng,3 if f.NC>10 else 6); NC=f.NC; b=lowest(f,start(NC,rng,0),rng,12); print(nm,"exclude %.5f; no turn at all %.5f; its seams"%(ex/NC,b[0]/NC),np.round(np.sort(np.abs(b[1])),3)[::max(1,len(sg)//8)],flush=True)
        for noise,name in ((.03,'nearly none'),(9,'by lot')):
            for rate in (None,.3):
                out=[]
                for z in range(int(sys.argv[2])):
                    q=start(NC,rng,noise); b=lowest(f,q,rng); r=follow(f,q,b[1],rate=rate,steps=1500); out.append("%.5f%s(%d)"%(r[1]/NC,'' if gram(r[2]).max()<.01 else '* dark %d'%(np.abs(r[3])<.05).sum(),r[4]))
                print(nm,name,"full steps" if rate is None else "small steps",*out,flush=True)
