# An electron wave (two halves, one speed v) in a foam of four-port voxels that are plus and minus in turn.
# Voxels = cells of the diamond net grown until they fill space (4 big faces, 12 small ones).
# The level that ties the halves is +m0 in one kind and -m0 in the other. What is left at long waves?
import numpy as np, itertools, sys
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
A=np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]])              # fcc cell, cube side a=1
B=2*np.pi*np.linalg.inv(A).T
n=48
f=(np.arange(n)+.5)/n
F=np.stack(np.meshgrid(f,f,f,indexing='ij'),-1).reshape(-1,3); X=F@A
def nearest(X):
    sh=np.array(list(itertools.product(range(-2,3),repeat=3)))@A
    da=np.min(((X[:,None]-sh[None])**2).sum(-1),1); db=np.min(((X[:,None]-sh[None]-.25)**2).sum(-1),1)
    return da-db
D=nearest(X)
s=np.where(np.abs(D)<1e-12,0.,np.where(D<0,1.,-1.)).reshape(n,n,n)
print('share of plus',(s>0).mean(),'minus',(s<0).mean())
mG=np.fft.fftn(s)/n**3
# correct for the half-step offset of the grid
idx=np.fft.fftfreq(n,1/n).astype(int)
def coef(g): 
    return mG[g[0]%n,g[1]%n,g[2]%n]*np.exp(-1j*np.pi*(g[0]+g[1]+g[2])/n)
cut=float(sys.argv[1]) if len(sys.argv)>1 else 30.
r=range(-12,13)
Gi=np.array([g for g in itertools.product(r,repeat=3) if np.linalg.norm(np.array(g)@B)<=cut]); G=Gi@B
N=len(G)
M=np.array([[coef(Gi[i]-Gi[j]) if max(abs(Gi[i]-Gi[j]))<n//2 else 0. for j in range(N)] for i in range(N)])
M=(M+M.conj().T)/2
print('plane waves',N,'matrix',4*N)
def H(k,m0,dm=0.):
    p=G+k
    S=sum(np.kron(np.diag(p[:,j]),q) for j,q in enumerate((sx,sy,sz)))
    T=np.kron(m0*M+dm*np.eye(N),np.eye(2))
    return np.block([[S,T],[T.conj().T,-S]])
def low(k,m0,dm=0.,c=6):
    w=np.linalg.eigvalsh(H(np.array(k,float),m0,dm)); return np.sort(np.abs(w))[:c]
d=np.sqrt(3)/4
for m0d in (1.,3.,6.,10.):
    m0=m0d/d
    e0=low((0,0,0),m0)
    q=1e-3
    dirs=[(1,0,0),(1,1,0),(1,1,1)]
    v=[low(q*np.array(u)/np.linalg.norm(u),m0)[0]/q for u in dirs]
    g=[low((0,0,0),m0,dm)[0] for dm in (1e-3,)]
    print(f'level x voxel spacing {m0d:4.0f}: rates at rest {np.round(e0[:6],6)}  long-wave speed over v along 100,110,111 {np.round(v,4)}  weight per unit of imbalance {g[0]/1e-3:.4f}')
