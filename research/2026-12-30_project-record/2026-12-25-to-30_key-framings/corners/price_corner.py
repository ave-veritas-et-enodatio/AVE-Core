# What two more half units may cost a corner, the rough sum of 9PP by my own matrices: all seam signs right against signs at random, Kelvin's foam, the electron alone.
# E(right) = -G_right + c * (4 seams * 1/2 lit * 1/2 of a pair of halves each) = -G_right + c a corner;  E(random) >= -G_random.  So right lies lower at least up to c = G_right - G_random, a corner.
import numpy as np, itertools, time, sys
from kelvin_corner import *
from c7 import pairJ
kinds=dict(half=None, A=dict(r=.75,M=1.75,u=0.,p1=1.), B=dict(r=.75,M=2.25,u=0.,p1=2/3,p4=1/3), C=dict(r=.75,M=3*(.75+.0446),u=.0446,p2=1/3,p4=1/3))
SPREAD='stay' not in sys.argv          # steps: the charge may end in any of the three voxels round the seam (r/3 each), or it stays in its voxel (r)
def blocks(r,M,u=0.,p1=0.,p2=0.,p4=0.):
    """one 16x16 block for each corner and for each seam (from j at +d to i), no phases"""
    on=np.kron(M*np.eye(4)-u*(np.ones((4,4))-np.eye(4)),np.kron(sz,s0)); hop={}
    at=lambda x,L: any(np.allclose(x,y) for y in L)
    for i in range(n):
        for k,(j,d) in enumerate(nb[i]):
            vj=[v+(d+corners[i]-corners[j]) for v in vox[j]]; S=np.zeros((4,4)); P=np.zeros((4,4))
            for a,va in enumerate(vox[i]):
                for b,vb in enumerate(vj):
                    ra,rb=at(va,vj),at(vb,vox[i]); same=np.allclose(va,vb)
                    S[a,b]=(r/3 if ra and rb else 0.) if SPREAD else (r if same else 0.)
                    P[a,b]=p1 if same else p2 if ra and rb else p4 if ra or rb else 0.
            hop[i,k]=-np.kron(S,np.kron(sz,s0))-1j*np.kron(P,np.kron(sx,sig(d)))
    return on,hop
def box(m,on,hop,sg,tw):
    cells=list(itertools.product(range(m),repeat=3)); ix={c:k for k,c in enumerate(cells)}; N=16*6*m**3
    H=np.zeros((N,N),complex); s=0
    for c in cells:
        for i in range(6):
            I=16*(6*ix[c]+i); H[I:I+16,I:I+16]+=on
            for k,(j,d) in enumerate(nb[i]):
                t=np.round(np.linalg.solve(prim.T,corners[i]+d-corners[j])).astype(int)
                J=16*(6*ix[tuple((np.array(c)+t)%m)]+j)
                if I<J:                     # each seam once
                    f=sg[s]*np.exp(1j*(tw@d)); s+=1
                    H[I:I+16,J:J+16]+=f*hop[i,k]; H[J:J+16,I:I+16]+=(f*hop[i,k]).conj().T
    assert s==12*m**3,s
    return H
def bloch(q,on,hop):
    H=np.zeros((96,96),complex)
    for i in range(6):
        H[16*i:16*i+16,16*i:16*i+16]+=on
        for k,(j,d) in enumerate(nb[i]): H[16*i:16*i+16,16*j:16*j+16]+=np.exp(1j*(q@d))*hop[i,k]
    assert np.allclose(H,H.conj().T); return H
if __name__=='__main__':
    m=3; rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 5); t0=time.time(); name=sys.argv[1]; kw=dict(kinds[name]); on,hop=blocks(**kw)
    G=2*np.pi*np.linalg.inv(prim).T
    # right signs: average over the zone, 6^3 points off the centre
    r,M,u=kw['r'],kw['M'],kw['u']; pk={k:v for k,v in kw.items() if k in('p1','p2','p4')}
    pts=[(np.array(t)+.5)/6@G for t in itertools.product(range(6),repeat=3)]
    right=np.mean([np.abs(np.linalg.eigvalsh(bloch(q,on,hop))).sum()/2 for q in pts])/6
    v=np.sort(np.abs(np.linalg.eigvalsh(bloch(1e-3*np.array([1,0,0]),on,hop))))[0]/1e-3/(4/3)      # speed over light
    unit=pairJ/v
    for q in range(3):
        tw=rng.uniform(0,1,3)@G/m
        e=np.abs(np.linalg.eigvalsh(box(m,on,hop,rng.choice([-1.,1.],12*m**3),tw))).sum()/2/(6*m**3)
        print(name,'speed over light',round(v,3),'draw',q,'| right minus random, a corner',round(right-e,4),'pairs of its own =',round((right-e)*unit),'J a corner,',round(6*(right-e)*unit),'J a voxel,',f'{6*(right-e):.3f} a voxel',f'{time.time()-t0:.0f}s',flush=True)
        if time.time()-t0>70: break
