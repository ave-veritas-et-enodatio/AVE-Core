"""How thin is a star of color? The same count for both laws: what share of all joules sits in the voxels of the three arms, and what share within one voxel of an arm.
The price of sheet 16b (crossing colors pay in full, ordinary part 1 F a wall) against the slip parts of sheet 16d. Sums, no circuit"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np
from marks_net import net,at,RGB,solve,V0
import marks_slip as ms
def hexnet(R): return net('six',lambda x,y:max(abs(2*y/np.sqrt(3)),abs(x+y/np.sqrt(3)),abs(x-y/np.sqrt(3)))<=R+1e-9)
def price(R,n):
    P,W=hexnet(R); P=np.array(P); ends=[at(P,n*np.cos(2*np.pi*k/3),n*np.sin(2*np.pi*k/3))[0] for k in range(3)]
    E,Q=solve(P,W,{e:RGB[k] for k,e in enumerate(ends)},q0=.001,full=1,nc=2); a,b=np.array(W).T; M=np.zeros((len(P),2,2))
    for i,j,q in zip(a,b,Q): h=(P[j]-P[i])/2; M[i]+=np.outer(h,q); M[j]+=np.outer(h,q)
    e=V0*np.sqrt((M**2).sum((1,2))+2*abs(np.linalg.det(M)))                                     # what each voxel asks
    for i,j,q in zip(a,b,Q): e[i]+=q@q/4; e[j]+=q@q/4                                          # and its walls keep, 1 F each
    on={at(P,t*np.cos(2*np.pi*k/3),t*np.sin(2*np.pi*k/3))[0] for k in range(3) for t in range(n+1)}; near={i for i in range(len(P)) for j in on if np.hypot(*(P[i]-P[j]))<1.01}
    return E,sum(e[i] for i in on)/e.sum(),sum(e[i] for i in near)/e.sum()
if __name__=='__main__':
    print('arms   price: MeV, in the arms, within one voxel      slip parts: MeV, in the arms, within one voxel')
    for n in(2,3,4,5,6,8,14,20):
        a=price(max(6,n),n) if n<9 else None; s=ms.star(n,n+3); print('%4d  '%n,'%8.0f %8.3f %8.3f'%a if a else ' '*26,'%28.0f %8.3f %8.3f'%((s[0],)+ms.inarms(*s[1:],n)),flush=True)
