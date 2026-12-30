# light's own noise on the ring (Kelvin's foam with two ways rolled up, three walls round) against Kelvin's foam wrapped alike: same corners, same price
import numpy as np, importlib.util
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
N=load('/mnt/project-files/key-framings/three-directions/scripts/noise.py','noise_')
import itertools
def ring(n):
    T=set()
    for v in range(n):
        for p in itertools.permutations((1,2,4)):
            a=[v]
            for s in p: a.append((a[-1]+s)%n)
            T.add(tuple(sorted(a)))
    return np.array(sorted(T))
def kelvin(L):
    idx=lambda x,y,z,c:2*((x%L)+L*((y%L)+L*(z%L)))+c
    off=[(0,0),(-1,0),(-1,-1),(0,-1)]; T=set()
    for x,y,z in itertools.product(range(L),repeat=3):
        for u in range(3):
            P=idx(x,y,z,0); st=[0,0,0]; st[u]=1; Q=idx(x+st[0],y+st[1],z+st[2],0); R=[]
            for a,b in off:
                d=[0,0,0]; d[(u+1)%3]=a; d[(u+2)%3]=b; R.append(idx(x+d[0],y+d[1],z+d[2],1))
            for k in range(4): T.add(tuple(sorted((P,Q,R[k],R[(k+1)%4]))))
    return np.array(sorted(T))
U=501861.0
for L in (4,5):
    n=2*L**3
    for name,T in (('ring',ring(n)),('Kelvin',kelvin(L))):
        r=N.noise(T,'equal'); print('%-7s voxels %d corners %d waves %d | noise a voxel %.4f = %.0f J | slowest waves %s'%(name,r[0],r[1],r[4],r[6]/r[0],r[6]/r[0]*U,np.round(r[7][:4],3)))
