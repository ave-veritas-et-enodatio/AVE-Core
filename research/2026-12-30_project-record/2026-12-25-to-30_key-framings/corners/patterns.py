# (5) is "all ring signs right" the lowest pattern of signs? Kelvin's foam: squares and hexagons flipped as whole classes, and one seam alone.
import numpy as np, itertools, time
from kelvin_corner import *
from sea import box,H_of,sea
def rings(N,seams):
    adj={}
    for e,(a,b,d) in enumerate(seams): adj.setdefault(a,[]).append((b,d,e)); adj.setdefault(b,[]).append((a,-d,e))
    out={}
    for a in range(N):
        stack=[(a,[a],[],np.zeros(3))]
        while stack:
            x,path,es,pos=stack.pop()
            for y,d,e in adj[x]:
                if e in es: continue
                p=pos+d; l=len(es)+1
                if y==a and np.linalg.norm(p)<1e-6 and l in (4,6): out[tuple(sorted(es+[e]))]=l; continue
                if l<6 and y not in path: stack.append((y,path+[y],es+[e],p))
    return out
def solve2(A,b):
    A=A.copy()%2; b=b.copy()%2; piv=[]; r=0
    for c in range(A.shape[1]):
        k=np.nonzero(A[r:,c])[0]
        if len(k)==0: continue
        k=k[0]+r; A[[r,k]]=A[[k,r]]; b[[r,k]]=b[[k,r]]
        for q in np.nonzero(A[:,c])[0]:
            if q!=r: A[q]^=A[r]; b[q]^=b[r]
        piv.append(c); r+=1
        if r==A.shape[0]: break
    if np.any(b[r:]): return None
    x=np.zeros(A.shape[1],int); x[piv]=b[:r]; return x
t0=time.time(); n=4; N,seams=box(n); R=rings(N,seams)
# keep plane rings only (walls): squares, and hexagons that are flat
pos=None
W=[]; L=[]
for es,l in R.items():
    ds=[seams[e][2] for e in es]; rk=np.linalg.matrix_rank(np.array(ds),tol=1e-6)
    if rk==2: W.append(es); L.append(l)
L=np.array(L); print('corners',N,'walls: squares',(L==4).sum(),'hexagons',(L==6).sum(),'(3 and 4 a voxel:',3*n**3,4*n**3,')')
A=np.zeros((len(W),len(seams)),int)
for k,es in enumerate(W): A[k,list(es)]=1
r,M=.75,3.
base=None
for name,f4,f6 in (('squares +, hexagons +',0,0),('squares +, hexagons -',0,1),('squares -, hexagons +',1,0),('squares -, hexagons -',1,1)):
    x=solve2(A,np.where(L==4,f4,f6))
    if x is None: print(name,'not possible in this box'); continue
    e=sea(H_of(N,seams,1-2*x,r,M),N,M); base=e if base is None else base
    print(name,'gain a kind, a corner',round(e,4),'under the right one by x24',round(24*(base-e),2),f'{time.time()-t0:.0f}s',flush=True)
sg=np.ones(len(seams)); sg[0]=-1
e=sea(H_of(N,seams,sg,r,M),N,M); print('one seam flipped (three rings): costs x24',round(24*(base-e)*N,3),'pairs, a ring',round(8*(base-e)*N,3))
