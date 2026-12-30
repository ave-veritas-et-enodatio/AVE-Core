"""Part 4: very many kinds, dials (a unit 4-vector for each port) on foams without order, whole net's body (own code of 157k, whole.py). From nearly no turn. Then: held at a third of a turn about their own crooked seams.
usage: dials_crooked.py kind voxels seed law f"""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import sys, time, numpy as np
sys.path.insert(0,'/home/user/audit35/mine')
from foams import net, longest
from whole import *
class CF(FF):
    def __init__(s,F,x,eta=1):
        N=F["N"]; M=len(F["a"]); leg=np.zeros((M,2),int)
        for c in range(N):
            for l in range(4): leg[F["seam"][c,l],0 if F["sign"][c,l]>0 else 1]=l
        s.NC=N; s.seams=[(int(F["a"][e]),int(F["b"][e]),int(leg[e,0]),int(leg[e,1])) for e in range(M)]; s.x=x; s.n=2*N; n=2*N; s.loc=[]
        for e,(i,j,_,_) in enumerate(s.seams):
            D=F["g"][e]*np.tensordot(F["n"][e],sig,1)@isy; t=F["t"][e]; idx=[2*i,2*i+1,2*j,2*j+1,n+2*i,n+2*i+1,n+2*j,n+2*j+1]; L=np.zeros((8,8),complex)
            L[2:4,0:2]+=-t*I2; L[0:2,2:4]+=-t*I2; L[4:6,6:8]+=eta*t*I2; L[6:8,4:6]+=eta*t*I2
            L[0:2,6:8]+=D; L[6:8,0:2]+=D.conj().T; L[2:4,4:6]+=-D; L[4:6,2:4]+=(-D).conj().T; s.loc.append((np.array(idx),L))
    def E(s,k,grad=False):
        w,v=np.linalg.eigh(s.H(k)); e=w[:s.n].sum()+np.sum(np.broadcast_to(s.x,(s.n,)))
        if not grad: return e
        r=v[:,:s.n]@v[:,:s.n].conj().T; return e,np.array([np.real((L*r[np.ix_(ix,ix)].T).sum()) for ix,L in s.loc])
def ownprice(F):
    r=np.sqrt(F["room"]); x=np.zeros(F["N"]); np.add.at(x,F["a"],F["t"]*r[F["b"]]/r[F["a"]]); np.add.at(x,F["b"],F["t"]*r[F["a"]]/r[F["b"]]); return x
def signs(f,rng,tries=3):
    """good ring signs: exact change when one seam turns over, from the whole body (2 x 2 blocks are not enough: do it by trying seams that the gradient calls weak)"""
    best=(9,None)
    for t in range(tries):
        s=np.ones(len(f.seams)) if t==0 else rng.choice([-1.,1.],len(f.seams)); e,g=f.E(s,True)
        for sweep in range(6):
            ch=0
            for k in np.argsort(-(g*s))[:len(s)]:
                s[k]*=-1; e2=f.E(s)
                if e2<e-1e-9: e=e2; ch=1
                else: s[k]*=-1
            e,g=f.E(s,True)
            if not ch: break
        if e<best[0]: best=(e,s.copy())
    return best
def frame(F):
    """a third of a turn about each port's own seam"""
    q=np.zeros((F["N"],4,4)); q[...,0]=.5; q[...,1:]=np.sqrt(3)/2*F["n"][F["seam"]]*F["sign"][:,:,None]; return q
if __name__=="__main__":
    kind,vox,seed,law,fac=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); F=net(kind,vox,seed,law); x=np.repeat(fac*ownprice(F),2); f=CF(F,x); N=F["N"]; rng=np.random.default_rng(1); t0=time.time()
    print(kind,vox,"voxels",N,"corners law",law,"price %.2f to %.2f"%(x.min(),x.max()),"all seams plus: exclusion %.5f"%(f.E(np.ones(len(f.seams)))/N),flush=True)
    for z in range(2):
        q=start(N,rng,.03); b=lowest(f,q,rng,4); r=follow(f,q,b[1],rate=None,steps=800,say=0); q=r[2]; K=r[3]; a=2*np.degrees(np.arccos(np.clip(np.abs(q[...,0]),0,1)))
        print(" from nearly no turn: no turn %.5f, ends %.5f a corner"%(b[0]/N,r[1]/N),"worst product of two dials %.4f, mean of the worst %.4f"%(gram(q).max(),gram(q).mean()),"seams in full (|kappa|>.99): %d of %d, dark %d"%((np.abs(K)>.99).sum(),len(K),(np.abs(K)<.05).sum()),"steps",r[4],"largest pull left %.1e"%r[5],"turns %.0f to %.0f"%(a.min(),a.max()),"exclusion at the same signs %.5f"%(f.E(np.sign(K))/N),"%.0f s"%(time.time()-t0),flush=True)
        # hold them at a third of a turn about their own seams, same signs to begin with
        qf=frame(F); s0=np.sign(K); best=min((relax(f,qf,k0) for k0 in (s0*.9,)),key=lambda r:r[0]); lo=lowest(f,qf,rng,3); 
        print(" held at a third of a turn about own seams: %.5f (started from the same signs), %.5f (by lot); worst product %.3f, mean of the worst %.3f; smallest |kappa| %.3f"%(best[0]/N,lo[0]/N,gram(qf).max(),gram(qf).mean(),np.abs(best[1]).min()),"%.0f s"%(time.time()-t0),flush=True)
