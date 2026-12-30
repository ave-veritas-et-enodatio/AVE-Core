# The weak force grips the true left hand. In the four-port sponge: what does it see of the electron's new halves?
# Matrix elements of the true-left number (P_L) and the true-left spin current (P_L sigma_i) between the four waves at nought,
# and between those and a partner that knows nothing of the sponge (even over the foam). Also for running waves.
import numpy as np, sys
sys.path.insert(0,'/home/user/work'); import offset_weight as o
def H_of(G,M,k,ad):
    N=len(G); S=sum(np.kron(np.diag(G[:,j]+k[j]),q) for j,q in enumerate((o.sx,o.sy,o.sz)))
    T=np.kron(ad/o.d*M,np.eye(2)); return np.block([[S,T],[T.conj().T,-S]])
G,M,S0=o.build(26.); N=len(G); i0=int(np.argmin((G**2).sum(1))); g5=np.r_[np.ones(2*N),-np.ones(2*N)]
PL=np.r_[np.zeros(2*N),np.ones(2*N)]
sig=[np.kron(np.eye(N),q) for q in (o.sx,o.sy,o.sz)]
def pl_sig(i): 
    X=np.zeros((4*N,4*N),complex); X[2*N:,2*N:]=sig[i]; return X
for ad in (0.1,0.5,1.,2.,4.):
    w,v=np.linalg.eigh(H_of(G,M,(0,0,0),ad)); k=np.argsort(np.abs(w))[:4]; Z=v[:,k]
    e,u=np.linalg.eigh(Z.conj().T@(g5[:,None]*Z)); Z=Z@u; ZL=Z[:,:2]; ZR=Z[:,2:]   # e: -p,-p,+p,+p
    num=np.abs(ZL.conj().T@(PL[:,None]*ZR)).max(); cur=max(np.abs(ZL.conj().T@pl_sig(i)@ZR).max() for i in range(3))
    rr=(ZR.conj().T@(PL[:,None]*ZR)).real.trace()/2; ll=(ZL.conj().T@(PL[:,None]*ZL)).real.trace()/2
    crr=max(np.abs(np.linalg.eigvalsh(ZR.conj().T@pl_sig(i)@ZR)).max() for i in range(3)); cll=max(np.abs(np.linalg.eigvalsh(ZL.conj().T@pl_sig(i)@ZL)).max() for i in range(3))
    vel=max(np.abs(np.linalg.eigvalsh(ZR.conj().T@(np.r_[np.ones(2*N),-np.ones(2*N)][:,None]*np.kron(np.eye(2),np.eye(2*N))@np.block([[sig[2],np.zeros((2*N,2*N))],[np.zeros((2*N,2*N)),sig[2]]]))@ZR)).max() for _ in (0,))
    print(f'swing {ad:3.1f}: true-left share of new right {rr:.4f}, of new left {ll:.4f}; turns new right into new left: number {num:.1e}, current {cur:.1e}; current share new right {crr:.4f}, new left {cll:.4f}; top speed {vel:.4f}')
    # running, k along z, positive energy, right- and left-handed
    for q in (0.05,0.3):
        w,v=np.linalg.eigh(H_of(G,M,(0,0,q/o.d),ad)); pos=np.where(w>0)[0][:2]
        g=[(np.abs(v[:,p])**2*g5).sum() for p in pos]; ev=[(np.abs(v[[2*N+2*i0,2*N+2*i0+1],p])**2).sum() for p in pos]
        print(f'     running at k d = {q}: energies {w[pos]*o.d}, gamma5 {np.round(g,5)}, even part of the true left {np.array(ev)}')
