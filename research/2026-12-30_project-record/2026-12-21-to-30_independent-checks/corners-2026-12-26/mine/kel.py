import numpy as np, itertools
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); I2=np.eye(2)
s=1/np.sqrt(8)
# corners in one cubic cell scaled a=1; voxels at integer and half-integer centers
corner=set()
for p in itertools.permutations((0,.25,.5)):
    for sg in itertools.product((1,-1),repeat=3): corner.add(tuple(np.round(np.array(p)*sg,6)))
corner=[np.array(c) for c in sorted(corner)]                      # 24 corners of voxel at 0
assert len(corner)==24
seam=[(i,j) for i in range(24) for j in range(24) if abs(np.linalg.norm(corner[i]-corner[j])-s)<1e-9]
B=[np.array(x)*.5 for x in itertools.product((1,-1),repeat=3)]+[np.array(x,float) for x in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
near=lambda x:[i for i in range(24) if np.linalg.norm(corner[i]-x)<1e-6]
wall=[(i,near(corner[i]-b)[0],b) for i in range(24) for b in B if near(corner[i]-b)]    # charge goes 0 -> b, corner fixed: seen from b it is corner - b
assert len(seam)==72 and len(wall)==72
# plain net of corners: 6 sites in the bcc cell
def key(x):   # reduce corner to representative mod bcc lattice
    return next(k for k,r in enumerate(rep) if any(np.allclose(np.mod(x-r-h+1e-9,1),0,atol=1e-6) for h in (np.zeros(3),np.full(3,.5))))
rep=[]
for c in corner:
    if not any(np.allclose(np.mod(c-r-h+1e-9,1),0,atol=1e-6) for r in rep for h in (np.zeros(3),np.full(3,.5))): rep.append(c)
assert len(rep)==6
