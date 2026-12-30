# How much light's own hum minds a slow ripple of the ohms on Kelvin's foam. Own set-up: voxels on a body-centred net (cube edge 2), walls = links, seams = triangles of three links.
# C of a wall = area/distance, L of a seam = triangle's area / seam's length (eps = mu = 1). Ripple: ln L = +s, ln C = -s, s = a cos(q z) taken at the wall's and the seam's own place.
import numpy as np, itertools, sys
d1=[np.array(d,float) for d in itertools.product((1,-1),repeat=3)]; d2=[s*e for e in 2*np.eye(3) for s in (1,-1)]
half=[d for d in d1 if d[2]>0]+[d for d in d2 if d.sum()>0]              # 7 walls a voxel, each once
C={3.:.75,4.:.25}                                                     # by length squared
key=lambda v: tuple(np.round(v).astype(int))
tri=set()
for a in d1+d2:
    for b in d1+d2:
        c=a+b
        if key(c) in {key(x) for x in d1+d2}:
            pts=[np.zeros(3),a,c]; m=min(pts,key=lambda p:tuple(p)); tri.add(tuple(sorted(key(p-m) for p in pts)))
tri=[[np.array(p,float) for p in t] for t in tri]                       # one of each kind up to shifts
assert len(tri)==12,len(tri)
def hum(M,q,a,k):
    """M cubic cells stacked along z (2M voxels), lateral wave k"""
    vox=[np.array((c,c,2*m+c),float) for m in range(M) for c in (0,1)]; ix={key(v)[2]:i for i,v in enumerate(vox)}
    s=lambda z: a*np.cos(q*z); W={}; nW=7*len(vox)
    capz=np.zeros(nW)
    for i,v in enumerate(vox):
        for n,d in enumerate(half): W[i,key(d)]=7*i+n; capz[7*i+n]=C[round(d@d)]*np.exp(-s(v[2]+d[2]/2))
    D=np.zeros((12*len(vox),nW),complex); ind=np.zeros(12*len(vox))
    for i,v in enumerate(vox):
        for n,t in enumerate(tri):
            row=12*i+n; ps=[v+p-t[0] for p in t]; ind[row]=2.*np.exp(s(np.mean([p[2] for p in ps])))
            for p,r in ((ps[0],ps[1]),(ps[1],ps[2]),(ps[2],ps[0])):
                d=r-p; sg=1
                if key(d) not in {key(h) for h in half}: p,d,sg=r,-d,-1
                j=ix[int(round(p[2]))%(2*M)]; base=vox[j]                     # voxel's place in the box: shift = p-base, a lattice vector
                D[row,W[j,key(d)]]+=sg*np.exp(1j*k@(p-base)); 
    T=D/np.sqrt(ind)[:,None]/np.sqrt(capz)[None,:]
    return np.linalg.svd(T,compute_uv=False).sum()/2/len(vox), np.sort(np.linalg.svd(T,compute_uv=False))
if __name__=="__main__":
    # light's speed from a slow wave
    k=np.array((.02,.03,.01)); lv=hum(1,0,0,k)[1]; nz=lv[lv>1e-9]; print('two slow waves, rate over k:',np.round(nz[:2]/np.linalg.norm(k),4),'zero modes a voxel',(lv<1e-9).sum()/2)
    g=(np.arange(4)+.5)/4*np.pi                                         # lateral mesh, k in x and y; period pi for the square net of side 2
    M=int(sys.argv[1]) if len(sys.argv)>1 else 8
    for n in (1,2,3):
        q=2*np.pi*n/(2*M); a=.05; tot=0; cnt=0
        for kx in g:
            for ky in g:
                for kz in (.25,.75):
                    k=np.array((kx,ky,kz*2*np.pi/(2*M))); tot+=hum(M,q,a,k)[0]-hum(M,q,0,k)[0]; cnt+=1
        cost=tot/cnt/(a*a/2)/4                                       # a unit of volume, <s^2> = a^2/2, voxel's volume 4
        dv=4**(1/3); print('q d',round(q*dv,3),'kappa = 2 cost/q^2 =',round(2*cost/q**2,4),'per unit length; times d^2 (d = cube root of the volume):',round(2*cost/q**2*dv**2,4),'hbar c/d^2',flush=True)
