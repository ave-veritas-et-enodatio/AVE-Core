"""Light on a net, from geometry alone: a capacitor on every wall (link), a coil round every seam (loop).
C = eps * wall area / distance between the two centers.  L = mu * area of the loop through the centers / length of the seam.
Checked here with plain matrices, before any circuit: how many waves, their pace by length and direction, and what a charge on one voxel holds."""
import numpy as np
from itertools import product
def bloch(net,k):
    """net: cell vectors A, links [(i,j,R,vec,C)], loops [(L,[(link,sign,R)])]. Returns beats^2 (eps=mu=1) for wave vector k"""
    n=len(net['links']); m=len(net['loops']); K=np.zeros((m,n),complex)
    for p,(L,ls) in enumerate(net['loops']):
        for l,s,R in ls: K[p,l]+=s*np.exp(1j*k@(np.array(R)@net['A']))
    C=np.array([l[4] for l in net['links']]); L=np.array([p[0] for p in net['loops']])
    M=(K.conj().T/L)@K; M=M/np.sqrt(np.outer(C,C)); return np.linalg.eigvalsh(M),K,C,L
def rows(a=1.0):
    A=np.eye(3)*a; e=np.eye(3,dtype=int); links=[(0,0,tuple(e[i]),e[i]*a,a) for i in range(3)]; loops=[]
    for i,j in((0,1),(1,2),(2,0)): loops.append((a,[(i,1,(0,0,0)),(j,1,tuple(e[i])),(i,-1,tuple(e[j])),(j,-1,(0,0,0))]))
    return dict(A=A,links=links,loops=loops,vol=a**3,n=1)
def kelvin(A0=1.0):
    """voxels at the points of a centered cube, 14 walls each. Primitive cell: one voxel, 7 links, 12 seams"""
    P=np.array([[-.5,.5,.5],[.5,-.5,.5],[.5,.5,-.5]])*A0; inv=np.linalg.inv(P)
    vec=[np.array(v)*A0 for v in((.5,.5,.5),(-.5,.5,.5),(.5,-.5,.5),(.5,.5,-.5),(1,0,0),(0,1,0),(0,0,1))]
    ints=[tuple(np.rint(v@inv).astype(int)) for v in vec]
    links=[(0,0,ints[i],vec[i],(3/8 if i<4 else 1/8)*A0) for i in range(7)]
    allv={}                                                              # step -> (link, sign, origin cell)
    for i in range(7): allv[ints[i]]=(i,1); allv[tuple(-x for x in ints[i])]=(i,-1)
    loops=[]; seen=set()
    for s1 in allv:
        for s2 in allv:
            s3=tuple(-(x+y) for x,y in zip(s1,s2))
            if s3 not in allv: continue
            p0=(0,0,0); p1=s1; p2=tuple(x+y for x,y in zip(s1,s2)); tri=[p0,p1,p2]
            mn=min(tri); key=frozenset(tuple(np.subtract(t,mn)) for t in tri)
            # one key for each triangle up to a shift
            key=min(tuple(sorted(tuple(int(z) for z in np.subtract(t,b)) for t in tri)) for b in tri)
            if key in seen: continue
            seen.add(key); ls=[]
            for st,o in((s1,p0),(s2,p1),(s3,p2)):
                l,sg=allv[st]; org=o if sg==1 else tuple(x+y for x,y in zip(o,st)); ls.append((l,sg,org))
            loops.append((A0,ls))
    return dict(A=P,links=links,loops=loops,vol=A0**3/2,n=1)
if __name__=='__main__':
    for name,net,w in(('rows',rows(),1.0),('Kelvin foam',kelvin(),0.5**(1/3))):
        print(name,'links',len(net['links']),'loops',len(net['loops']))
        for d in((1,0,0),(1,1,0),(1,1,1)):
            u=np.array(d)/np.linalg.norm(d); o=[]
            for cells in(1000,40,20,10):
                k=2*np.pi/(cells*w)*u; ev=np.linalg.eigvalsh(np.eye(1)) if 0 else bloch(net,k)[0]; f=np.sqrt(np.abs(ev)); nz=f[f>1e-6*2*np.pi/cells/w]; o.append((cells,[round(float(x/(2*np.pi/(cells*w))),7) for x in nz[:3]],sum(f<1e-6*2*np.pi/cells/w)))
            print('  along',d,o); print('     lag coefficient (w/wave)^2:',[(1-o[1][1][i])*1600 for i in range(2)])
