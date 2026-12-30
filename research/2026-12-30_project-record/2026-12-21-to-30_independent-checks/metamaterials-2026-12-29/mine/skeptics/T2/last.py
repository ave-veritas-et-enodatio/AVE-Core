import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
import numpy as np, itertools
from copies import two,zeros,jac,cub,mingap,stack
from copies3b import three_b
# 1. the two-copy rule as written is two separate nets (every hop keeps x+y+z even); join them by a small nearest hop
def joined(k,e=.15):
    d,m=two(k);return d+e*np.sin(k),m+e*(3-np.cos(k).sum())*.5
z=zeros(joined,cub,n=1500)
for u,k in z.items():
    m=joined(k)[1]
    if abs(m)<1.05:print("joined two-rule: copy at",u,"share %.3f"%m,"hand",int(np.sign(np.linalg.det(jac(joined,k)))),"slopes",np.round(np.diag(jac(joined,k)),3))
print("gap inside",round(mingap(joined,cub,32),3))
# 2. the 12 turns of the three-copy rule: d(Rk)=R d(k), mu(Rk)=mu(k); each copy stays put
turns=[]
for p in ((0,1,2),(1,2,0),(2,0,1)):
    for s in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)):
        R=np.zeros((3,3));
        for i in range(3):R[i,p[i]]=s[i]
        turns.append(R)
rng=np.random.default_rng(0);w=0
for R in turns:
    for k in rng.normal(size=(20,3))*4:
        a,b=three_b(R@k),three_b(k);w=max(w,abs(a[0]-R@b[0]).max(),abs(a[1]-b[1]))
print("worst miss of the 12 turns",w)
# how many even 3x3 tensors survive the 12 turns (1 = only the round one)
P=sum(np.kron(R,R) for R in turns)/12;print("3x3 tensors left alone by the 12 turns:",int(round(np.trace(P))))
F4=[np.array(s)*0 for s in ()]
# turns that keep the face copy (pi,0,0): half turns about x,y,z and the quarter turn about x
Q=[np.diag(v).astype(float) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))];q=np.array([[1,0,0],[0,0,-1],[0,1,0.]]);Q=Q+[q@x for x in Q]
P=sum(np.kron(R,R) for R in Q)/len(Q);print("left alone by the turns that keep a face copy:",int(round(np.trace(P))))
