"""Own check of the foam parts map: capacitor on each wall (area over gap), coil around each seam (length over area).
Voxels = points, walls = Delaunay edges, seams = triangles, corners = tetrahedra.  Any periodic set of points.
Counts long waves and their speed, for (a) wall + seam, (b) Volume 9's placing: capacitor at the voxel, coil in the bond.
"""
import numpy as np, itertools, sys
from scipy.spatial import Delaunay
from scipy.linalg import eigh
def build(pts,A):
    n=len(pts); sh=np.array(list(itertools.product((-1,0,1),repeat=3)))
    P=np.concatenate([pts+s for s in sh]); idx=[(i,tuple(s)) for s in sh for i in range(n)]
    X=P@A; D=Delaunay(X)
    def canon(vs):
        vs=sorted(vs,key=lambda v:(v[0],v[1])); s0=np.array(vs[0][1]); return tuple((v[0],tuple(np.array(v[1])-s0)) for v in vs)
    tets={}
    for t in D.simplices:
        c=X[t].mean(0)@np.linalg.inv(A)
        if np.all(c>-1e-9) and np.all(c<1-1e-9):
            tets[canon([idx[j] for j in t])]=1
    pos=lambda v:(pts[v[0]]+np.array(v[1]))@A
    edges={};tris={};corners=list(tets)
    ccs=[]
    def cc(vs):
        p=np.array([pos(v) for v in vs]); M=2*(p[1:]-p[0]); b=(p[1:]**2).sum(1)-(p[0]**2).sum(); return np.linalg.solve(M,b)
    star2={};star1={}
    for t in corners:
        c3=cc(t); 
        for f in itertools.combinations(t,3):
            p=np.array([pos(v) for v in f]); a=p[1]-p[0]; b=p[2]-p[0]; nrm=np.cross(a,b); area=np.linalg.norm(nrm)/2
            c2=p[0]+(np.dot(b,b)*np.cross(np.cross(a,b),a)+np.dot(a,a)*np.cross(b,np.cross(a,b)))/(2*np.dot(nrm,nrm))
            o=[v for v in t if v not in f][0]; u=nrm/np.linalg.norm(nrm); u*=np.sign(np.dot(u,pos(o)-p[0]))
            h=np.dot(c3-c2,u); k=canon(f); star2[k]=star2.get(k,0)+h/area
            for e in itertools.combinations(f,2):
                q=np.array([pos(v) for v in e]); L=np.linalg.norm(q[1]-q[0]); c1=q.mean(0)
                w=[v for v in f if v not in e][0]; d=pos(w)-c1; d-=np.dot(d,(q[1]-q[0])/L)*(q[1]-q[0])/L; d/=np.linalg.norm(d)
                h2=np.dot(c2-c1,d); k1=canon(e); star1[k1]=star1.get(k1,0)+0.5*h*h2/L
    return corners,star1,star2,pos
def waves(pts,A,dirs,kk):
    corners,s1,s2,pos=build(pts,A); n=len(pts)
    E=sorted(s1); ei={e:i for i,e in enumerate(E)}; T=sorted(s2)
    M1=np.array([s1[e] for e in E]); M2=np.array([s2[t] for t in T])
    vol=abs(np.linalg.det(A)); print('voxels',n,'walls',len(E),'seams',len(T),'corners',len(corners),'euler',n-len(E)+len(T)-len(corners),'smallest weights',M1.min().round(5),M2.min().round(5))
    out=[]
    for u in dirs:
        k=kk*np.array(u)/np.linalg.norm(u)
        ph=lambda s:np.exp(1j*np.dot(np.array(s)@A,k))
        d0=np.zeros((len(E),n),complex)
        for i,e in enumerate(E): d0[i,e[0][0]]-=1; d0[i,e[1][0]]+=ph(e[1][1])
        d1=np.zeros((len(T),len(E)),complex)
        for i,t in enumerate(T):
            for (a,b),sg in (((0,1),1),((1,2),1),((0,2),-1)):
                s0=np.array(t[a][1]); e=(( t[a][0],(0,0,0)),(t[b][0],tuple(np.array(t[b][1])-s0)))
                if e in ei: d1[i,ei[e]]+=sg*ph(s0)
                else:
                    s0=np.array(t[b][1]); e=((t[b][0],(0,0,0)),(t[a][0],tuple(np.array(t[a][1])-s0))); d1[i,ei[e]]-=sg*ph(s0)
        assert abs(d1@d0).max()<1e-9
        K=d1.conj().T@(M2[:,None]*d1); w2=eigh(K,np.diag(M1),eigvals_only=True); w=np.sqrt(np.clip(w2,0,None))/kk
        zero=(w<1e-3).sum(); lo=w[zero:zero+3]
        V=np.array([0.0]*n)
        L=d0.conj().T@(M1[:,None]*d0); wl=np.sqrt(np.clip(np.linalg.eigvalsh(L),0,None))/kk
        # all walls alike
        wa=np.sqrt(np.clip(eigh(d1.conj().T@d1,eigvals_only=True),0,None))/kk; za=(wa<1e-3).sum()
        out.append((zero,lo,wl[:2],wa[za:za+2]))
    return out
dirs=[(1,0,0),(1,1,0),(1,1,1),(1,2,3)]
def show(name,pts,A,kk):
    print('==',name)
    for u,(z,lo,wl,wa) in zip(dirs,waves(pts,A,dirs,kk)): print(u,'still patterns',z,' speeds wall+seam',lo.round(6),' | node+bond (Vol 9 placing)',wl.round(4),'| walls alike',wa.round(3))
eps=1e-7
r=np.random.default_rng(3)
bcc=np.array([[0,0,0],[.5,.5,.5]])
reps=2; g=np.array(list(itertools.product(range(reps),repeat=3)))
pts=np.concatenate([(bcc+s)/reps for s in g])%1; pts=pts+eps*r.normal(size=pts.shape)
show('Kelvin foam (16 voxels in the box)',pts%1,np.eye(3)*reps,0.02)
for n in (40,80):
    p=r.random((n,3)); L=n**(1/3)
    # a few relaxing steps so that points are not on top of each other
    for _ in range(60):
        d=p[:,None]-p[None]; d-=np.round(d); q=(d**2).sum(-1)+np.eye(n); p=(p+2e-5*n**(-1/3)*(d/(q[...,None]**2)).sum(1).clip(-2e3,2e3))%1
    show(f'uneven foam, {n} voxels',p,np.eye(3)*L,0.02)
