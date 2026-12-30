# How pure do the electron's two halves stay in the four-port sponge (plus and minus voxels in turn)?
# Same sponge and waves as offset_weight.py. Swing s in beats (hbar c / spacing d).
# For the four waves at nought: gamma5 (true right minus true left) in their space gives +-p. Wrong share w=(1-p)/2, front-to-back in dB = 10 log10((1-w)/w).
# Also: how much of the wrong hand is EVEN over the foam (that part alone could answer to a smooth, far-reaching weak wave).
import numpy as np, sys, time, os
sys.path.insert(0,'/home/user/work')
sys.argv=[sys.argv[0]]+sys.argv[1:]
import offset_weight as o
def run(cut,ads):
    G,M,S=o.build(cut); N=len(G); I=np.eye(2); i0=int(np.argmin((G**2).sum(1)))
    g5=np.r_[np.ones(2*N),-np.ones(2*N)]
    for ad in ads:
        T=np.kron(ad/o.d*M,I); H=np.block([[S,T],[T.conj().T,-S]])
        w,v=np.linalg.eigh(H); k=np.argsort(np.abs(w))[:4]; Z=v[:,k]
        e,u=np.linalg.eigh(Z.conj().T@(g5[:,None]*Z)); Z=Z@u
        p=np.abs(e).mean(); wr=(1-p)/2
        # even parts: rows of G=0, right (2 rows) and left (2 rows), for the two waves with gamma5>0
        r=[2*i0,2*i0+1]; l=[2*N+2*i0,2*N+2*i0+1]
        good=[j for j in range(4) if e[j]>0]
        evR=(np.abs(Z[r][:,good])**2).sum(0); evL=(np.abs(Z[l][:,good])**2).sum(0)
        print(f'cut {cut:.0f} waves {N} swing {ad:6.3f}: at rest {np.abs(w[k]).max():.1e}  p {p:.5f}  wrong share {wr:.5f} = {wr/ad**2:.4f} s^2  front to back {10*np.log10((1-wr)/wr):6.2f} dB   even part: right hand {evR.mean():.4f}, wrong hand {evL.mean():.1e}',flush=True)
for cut in (22.,30.):
    run(cut,(0.02,0.05,0.1,0.25,0.5,1.,2.,4.))
