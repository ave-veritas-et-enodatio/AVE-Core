# Top speed of the electron's weightless waves in the four-port balanced mix (plus and minus voxels), against how pure the true hands stay.
# Law to test (independent check, by symmetry): speed / bare speed = (2 + p)/3, with p = <gamma5> at rest.
# Second check: a stronger bare hop gives the speed back, so this is one more match set by hand and not a ceiling by itself.
import numpy as np, sys
sys.path.insert(0,'/home/user/work'); import offset_weight as o
def H_of(G,M,k,ad,lam=1.):
    N=len(G); S=sum(np.kron(np.diag(G[:,j]+k[j]),q) for j,q in enumerate((o.sx,o.sy,o.sz)))*lam
    T=np.kron(ad/o.d*M,np.eye(2)); return np.block([[S,T],[T.conj().T,-S]])
for cut in (22.,26.):
    G,M,S0=o.build(cut); N=len(G); g5=np.r_[np.ones(2*N),-np.ones(2*N)]
    for ad in (0.1,0.25,0.5,1.,2.,4.):
        w,v=np.linalg.eigh(H_of(G,M,(0,0,0),ad)); j=np.argsort(abs(w))[:4]; Z=v[:,j]
        p=np.abs(np.linalg.eigvalsh(Z.conj().T@(g5[:,None]*Z))).mean()
        sp=[]
        for dirn in ((0,0,1.),(1/3**.5,)*3):
            k=1e-4/o.d; w1=np.linalg.eigvalsh(H_of(G,M,np.array(dirn)*k,ad)); pos=np.sort(w1[w1>0])[:2]; sp.append(pos.mean()/k)
        law=(2+p)/3; s=np.mean(sp)
        print(f'cut {cut:.0f} swing {ad:4.2f}: p {p:.5f}  speed {sp[0]:.6f} / {sp[1]:.6f}  law {law:.6f}  short of full by {1-s:.2e} = {(1-s)/ad**2:.4f} s^2   hand {10*np.log10((1+p)/(1-p)):.1f} dB  speed {10*np.log10((1+s)/(1-s)):.1f} dB',flush=True)
# the way back: scale the bare hop by 1/speed and keep the swing in beats of the scaled hop
G,M,S0=o.build(22.); ad=0.5
w,v=np.linalg.eigh(H_of(G,M,(0,0,0),ad)); k=1e-4/o.d
s=np.sort((lambda q:q[q>0])(np.linalg.eigvalsh(H_of(G,M,(0,0,k),ad))))[:2].mean()/k
lam=1/s; s2=np.sort((lambda q:q[q>0])(np.linalg.eigvalsh(H_of(G,M,(0,0,k),ad*lam,lam))))[:2].mean()/k
print('bare hop',round(lam,5),'times as strong gives speed',round(s2,8))
