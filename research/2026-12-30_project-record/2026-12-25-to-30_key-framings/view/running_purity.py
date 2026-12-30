# Running waves in the four-port sponge: true-hand purity of the two waves of one energy, sorted by gamma5 inside the pair.
import numpy as np, sys
sys.path.insert(0,'/home/user/work'); import offset_weight as o
G,M,S0=o.build(26.); N=len(G); g5=np.r_[np.ones(2*N),-np.ones(2*N)]
def H_of(k,ad,off=0.):
    S=sum(np.kron(np.diag(G[:,j]+k[j]),q) for j,q in enumerate((o.sx,o.sy,o.sz)))
    T=np.kron(ad/o.d*M+off/o.d*np.eye(N),np.eye(2)); return np.block([[S,T],[T.conj().T,-S]])
for ad in (0.1,0.5,1.,2.,4.):
    row=[]
    for kd in (0.01,0.1,0.3,0.6,1.0):
        w,v=np.linalg.eigh(H_of((0,0,kd/o.d),ad)); pos=np.where(w>0)[0][:2]; Z=v[:,pos]
        e=np.linalg.eigvalsh(Z.conj().T@(g5[:,None]*Z)); p=np.abs(e).mean(); row.append(f'{kd}: {10*np.log10((1+p)/(1-p)):.2f} dB (split {np.ptp(w[pos])*o.d:.0e})')
    print('swing',ad,' front to back in true hands, running at k d =',' | '.join(row))
# with a small weight (offset), at growing speed: the new halves part without limit, the true ones stop at the ceiling
ad=1.; off=1e-3
for kd in (0.,3e-4,1e-3,3e-3,1e-2,3e-2,0.1):
    w,v=np.linalg.eigh(H_of((0,0,kd/o.d),ad,off)); pos=np.where(w>0)[0][:2]; Z=v[:,pos]
    e=np.linalg.eigvalsh(Z.conj().T@(g5[:,None]*Z)); p=np.abs(e).mean()
    print(f'offset {off}, swing 1, k d {kd}: energy {w[pos[0]]*o.d:.6f}, true hands {10*np.log10((1+p)/(1-p)):.3f} dB')
