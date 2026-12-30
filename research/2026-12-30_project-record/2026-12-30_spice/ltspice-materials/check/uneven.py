"""Random foam (Voronoi) in a box that closes on itself. Same rule: C = wall/distance, L = loop/seam. Then the same foam with equal parts everywhere."""
import numpy as np, sys
from scipy.spatial import Voronoi
from nets import bloch
def foam(n,seed,relax=0):
    rng=np.random.default_rng(seed); B=n**(1/3); P=rng.random((n,3))*B
    sh=np.array([(i,j,k) for i in(-1,0,1) for j in(-1,0,1) for k in(-1,0,1)])
    def vor(P):
        Q=(P[None,:,:]+sh[:,None,:]*B).reshape(-1,3); return Q,Voronoi(Q)
    for _ in range(relax):
        Q,V=vor(P); base=13*n; N=[]
        for i in range(n):
            reg=V.regions[V.point_region[base+i]]; pts=V.vertices[reg]
            from scipy.spatial import Delaunay
            d=Delaunay(pts); s=pts[d.simplices]; v=np.abs(np.einsum('ij,ij->i',s[:,0]-s[:,3],np.cross(s[:,1]-s[:,3],s[:,2]-s[:,3])))/6; N.append((s.mean(1)*v[:,None]).sum(0)/v.sum())
        P=np.array(N)%B
    Q,V=vor(P); base=13*n; links=[]; idx={}
    def cell(q): return q%n, tuple(sh[q//n])
    def canon(a,b):
        (i,R),(j,S)=cell(a),cell(b); D=tuple(int(y-x) for x,y in zip(R,S))
        if (i,j,D)<=(j,i,tuple(-d for d in D)): return (i,j,D),1,R
        return (j,i,tuple(-d for d in D)),-1,S
    edges={}
    for (a,b),vs in zip(V.ridge_points,V.ridge_vertices):
        if -1 in vs: continue
        pa,pb=Q[a],Q[b]
        if not((a//n==13) or (b//n==13)): continue
        key,s,R=canon(a,b); W=V.vertices[vs]; c=W.mean(0); ar=0
        for x,y in zip(W,np.roll(W,-1,0)): ar+=0.5*np.linalg.norm(np.cross(x-c,y-c))
        if key not in idx: idx[key]=len(links); i,j,D=key; links.append([i,j,D,P[j]+np.array(D)*B-P[i],ar/np.linalg.norm(pa-pb)])
    # seams: every pair of neighboring vertices of a wall, with the three voxels round it
    rid={}
    for (a,b),vs in zip(V.ridge_points,V.ridge_vertices):
        if -1 in vs: continue
        for x,y in zip(vs,vs[1:]+vs[:1]): rid.setdefault((min(x,y),max(x,y)),set()).update((a,b))
    loops=[]; seen=set()
    for (x,y),pts in rid.items():
        if len(pts)!=3 or not any(p//n==13 for p in pts): continue
        t=sorted(pts); keys=[]
        for r in t:
            i0,R0=cell(r); keys.append(tuple(sorted((cell(p)[0],)+tuple(int(u-v) for u,v in zip(cell(p)[1],R0)) for p in t)))
        key=min(keys)
        # two seams can join the same three voxels only in a tiny box, so the key gets the seam's middle too
        mid=(V.vertices[x]+V.vertices[y])/2; mid=np.round((mid%B)/B*1e6)%1e6; key=(key,tuple(mid))
        if key in seen: continue
        seen.add(key); p=[Q[q] for q in t]; ar=0.5*np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0])); ln=np.linalg.norm(V.vertices[x]-V.vertices[y])
        R0=cell(t[0])[1]; ls=[]; ok=True
        for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
            k,s,R=canon(a,b)
            if k not in idx: ok=False; break
            ls.append((idx[k],s,tuple(int(u-v) for u,v in zip(R,R0))))
        if ok: loops.append((ar/max(ln,1e-9),ls))
    return dict(A=np.eye(3)*B,links=links,loops=loops,vol=B**3,n=n,P=P)
if __name__=='__main__':
    for n,seed in((40,1),(40,2)):
        net=foam(n,seed); C=np.array([l[4] for l in net['links']]); L=np.array([p[0] for p in net['loops']]); B=net['vol']**(1/3)
        print('foam of',n,'voxels: walls',len(C),'seams',len(L),'(euler: seams-walls-corners...)','C',C.min().round(3),C.mean().round(3),C.max().round(3),'L',L.min().round(3),L.mean().round(2),L.max().round(1))
        T=sum(np.outer(l[3],l[3])*l[4] for l in net['links'])/net['vol']; print('   sum of wall x step / volume (1 = even in every direction):',np.round(T,6).tolist())
        for label,cc,ll in(('by shape',C,L),('all walls alike, all seams alike',np.full(len(C),C.mean()),np.full(len(L),np.median(L)))):
            nn=dict(net); nn['links']=[l[:4]+[c] for l,c in zip(net['links'],cc)]; nn['loops']=[(l,p[1]) for l,p in zip(ll,net['loops'])]; out=[]
            for d in((1,0,0),(0,1,0),(1,1,0),(1,1,1)):
                for cells in(200,):
                    u=np.array(d)/np.linalg.norm(d); k=2*np.pi/cells*u; ev=bloch(nn,k)[0]; f=np.sqrt(np.abs(ev)); f=np.sort(f[f>1e-4*2*np.pi/cells])[:2]; out+=[float(x/(2*np.pi/cells)) for x in f]
            print('  ',label,np.round(out,5))
