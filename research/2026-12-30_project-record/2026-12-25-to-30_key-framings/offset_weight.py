# Grant's 12:21 question: the bulk's bias adds the same small offset to plus and minus voxels. How much weight does that give?
# Same sponge as checkerboard_sponge.py (four-port voxels grown until they fill space, plus and minus in turn, sharp walls).
# Level = swing * (+1 or -1) + offset. Gain = weight per unit of offset, for a tiny offset, wave at rest.
import numpy as np, itertools, sys, time
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
A=np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]]); B=2*np.pi*np.linalg.inv(A).T
n=64; f=(np.arange(n)+.5)/n
F=np.stack(np.meshgrid(f,f,f,indexing='ij'),-1).reshape(-1,3); X=F@A
sh=np.array(list(itertools.product(range(-2,3),repeat=3)))@A
D=np.empty(len(X))
for i in range(0,len(X),8192):
    x=X[i:i+8192]
    D[i:i+8192]=np.min(((x[:,None]-sh[None])**2).sum(-1),1)-np.min(((x[:,None]-sh[None]-.25)**2).sum(-1),1)
s=np.where(np.abs(D)<1e-12,0.,np.where(D<0,1.,-1.)).reshape(n,n,n); s-=s.mean()
mG=np.fft.fftn(s)/n**3
d=np.sqrt(3)/4
def build(cut):
    r=range(-14,15)
    Gi=np.array([g for g in itertools.product(r,repeat=3) if np.linalg.norm(np.array(g)@B)<=cut]); G=Gi@B
    diff=Gi[:,None]-Gi[None]
    ok=(np.abs(diff).max(-1)<n//2)
    M=np.where(ok,mG[diff[...,0]%n,diff[...,1]%n,diff[...,2]%n]*np.exp(-1j*np.pi*diff.sum(-1)/n),0)
    M=(M+M.conj().T)/2
    S=sum(np.kron(np.diag(G[:,j]),q) for j,q in enumerate((sx,sy,sz)))
    return G,M,S
def gain(cut,ads):
    G,M,S=build(cut); N=len(G); I=np.eye(2)
    for ad in ads:
        t=time.time(); m0=ad/d
        T=np.kron(m0*M,I); H=np.block([[S,T],[T.conj().T,-S]])
        w,v=np.linalg.eigh(H); k=np.argsort(np.abs(w))[:4]; Z=v[:,k]
        beta=np.block([[np.zeros((2*N,2*N)),np.eye(2*N)],[np.eye(2*N),np.zeros((2*N,2*N))]])
        g=np.linalg.eigvalsh(Z.conj().T@beta@Z)
        nxt=np.sort(np.abs(w))[4]
        print(f'cut {cut:4.0f} waves {N:5d}  swing x spacing {ad:4.0f}: rest {np.abs(w[k]).max():.1e} next {nxt*d:.3f}  gain {np.abs(g).min():.5f} to {np.abs(g).max():.5f}  gain*(ad)^2 {np.abs(g).max()*ad*ad:.2f}  {time.time()-t:.0f}s',flush=True)
if __name__=='__main__':
    print('plus share',(D<0).mean())
    for cut in [float(c) for c in sys.argv[1].split(',')]:
        gain(cut,[float(x) for x in sys.argv[2].split(',')])
