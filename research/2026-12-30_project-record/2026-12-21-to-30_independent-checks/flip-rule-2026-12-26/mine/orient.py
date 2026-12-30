"""b = +1 depends on the direction: corner total at 1/x^3 for four seams at tetrahedral angles, turned every way against the axis up/down."""
from costly import *
from scipy.spatial.transform import Rotation as R
rng=np.random.default_rng(1); t=.75
for w3 in ((-1,-1,-1),(1,1,1),(1,-1,1)):
    w1=Way(2,*w3); w2=Way(3,*w3); T=[]
    for _ in range(12):
        n=tet@R.random(random_state=rng.integers(1<<30)).as_matrix(); one=[e4(w1,w1.seam(0,1,v,t))[2] for v in n]
        T.append(sum(one)/2+sum(e4(w2,w2.seam(0,1,n[a],t)+w2.seam(0,2,n[b],t))[2]-one[a]-one[b] for a in range(4) for b in range(a)))
    print(w3,"corner total at t=.75 over 12 orientations: %.4f to %.4f"%(min(T),max(T)))
