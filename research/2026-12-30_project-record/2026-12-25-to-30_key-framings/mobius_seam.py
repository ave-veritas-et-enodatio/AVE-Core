"""Grant's Moebius seam (12:01 on December 25): every wall asks for a half turn between its two voxels.
One seam, one corner of four voxels, and a random foam. Energy per wall w*(1+cos(t_i-t_j))."""
import numpy as np
from scipy.spatial import Voronoi
from scipy.optimize import minimize
rng=np.random.default_rng(3)
def relax(W,n,tries=40,dim=2):
    I,J,w=W; best=None
    for _ in range(tries):
        if dim==2:
            def f(t):
                d=t[I]-t[J]; e=(w*np.cos(d)).sum(); g=np.zeros(n); s=-w*np.sin(d)
                np.add.at(g,I,s); np.add.at(g,J,-s); return e,g
            r=minimize(f,rng.uniform(0,2*np.pi,n),jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=8000))
            if best is None or r.fun<best[0]: best=(r.fun,r.x)
        else:
            v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]
            for _ in range(3000):
                h=np.zeros((n,3)); np.add.at(h,I,w[:,None]*v[J]); np.add.at(h,J,w[:,None]*v[I])
                new=v-0.3*h/np.maximum(np.linalg.norm(h,axis=1)[:,None],1e-9); v=new/np.linalg.norm(new,axis=1)[:,None]
            e=(w*(v[I]*v[J]).sum(1)).sum()
            if best is None or e<best[0]: best=(e,v)
    return best
# one seam with walls 1,1,b
for b in (1,.8,.6,.5,.4,1/3):
    e,t=relax((np.array([0,1,2]),np.array([1,2,0]),np.array([1.,1.,b])),3)
    d=np.degrees(np.mod(np.array([t[1]-t[0],t[2]-t[1],t[0]-t[2]]),2*np.pi)); d=np.minimum(d,360-d)
    print('one seam, walls 1,1,%.2f: the phases sit'%b,np.round(np.sort(d),1),'degrees apart')
# one corner: four voxels, all six pairs touch
I,J=np.triu_indices(4,1); w=np.ones(6)
e,t=relax((I,J,w),4); e3,v=relax((I,J,w),4,dim=3,tries=8)
print('one corner on a circle: average cosine %.4f'%(e/6))
import itertools
seams=list(itertools.combinations(range(4),3))
def gap(a,b): x=abs((a-b+np.pi)%(2*np.pi)-np.pi); return np.degrees(x)
good=0; best=0
for _ in range(400):
    e1,t=relax((I,J,w),4,tries=1)
    if e1/6>-0.3333: continue
    k=sum(all(abs(gap(t[a],t[b])-120)<10 for a,b in itertools.combinations(s,2)) for s in seams); best=max(best,k); good+=1
print('  over',good,'rest states, seams of the four within 10 degrees of three-phase: at most',best)
print('one corner on a ball: average cosine %.4f, angles'%(e3/6),np.round(np.degrees(np.arccos(np.clip((v[I]*v[J]).sum(1),-1,1))),1))
# a random foam that repeats
def foam(N,seed):
    r=np.random.default_rng(seed); L=N**(1/3); pts=[]
    while len(pts)<N:
        p=r.uniform(0,L,3)
        if all(np.linalg.norm((p-q+L/2)%L-L/2)>0.8 for q in pts): pts.append(p)
    P=np.array(pts); sh=np.array(list(itertools.product((-1,0,1),repeat=3)))*L
    Q=np.vstack([P+s for s in sh]); own=np.tile(np.arange(N),27); inside=np.repeat(np.all(sh==0,1),N)
    V=Voronoi(Q); I=[];J=[];W=[];edges={}
    for (a,b),rv in zip(V.ridge_points,V.ridge_vertices):
        if not(inside[a] or inside[b]) or -1 in rv: continue
        X=V.vertices[rv]; c=X.mean(0); n=Q[b]-Q[a]; d=np.linalg.norm(n)
        ar=0.5*sum(np.linalg.norm(np.cross(X[k]-c,X[(k+1)%len(X)]-c)) for k in range(len(X)))
        half=0.5 if (inside[a] and inside[b]) is False else 1.0
        I.append(own[a]);J.append(own[b]);W.append(ar/d*half)
        if inside[a] or inside[b]:
            for k in range(len(rv)):
                e=tuple(sorted((rv[k],rv[(k+1)%len(rv)]))); edges.setdefault(e,set()).update((a,b))
    seams=set()
    for e,s in edges.items():
        if len(s)==3 and any(inside[x] for x in s): seams.add(tuple(sorted(own[x] for x in s)))
    return np.array(I),np.array(J),np.array(W),[s for s in seams if len(set(s))==3]
for alike in (False,True):
    fr=[];lock=[]
    for seed in (1,2,3):
        I,J,W,S=foam(150,seed)
        if alike:
            key={}
            for a,b,w in zip(I,J,W): key[(min(a,b),max(a,b))]=1.0
            I=np.array([k[0] for k in key]);J=np.array([k[1] for k in key]);W=np.ones(len(key))
        e,t=relax((I,J,W),150,tries=25)
        g=np.array([[gap(t[s[0]],t[s[1]]),gap(t[s[1]],t[s[2]]),gap(t[s[0]],t[s[2]])] for s in S])
        fr.append(np.mean(np.all(abs(g-120)<15,1))); lock.append(e/W.sum())
    print('random foam of 150,','all walls alike' if alike else 'walls by area over gap',': %.0f to %.0f in 100 seams within 15 degrees of three-phase, average cosine %.3f'%(100*min(fr),100*max(fr),np.mean(lock)))
