# (7) the check's third way (C7): pairs whose two charges start in NEIGHBORING voxels. My own matrices (kelvin_corner), general weights.
# Units: pair of the bare half on a seam = 1. Steps r: the half goes along a seam round its charge's voxel, the charge stays (step share 0)
import numpy as np
from kelvin_corner import *
pairJ=.75*3.16152649e-26/(3.5e-29/((8*np.sqrt(6)+6*2*np.sqrt(2))/14))
def H7(q,r,M,u=0.,joint=0.,p1=0.,p2=0.,p4=0.,p5=0.):
    N=16*n; H=np.zeros((N,N),complex); idx=lambda i,a:4*(4*i+a)
    for i in range(n):
        for a in range(4):
            H[idx(i,a):idx(i,a)+4,idx(i,a):idx(i,a)+4]+=M*np.kron(sz,s0)
            for b in range(4):
                if a!=b and u: H[idx(i,a):idx(i,a)+4,idx(i,b):idx(i,b)+4]+=-u*np.kron(sz,s0)
        for j,d in nb[i]:
            vj=[v+(d+corners[i]-corners[j]) for v in vox[j]]
            at=lambda x,L: any(np.allclose(x,y) for y in L)
            for a,va in enumerate(vox[i]):
                for b,vb in enumerate(vj):
                    ra,rb=at(va,vj),at(vb,vox[i])          # is it one of the three round the seam?
                    same=np.allclose(va,vb)
                    kind='p1' if same else 'p2' if ra and rb else 'p4' if ra or rb else 'p5'
                    w=dict(p1=p1,p2=p2,p4=p4,p5=p5)[kind]
                    s=(r if same else joint if kind=='p2' else 0.)
                    H[idx(i,a):idx(i,a)+4,idx(j,b):idx(j,b)+4]+=np.exp(1j*q@d)*(-s*np.kron(sz,s0)-1j*w*np.kron(sx,sig(d)))
    return H
lev=lambda *a,**k: np.sort(np.abs(np.linalg.eigvalsh(H7(*a,**k))))
if __name__=='__main__':
    print('a pair on a seam',round(pairJ),'J'); r=.75; z=np.zeros(3); k=1e-3
    for name,u,kw in (('one voxel only, own pairs 1',0,dict(p1=1.)),
                      ('2/3 in one voxel, 1/3 with one at the end',0,dict(p1=2/3,p4=1/3)),
                      ('the same, u .0446',.0446,dict(p1=2/3,p4=1/3)),
                      ('none in one voxel: 1/3 and 1/3',0,dict(p2=1/3,p4=1/3)),
                      ('none in one voxel, u .0446',.0446,dict(p2=1/3,p4=1/3)),
                      ('none in one voxel, u .2',.2,dict(p2=1/3,p4=1/3))):
        M=3*r+3*u; e=lev(z,r,M,u=u,**kw)
        v=[lev(k*np.array(d)/np.linalg.norm(d),r,M,u=u,**kw)[0]/k/(4/3) for d in ((1,0,0),(1,1,0),(1,1,1))]
        lv=np.unique(e.round(4))
        print(f'{name}: balance {kw.get("p1",0)+2*kw.get("p2",0)-2*kw.get("p4",0)-kw.get("p5",0):+.3f}, price 3(r+u) = {M:.3f} pairs = {M*pairJ:.0f} J, lowest {e[0]:.1e}, next levels {lv[1:4]}, speed over light {np.round(v,4)}')
