"""Costly electron: what a ring of four adds at 1/x^3, per ring, for the better sign. Square ring, directions along x,y,-x,-y; and Kelvin's corners: total a corner = open part - (rings of four a corner = 1/2) x |R|."""
from costly import *
sq=[(0,1,[1,0,0]),(1,2,[0,1,0]),(2,3,[-1,0,0]),(3,0,[0,-1,0])]; sqz=[(0,1,[0,0,1]),(1,2,[0,1,0]),(2,3,[0,0,-1]),(3,0,[0,-1,0])]
for eta in (1,-1):
    for w3 in WAYS:
        o=[]
        for t in (0.,.5,.75,1.):
            w=Way(4,*w3,eta); r=[]
            for u in (1,-1):
                V=sum(w.seam(i,j,n,t*1.)*(u if k==0 else 1) for k,(i,j,n) in enumerate(sqz)); r.append(e4(w,V)[2])
            o.append((r[0]-r[1])/2)
        print("eta %+d way %s: ring of four, R(t=0,.5,.75,1) = %s"%(eta,"".join("+-"[x<0] for x in w3),np.round(o,3)))
