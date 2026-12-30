"""Part 5: exclusion on the open copy of foams without order: what does the vacuum gain if the positron's step is turned over at ONE seam (exact, cavity), seam by seam; then best set by repeated turning. Walls are not in here.
usage: turn_one.py kind voxels seed law fac price(own|mean)"""
from foamtree import *
def msgs(F,x,eta,nw=32,tol=1e-10):
    N,M=F["N"],len(F["a"]); X=x.mean(); y,w=np.polynomial.legendre.leggauss(nw); om=2*X*np.tan(np.pi/4*(y+1)); dw=2*X*np.pi/4*w/np.cos(np.pi/4*(y+1))**2
    H0=np.zeros((N,4,4),complex); H0[:,[0,1],[0,1]]=x[:,None]; H0[:,[2,3],[2,3]]=-x[:,None]
    def Vs(et):
        V=np.zeros((M,4,4),complex); Mm=F["g"][:,None,None]*(np.einsum("ec,cij->eij",F["n"],sig)@isy); V[:,:2,2:]=Mm; V[:,2:,:2]=-Mm.conj().transpose(0,2,1); V[:,[0,1],[0,1]]=-F["t"][:,None]; V[:,[2,3],[2,3]]=(et*F["t"])[:,None]; return V
    V=Vs(eta); V2=Vs(-eta); H=lambda a:a.conj().transpose(0,2,1); src=np.concatenate([F["b"],F["a"]]); dst=np.concatenate([F["a"],F["b"]]); W=np.concatenate([V,H(V)]); Wh=H(W); rev=np.concatenate([np.arange(M,2*M),np.arange(M)]); E=0.; d1=np.zeros(M); bad=0
    for o,d in zip(om,dw):
        z=1j*o*np.eye(4); g=np.linalg.inv(z-H0)[src]
        for it in range(600):
            S=W@g@Wh; tot=np.zeros((N,4,4),complex); np.add.at(tot,dst,S); new=np.linalg.inv(z-H0[src]-tot[src]+S[rev]); err=np.abs(new-g).max(); g=(g+new)/2
            if err<tol: break
        bad=max(bad,err); S=W@g@Wh; tot=np.zeros((N,4,4),complex); np.add.at(tot,dst,S); GA=np.linalg.inv(z-H0-tot); E+=d/np.pi*(np.einsum("cij,cji->",H0,GA).real+np.einsum("cij,cji->",tot,GA).real)
        gB,gA=g[:M],g[M:]; f=lambda U: np.log(np.abs(np.linalg.det(np.eye(4)-gA@U@gB@H(U)))); d1-=d/np.pi*(f(V2)-f(V))
    return (E+2*x.sum())/N,d1,bad
if __name__=="__main__":
    kind,vox,seed,law,fac,pr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; F=net(kind,vox,seed,law); r=np.sqrt(F["room"]); x=np.zeros(F["N"])
    np.add.at(x,F["a"],F["t"]*r[F["b"]]/r[F["a"]]); np.add.at(x,F["b"],F["t"]*r[F["a"]]/r[F["b"]]); x=fac*(x if pr=="own" else np.full(F["N"],longest(F))); M=len(F["a"]); eta=np.ones(M)
    e0,d,bad=msgs(F,x,eta); q=lambda z: np.round(np.quantile(z,(0,.01,.1,.5,.9,1)),4); print(kind,F["N"],"corners law",law,"price x",fac,pr,"(%.2f to %.2f)"%(x.min(),x.max()),"| alike %.5f a corner; turning one seam:"%e0,q(d),"| gains in %.1f of 100, by more than 0.1: %.1f, more than 0.2: %.1f"%(100*(d<0).mean(),100*(d<-.1).mean(),100*(d<-.2).mean()),"err %.0e"%bad,flush=True)
    st=F["t"]/F["g"]; o=np.argsort(d)[:5]; print("   five that gain most: gain",np.round(-d[o],3),"step",np.round(F["t"][o],2),"pull",np.round(F["g"][o],2),"| all turned",round(msgs(F,x,-eta)[0],5))
    for sweep in range(12):
        c=np.flatnonzero(d<-1e-4); 
        if not len(c): break
        used=np.zeros(F["N"],bool); k=0
        for e in c[np.argsort(d[c])]:
            if not used[F["a"][e]] and not used[F["b"][e]]: eta[e]*=-1; used[F["a"][e]]=used[F["b"][e]]=True; k+=1
        e1,d,bad=msgs(F,x,eta)
    print("   best set found (after %d rounds): %.5f a corner, %.1f of 100 seams turned; still gains %d"%(sweep,e1,100*(eta<0).mean(),(d<-1e-4).sum()),flush=True)
