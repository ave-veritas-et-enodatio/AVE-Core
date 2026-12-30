# (4) the vacuum's own flicker, one kind, in pairs a corner: all signs right against signs at random on the seams. Kelvin's foam, box of n^3 voxels.
import numpy as np, itertools, time, sys
from kelvin_corner import *
def box(n):
    cells=[np.array(t) for t in itertools.product(range(n),repeat=3)]
    ix={tuple(c):k for k,c in enumerate(cells)}
    seams=[]
    for c in cells:
        for i in range(6):
            for j,d in nb[i]:
                t=np.round(np.linalg.solve(prim.T,corners[i]+d-corners[j])).astype(int)
                a=6*ix[tuple(c)]+i; b=6*ix[tuple((c+t)%n)]+j
                if a<b: seams.append((a,b,d))
    return 6*n**3,seams
def H_of(N,seams,sg,r,M,p=1.):
    H=np.zeros((4*N,4*N),complex)
    H[np.arange(4*N),np.arange(4*N)]=M*np.tile([1,1,-1,-1],N)
    for (a,b,d),s in zip(seams,sg):
        t=s*(-r*np.kron(sz,s0)+1j*p*np.kron(sx,sig(d)))       # from a to b: seen from b, a lies at -d
        H[4*b:4*b+4,4*a:4*a+4]+=t; H[4*a:4*a+4,4*b:4*b+4]+=t.conj().T
    return H
def sea(H,N,M): return (np.abs(np.linalg.eigvalsh(H)).sum()/2-2*M*N)/N   # gain per corner over no flicker at all (positive = lower)
if __name__=='__main__':
    t0=time.time(); n=3; N,seams=box(n); assert len(seams)==2*N
    rng=np.random.default_rng(1); r=.75; M=3.
    # wrap signs: averaged over periodic/antiperiodic is skipped, box of 3 voxels each way
    full=sea(H_of(N,seams,np.ones(len(seams)),r,M),N,M)
    rnd=[sea(H_of(N,seams,rng.choice([-1,1],len(seams)),r,M),N,M) for _ in range(3)]
    print('corners',N,'gain a kind, a corner: signs right',round(full,4),'at random',np.round(rnd,4),'difference',round(full-np.mean(rnd),4),'x24',round(24*(full-np.mean(rnd)),2),f'{time.time()-t0:.0f}s')
    # exact zone average for the full one
    b=2*np.pi*np.linalg.inv(prim).T; g=[(np.array(t)+.5)/8@b for t in itertools.product(range(8),repeat=3)]
    z=np.mean([np.abs(np.linalg.eigvalsh(bare(k,r,M))).sum()/2 for k in g])/6-2*M
    print('zone average, signs right',round(z,4),'minus random x24',round(24*(z-np.mean(rnd)),2))
