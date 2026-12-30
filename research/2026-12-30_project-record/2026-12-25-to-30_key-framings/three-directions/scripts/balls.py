import numpy as np, itertools, sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from noise import noise
def cliques(P,l2):
    n=len(P); D=((P[:,None]-P[None])**2).sum(-1); A=abs(D-l2)<1e-6
    T=[]
    for a in range(n):
        Na=[b for b in range(a+1,n) if A[a,b]]
        for b in Na:
            Nb=[c for c in Na if c>b and A[b,c]]
            for c in Nb:
                for d in Nb:
                    if d>c and A[c,d]: T.append((a,b,c,d))
    return np.array(T)
phi=(1+5**.5)/2
# 600-cell: 120 points = the foam of 120 voxels that all have twelve five-sided walls
P=[]
for s in itertools.product((1,-1),repeat=4): P.append([x/2 for x in s])
for i in range(4):
    for s in (1,-1): v=[0]*4; v[i]=s; P.append(v)
def even(p): 
    p=list(p); s=0
    for i in range(4):
        for j in range(i): s+=p[j]>p[i]
    return s%2==0
for p in itertools.permutations(range(4)):
    if even(p):
        for s in itertools.product((1,-1),repeat=3):
            b=[s[0]*phi/2,s[1]*.5,s[2]/(2*phi),0]; P.append([b[k] for k in p])
P=np.unique(np.round(np.array(P),9),axis=0)
T600=cliques(P,1/phi**2)
P16=np.vstack([np.eye(4),-np.eye(4)]); T16=cliques(P16,2.0)
T5=np.array(list(itertools.combinations(range(5),4)))
u=0.501861 # million J
for name,T in (("120 voxels, all walls five-sided",T600),("8 voxels",T16),("5 voxels",T5)):
    for m in ('equal','blocks'):
        n0,n3,n1,n2,k,tr,e,low,mx=noise(T,m)
        print("%-34s %-6s voxels %d corners %d walls %d | noise a voxel %.3f = %.2f million J, a corner %.4f"%(name,m,n0,n3,n1,e/n0,e/n0*u,e/n3))
