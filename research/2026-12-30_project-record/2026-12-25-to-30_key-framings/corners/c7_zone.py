# (8) C7 again: is there a second light state somewhere in the zone, when no pair starts with both charges in one voxel?
import numpy as np, itertools
from kelvin_corner import *
from c7 import H7
r=.75; b=2*np.pi*np.linalg.inv(prim).T
lev=lambda q,M,u,kw: np.sort(np.abs(np.linalg.eigvalsh(H7(q,r,M,u=u,**kw))))
special={'rest':(0,0,0),'H':(.5,-.5,.5),'N':(0,0,.5),'P':(.25,.25,.25)}
for name,kw in (('2/3 in one voxel, 1/3 with one at the end',dict(p1=2/3,p4=1/3)),('none in one voxel: 1/3 and 1/3',dict(p2=1/3,p4=1/3)),('one voxel only',dict(p1=5/3))):
    for u in (0,.0446,.2):
        M=3*(r+u) if name!='one voxel only' else (4*r+np.sqrt(25*r*r-9))/3
        out=[]
        for s,c in special.items():
            e=lev(np.array(c)@b,M,u,kw); out.append(s+' '+' '.join(f'{x:.3f}' for x in e[:12:2]))
        # lowest level away from rest on a grid, over light's line
        g=[(np.array(t))/6@b for t in itertools.product(range(6),repeat=3) if any(t)]
        lo=min((lev(q,M,u,kw)[0],i) for i,q in enumerate(g))
        print(f'{name}, u {u}: price {M:.3f} |',' | '.join(out),'| least on a 6x6x6 grid away from rest',round(lo[0],3),flush=True)
